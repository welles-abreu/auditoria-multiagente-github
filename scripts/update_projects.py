#!/usr/bin/env python3
"""Sincroniza diariamente data/projects.json com os repositórios públicos do GitHub."""

from __future__ import annotations

import json
import logging
import os
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
logger = logging.getLogger(__name__)

OWNER = os.environ.get("GITHUB_OWNER", "welles-abreu")
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "projects.json"
TZ_BRASIL = ZoneInfo("America/Sao_Paulo")


def classify_cluster(name: str, desc: str) -> str:
    """Classifica um repositório público em um dos clusters temáticos."""
    text = f"{name} {desc}".lower()
    if any(k in text for k in ("curador", "resumos-semanais")):
        return "Curadores IA"
    if any(k in text for k in ("bateria", "drum", "pedana", "trap")):
        return "Bateria & Esporte"
    if any(k in text for k in ("midr", "ana-", "cfurh", "irrigacao", "pipa", "hidric", "ploa")):
        return "MIDR & Hídricos"
    if any(k in text for k in ("portal", "observatorio", "orcamento", "eco-sof", "00sx", "github.io", "auditoria")):
        return "Portais & GovOrc"
    return "Outros Projetos"


def fetch_public_repos(owner: str) -> list[dict]:
    """Busca todos os repositórios públicos do proprietário via GitHub REST API."""
    repos: list[dict] = []
    page = 1
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "auditoria-multiagente-github-sync/1.0",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    while True:
        url = f"https://api.github.com/users/{owner}/repos?per_page=100&type=owner&page={page}"
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=20) as resp:
            batch = json.loads(resp.read().decode("utf-8"))
        if not batch:
            break
        repos.extend(batch)
        if len(batch) < 100:
            break
        page += 1

    return [r for r in repos if not r.get("private", False) and not r.get("archived", False)]


def load_existing_tips() -> dict[str, str]:
    """Carrega tooltips curados anteriormente para preservar explicações detalhadas."""
    if not DATA_PATH.exists():
        return {}
    try:
        data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        return {p["name"]: p["tip"] for p in data.get("projects", []) if p.get("name") and p.get("tip")}
    except (OSError, json.JSONDecodeError) as exc:
        logger.warning("Não foi possível ler tips existentes: %s", exc)
        return {}


def main() -> int:
    existing_tips = load_existing_tips()
    try:
        raw_repos = fetch_public_repos(OWNER)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        logger.error("Falha ao consultar GitHub API: %s", exc)
        return 1

    raw_repos.sort(key=lambda r: (r.get("pushed_at") or ""), reverse=True)

    projects = []
    for r in raw_repos:
        name = r["name"]
        desc = (r.get("description") or "").strip() or f"Repositório público {name} de {OWNER}."
        has_pages = bool(r.get("has_pages"))
        homepage = (r.get("homepage") or "").strip()
        if has_pages:
            if name == f"{OWNER}.github.io":
                pages_url = f"https://{OWNER}.github.io/"
            else:
                pages_url = homepage if homepage.startswith(f"https://{OWNER}.github.io/") else f"https://{OWNER}.github.io/{name}/"
        else:
            pages_url = None

        cluster = classify_cluster(name, desc)
        default_tip = (
            f"Projeto público ({cluster}) com página publicada no GitHub Pages."
            if pages_url
            else f"Projeto público ({cluster}) sem página web publicada."
        )

        projects.append(
            {
                "name": name,
                "cluster": cluster,
                "desc": desc,
                "repo": r["html_url"],
                "pages": pages_url,
                "tip": existing_tips.get(name, default_tip),
            }
        )

    payload = {
        "owner": OWNER,
        "updated_at": datetime.now(TZ_BRASIL).isoformat(timespec="seconds"),
        "total_repos": len(projects),
        "total_pages": sum(1 for p in projects if p["pages"]),
        "projects": projects,
    }

    # Só reescreve se a lista de projetos realmente mudou (evita commits vazios só por timestamp)
    if DATA_PATH.exists():
        try:
            old = json.loads(DATA_PATH.read_text(encoding="utf-8"))
            if old.get("projects") == payload["projects"]:
                logger.info("Nenhuma alteração nos repositórios (%d projetos). Sem commit.", len(projects))
                return 0
        except (OSError, json.JSONDecodeError):
            pass

    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    DATA_PATH.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    logger.info("Atualizado %s com %d repositórios (%d com GitHub Pages).", DATA_PATH, payload["total_repos"], payload["total_pages"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
