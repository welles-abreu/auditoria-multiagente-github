# Arquitetura Multiagêntica (`agents.md`)

Este documento descreve os papéis, responsabilidades, fronteiras de segurança e o fluxo de orquestração dos agentes utilizados na auditoria, melhoria e publicação dos **19 repositórios públicos** de `welles-abreu` no GitHub.

---

## 1. Visão Geral da Orquestração

O trabalho foi dividido em **2 ondas paralelas** conduzidas por um **Agente Coordenador** central:

1. **Onda 1 — Auditoria (5 Subagentes em Somente Leitura):** diagnóstico técnico independente sem permissão de escrita, garantindo análise imparcial antes de qualquer alteração.
2. **Onda 2 — Implementação (5 Subagentes com Escrita):** execução cirúrgica em clusters exclusivos de repositórios, evitando conflitos de edição simultânea.

---

## 2. Catálogo de Agentes

### Agente Coordenador (Orquestrador Central)
- **Responsabilidade:** inventariar os 19 repositórios via GitHub CLI (`gh`), definir os perfis de subagentes, distribuir tarefas em paralelo, consolidar o relatório crítico, calcular hashes criptográficos (SHA-384 para SRI), executar `git commit`/`git push` e atualizar metadados (`homepageUrl` e `description`) no GitHub.
- **Ferramentas:** terminal, Git, GitHub CLI (`gh`), sistema de arquivos e orquestração de subagentes.

### Onda 1: Subagentes Auditores (`repo-cluster-auditor` & `cross-repo-auditor`)
Todos operaram em **modo somente leitura** sob 4 dimensões de boas práticas:
1. **Páginas Públicas, UX, Acessibilidade (WCAG 2.1 AA) e SEO**
2. **Segurança, Privacidade (LGPD) e DevOps (GitHub Actions)**
3. **Qualidade de Código, Arquitetura e Integridade de Dados**
4. **Documentação, Governança e Coerência entre Portais**

| Subagente | Escopo | Repositórios Auditados |
| :--- | :--- | :--- |
| **Auditor Cluster A** | Portais & GovOrc | `welles-abreu.github.io`, `portal-governanca-orcamentaria`, `observatorio-orcamento-cidadao`, `eco-sof-premio-sof`, `00sx_2026_Alteracoes` |
| **Auditor Cluster B** | Painéis MIDR & Hídricos | `painel-ana-fonte1016`, `painel-cfurh-fonte1066`, `painel-irrigacao-midr-2026`, `operacao-carro-pipa-transicao-hidrica`, `midr-relatorio-setorial-ploa2027`, `midr-governanca-apresentacao` |
| **Auditor Cluster C** | Bateria & Pedana | `portal-bateria-iniciantes`, `epic-drum-trainer`, `BateriaRock`, `BateriaRudimentos`, `BateriaViradas`, `pedana-brasil-trap-americano` |
| **Auditor Cluster D** | Curadores & Automação | `3-curador-resumos-semanais-especificos`, `4-curador-govorc-organizacao-public` |
| **Auditor Transversal** | Coerência & Metadados | Matriz completa dos **19** repositórios, links cruzados entre hubs, `homepageUrl`, `description`, `robots.txt` e `sitemap.xml` |

### Onda 2: Subagentes Implementadores (`repo-implementer`)
Cada subagente recebeu permissão de escrita restrita ao seu conjunto exclusivo de repositórios, com regras rígidas de segurança (escape HTML `esc()`, `rel="noopener noreferrer"`, hashes SRI verificados, preservação de dados e comentários existentes):

| Subagente | Escopo | Entregas Principais |
| :--- | :--- | :--- |
| **Implementer A** | Cluster A (5 repos) | Correção de XSS em `curadoria.js`, raiz `index.html` no `eco-sof-premio-sof`, mascaramento LGPD de CPF, SRI no Chart.js, integração de links nos portais, `robots.txt`/`sitemap.xml` |
| **Implementer B1** | Painéis Hídricos (3 repos) | Correção de `<tbody>` no fallback de `1016`, `<marker id="arrow">` no SVG de `1066`, SRI, `requirements.txt`, acessibilidade e banners de erro |
| **Implementer B2** | MIDR & Carro-Pipa (3 repos) | Escape HTML e `URL.revokeObjectURL` em `carro-pipa`, `aria-expanded` e SRI no `ploa2027`, correção de `aria-hidden`/`user-select` em `midr-governanca-apresentacao` |
| **Implementer C** | Bateria & Pedana (6 repos) | Substituição de CDN dev em `epic-drum-trainer`, correção de XSS em `loadYoutubeVideo`, DOM seguro no `portal-i18n-bridge`, acessibilidade SVG/teclado e atribuição autoral |
| **Implementer D** | Curadores Python (2 repos) | Remoção de e-mails hardcoded (LGPD), remoção de tag placeholder `SEU_LINK_AQUI`, alinhamento de arquivos de histórico, `logging`, timezone `America/Sao_Paulo` e endurecimento de workflows |

---

## 3. Regras de Qualidade e Segurança Seguidas pelos Agentes

- **Menor Privilégio:** separação estrita entre auditores (leitura) e implementadores (escrita).
- **Zero Suposições:** hashes SRI (`sha384-...`) e metadados da API do GitHub foram consultados diretamente antes de serem aplicados.
- **Privacidade (LGPD):** nenhuma credencial ou dado pessoal sensível exposto; mascaramento preventivo de CPFs e remoção de e-mails hardcoded em scripts públicos.
- **Publicação Atômica:** validação, commit padronizado e push individual em cada um dos 19 repositórios + este portal consolidador.
