# O SBOM enxerga o que está instalado?

**Cadeia de suprimentos de software e SBOM — Projeto de Segurança da Informação (UFAPE, 2026.2)**

Experimento reprodutível que compara **geradores de SBOM** (Syft e Trivy) e **scanners de vulnerabilidades** (Grype,
Trivy e OSV-Scanner) sobre uma aplicação Node.js com **vulnerabilidades plantadas e conhecidas**, em quatro tipos de
artefato: repositório com lockfile, ambiente instalado, repositório sem lockfile e `node_modules` sem lockfile.

## Equipe

| Integrante | Papel | Frente de trabalho |
|---|---|---|
| **João Guilherme** | **Líder da equipe / Product Owner** | Artigo: introdução, trabalhos relacionados, coerência, formatação SBC |
| Paulo Cardoso | Dev | Execução dos scanners, métricas, tabelas e gráficos |
| Jefferson Alves | Dev | Código, SBOMs (Syft/Trivy), scripts e reprodutibilidade |
| Vinícius Mendes | Dev | Metodologia, ameaças à validade, referências e DOIs |
| Sávio Vinícius | Scrum Master | Resultados, discussão, conclusão, checklist, PR, tags e envio |

## Executar (um comando)

Pré-requisitos: **Python ≥ 3.10**, **Node.js ≥ 18** e acesso à internet na primeira execução (para baixar as
ferramentas e as bases de vulnerabilidades).

```powershell
.\run.ps1              # Windows  (use .\run.ps1 --reps 1 para uma execução rápida)
```
```bash
./run.sh               # Linux / macOS / Git Bash
```

O script baixa as versões fixadas das ferramentas, instala a aplicação-alvo, constrói a verdade de referência, roda a
PoC (108 configurações × 3 repetições) e gera figuras e tabelas. Para rodar só a PoC:
`python poc/run_experiment.py`. Detalhes em [`docs/04_ambiente.md`](docs/04_ambiente.md).

## Principais resultados

| Pergunta | Resultado |
|---|---|
| **PP1** Completude do SBOM | Com lockfile (S1/S2), Syft e Trivy cobrem **111/111** pacotes. Sem lockfile, o modo padrão gera um SBOM **vazio** (S3, S4); só o modo "instalado" (`syft` com catalogadores de imagem, `trivy rootfs`) recupera o `node_modules` (S4). |
| **PP2** Detecção | Com SBOM completo, Grype, Trivy e OSV-Scanner acham **9/9** vulnerabilidades plantadas. Com SBOM vazio, **0/9 sem nenhum erro** (54 de 108 configurações). Único FP: `NSWG-ECO-516` (Trivy), duplicata do CVE-2020-8203. |
| **PP3** Tempo extra | Pipeline via SBOM: **+0,1 s** (SBOM do Trivy) a **+1,4 s** (SBOM do Syft). OSV-Scanner é o scanner mais lento (cerca de 11,5 s, carga da base offline). |
| Formatos | CycloneDX e SPDX deram resultados **idênticos** em todos os casos. |

Mais detalhes em [`results/resumo.md`](results/resumo.md), nas figuras de [`results/figures/`](results/figures/) e no
artigo ([`artigo/`](artigo/)).

![Detecção por configuração](results/figures/fig_revocacao.png)

## Onde está cada entrega (itens 1 a 8)

| Item | Entrega | Arquivo |
|---|---|---|
| 1 | Proposta (tema, problema, objetivo, escopo, riscos) | [`docs/01_proposta.md`](docs/01_proposta.md) |
| 2 | 5 artigos fichados, tabela comparativa e estado da arte | [`docs/02_fichamentos_e_tabela.md`](docs/02_fichamentos_e_tabela.md) |
| 2 | Referências BibTeX e ABNT/SBC (DOIs conferidos) | [`references/`](references/) |
| 3 | Lacuna, perguntas, hipóteses, metodologia, modelo de ameaça, arquitetura | [`docs/03_metodologia.md`](docs/03_metodologia.md) |
| 4 | Ambiente documentado e scripts | [`docs/04_ambiente.md`](docs/04_ambiente.md), [`scripts/`](scripts/) |
| 5 | PoC que roda com um comando, logs | [`poc/run_experiment.py`](poc/run_experiment.py), [`logs/`](logs/) |
| 6 | Métricas, comparação, tabelas e gráficos | [`data/processed/`](data/processed/), [`results/`](results/) |
| 7 | Análise, discussão e ameaças à validade | [`artigo/secoes/04_resultados.tex`](artigo/secoes/04_resultados.tex) |
| 8 | Artigo completo no modelo SBC | [`artigo/main.tex`](artigo/main.tex) |
| — | Checklist final | [`docs/05_checklist.md`](docs/05_checklist.md) |
| — | Roteiro dos vídeos de cada integrante | [`docs/06_roteiro_videos.md`](docs/06_roteiro_videos.md) |

## Estrutura

```
app/          aplicação-alvo (Express, 15 dependências diretas; lodash, minimist e jsonwebtoken vulneráveis)
poc/          prova de conceito
scripts/      setup_tools.py, build_ground_truth.py, make_figures.py, make_architecture.py, github/
data/         ground_truth/, raw/ (SBOMs e saídas brutas), processed/ (métricas CSV)
results/      figuras e resumo
artigo/       LaTeX no modelo SBC, autocontido (envie a pasta ao Overleaf, ou: latexmk -pdf main.tex)
docs/         documentos de cada etapa
references/   referências
```

## Aviso

A pasta `app/` contém **dependências vulneráveis de propósito**. Ela existe só para o experimento e não deve ser
implantada.

## Licença

MIT.
