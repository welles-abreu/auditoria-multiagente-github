# Auditoria Multiagêntica — Ecossistema GitHub (`welles-abreu`)

Portal público e documentação interativa do processo de auditoria, melhoria contínua e publicação dos **19 repositórios públicos** de **Welles Matias de Abreu** no GitHub.

- **Página Pública (GitHub Pages):** https://welles-abreu.github.io/auditoria-multiagente-github/
- **Infográfico Interativo:** https://welles-abreu.github.io/auditoria-multiagente-github/infografico.html
- **Arquitetura dos Agentes:** [`agents.md`](./agents.md)

## Estrutura do Projeto

- `index.html` — Portal público com visão geral, resumo das melhorias e catálogo completo com links (repositório + GitHub Pages) de todos os **19 projetos públicos**, com tooltips explicativos ao passar o mouse.
- `infografico.html` — Infográfico interativo etapa por etapa explicando o funcionamento dos **10 subagentes em paralelo** e o comparativo Antes vs. Depois, com explicações ao passar o mouse.
- `styles.css` — Folha de estilos responsiva, acessível (`:focus-visible`, `.skip-link`) e com suporte a tooltip flutuante.
- `tooltip.js` — Motor de tooltips interativos via DOM seguro (`textContent`) acionado por mouse (`mouseover`) e teclado (`focusin`).
- `agents.md` — Documentação técnica da arquitetura multiagêntica.
- `LICENSE` — Licença MIT (2026 Welles Matias de Abreu).
