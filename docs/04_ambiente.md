# Item 4 — Ambiente da prova de conceito

## Requisitos

| Componente | Versão usada | Observação |
|---|---|---|
| Sistema operacional | Windows 11 Pro (AMD64) | Também funciona em Linux e macOS (`run.sh`) |
| Python | 3.13.7 | Só a biblioteca padrão na PoC; `matplotlib` para as figuras |
| Node.js / npm | 18.15.0 / 9.5.0 | Para instalar a aplicação-alvo e rodar o `npm audit` |
| Syft | **1.57.2** | Gerador de SBOM (Anchore) |
| Grype | **0.122.1** | Scanner (Anchore) |
| Trivy | **0.77.0** | Gerador de SBOM e scanner (Aqua Security) |
| OSV-Scanner | **2.7.1** | Scanner (Google, base OSV.dev) |

As versões das ferramentas estão **fixadas** em `scripts/setup_tools.py`, que baixa os binários oficiais das releases
do GitHub para `tools/<so>/`. Esses binários não são versionados no Git.

## Bases de vulnerabilidades (snapshot usado no artigo)

Registradas automaticamente em `data/processed/versoes_ambiente.json`:

| Base | Data |
|---|---|
| Grype DB | construída em 2026-12-16 06:19 UTC |
| Trivy DB | atualizada em 2026-12-16 13:30 UTC |
| OSV (pacote offline npm) | baixado em 2026-12-16 14:34 (horário local) |

Durante a medição, todas as bases ficam em modo **local/offline**: `GRYPE_DB_AUTO_UPDATE=false`,
`TRIVY_SKIP_DB_UPDATE=true` e `osv-scanner --offline-vulnerabilities`. Os caches ficam em `tools/cache/`.

## Passo a passo

```bash
# 1. Clonar
git clone <url-do-repo> && cd sbom-cadeia-suprimentos

# 2. Tudo de uma vez (Windows)
.\run.ps1            # ou: .\run.ps1 --reps 1  (execução rápida)
# 2. Tudo de uma vez (Linux/macOS/Git Bash)
./run.sh

# --- ou etapa por etapa ---
python scripts/setup_tools.py          # baixa Syft, Grype, Trivy, OSV-Scanner (versões fixadas)
cd app && npm ci && cd ..              # instala a aplicação-alvo
python scripts/build_ground_truth.py   # verdade de referência (npm audit + aliases OSV)
python poc/run_experiment.py           # PoC: 4 cenários x 8 SBOMs x 3 scanners, 3 repetições
pip install -r requirements.txt
python scripts/make_figures.py         # figuras, tabelas LaTeX e results/resumo.md
python scripts/make_architecture.py    # diagrama da arquitetura
```

Na primeira execução, o `run_experiment.py` baixa as bases de vulnerabilidades (cerca de 150 MB do Trivy, mais a base
do Grype e o pacote offline do OSV). Esse é o único passo que usa a rede, e ele fica fora da medição de tempo.

## Teste do ambiente (registrado em 16/12/2026)

- `npm test` na aplicação-alvo → `selftest OK`.
- `python poc/run_experiment.py --reps 1` → executa os 4 cenários sem erro (log em `logs/`).
- Tempo total da execução completa (3 repetições): cerca de 25 minutos, dominado pelo carregamento da base offline do
  OSV-Scanner (cerca de 11 s por execução).

## Estrutura do repositório

```
app/                 aplicação-alvo Node.js (15 deps diretas, 3 vulneráveis)
poc/run_experiment.py  PoC: um comando executa tudo
scripts/             setup das ferramentas, verdade de referência, figuras, GitHub
data/ground_truth/   verdade de referência de vulnerabilidades
data/raw/<cenário>/  SBOMs e saídas JSON brutas de cada scanner
data/processed/      métricas (CSV) e versões do ambiente
results/figures/     figuras (PDF/PNG); results/resumo.md
logs/                log de cada execução
docs/                proposta, fichamentos, metodologia, ambiente, checklist
references/          BibTeX, ABNT e verificação dos DOIs
artigo/              artigo no modelo SBC (LaTeX)
```
