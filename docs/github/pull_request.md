## Entrega final — itens 1 a 8 (para revisão do Product Owner)

Este PR reúne o pacote completo da 1ª VA (Tema 6: Cadeia de suprimentos de software e SBOM).

### O que entra
- **Itens 1–2:** proposta, 5 artigos fichados, tabela comparativa e referências (BibTeX + ABNT, DOIs conferidos)
- **Itens 3–4:** lacuna, perguntas de pesquisa e hipóteses, metodologia, modelo de ameaça, arquitetura, ambiente e scripts
- **Itens 5–6:** PoC executável com um comando (`run.ps1` / `run.sh`), logs, métricas e figuras
- **Itens 7–8:** resultados, discussão, ameaças à validade e artigo completo no modelo SBC (`artigo/`)

### Como revisar
1. `.\run.ps1 --reps 1` (ou `./run.sh --reps 1`) deve terminar sem erro e regenerar `results/`.
2. Compilar `artigo/main.tex` no Overleaf (a pasta `artigo/` é autocontida) e conferir o limite de páginas.
3. Conferir `docs/05_checklist.md`.

Closes #17, closes #18, closes #19, closes #20, closes #21, closes #22

### Após a aprovação
Merge em `main` e criação da tag `v1.0`.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
