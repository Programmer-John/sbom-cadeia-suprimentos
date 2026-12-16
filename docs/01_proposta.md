# Item 1 — Proposta de projeto

**Disciplina:** Segurança da Informação — UFAPE — 2026.2
**Tema (Tema 6):** Cadeia de suprimentos de software e SBOM
**Título de trabalho:** *O SBOM enxerga o que está instalado? Uma comparação de geradores (Syft, Trivy) e scanners (Grype, Trivy, OSV-Scanner) em diferentes artefatos de um projeto Node.js*

## Equipe e papéis (Scrum)

| Integrante | Papel Scrum | Responsabilidade no projeto |
|---|---|---|
| **João Guilherme** | **Líder da equipe / Product Owner** | Artigo: Introdução, Trabalhos Relacionados, coerência e formatação SBC |
| Paulo Cardoso | Desenvolvimento | Execução dos scanners, métricas, tabelas e gráficos |
| Jefferson Alves | Desenvolvimento | Código, geração de SBOMs, scripts e reprodutibilidade no GitHub |
| Vinícius Mendes | Desenvolvimento | Metodologia, ameaças à validade, referências e DOIs |
| Sávio Vinícius | Scrum Master | Resultados, discussão, conclusão, checklist, PR, tags e envio |


## Contexto

Ataques à cadeia de suprimentos de software (por exemplo, SolarWinds, Log4Shell e pacotes
maliciosos no npm e no PyPI) mostraram que uma aplicação moderna herda o risco de centenas de
dependências de terceiros. O *Software Bill of Materials* (SBOM) é o inventário legível por máquina
desses componentes. Ele é exigido pela Ordem Executiva 14028 dos EUA, que levou aos elementos
mínimos da NTIA, e é padronizado em CycloneDX (ECMA-424) e SPDX (ISO/IEC 5962). Na prática, o SBOM é
gerado automaticamente por ferramentas como Syft e Trivy e depois consumido por scanners de
vulnerabilidade como Grype, Trivy e OSV-Scanner.

## Problema

O valor de um SBOM depende de ele estar **completo e correto**. Estudos recentes mostram que
geradores diferentes produzem SBOMs diferentes para o mesmo software e que essa variação muda as
vulnerabilidades reportadas. Para quem mantém um projeto pequeno, ainda falta uma resposta
prática: **qual combinação de gerador, formato e scanner usar, a partir de qual artefato
(repositório com lockfile, ambiente instalado ou artefato de deploy), e quanto tempo extra o
pipeline baseado em SBOM custa**?

## Objetivo geral

Comparar, de forma reprodutível, a completude dos SBOMs gerados por Syft e Trivy e a detecção de
vulnerabilidades de Grype, Trivy e OSV-Scanner sobre um projeto Node.js com vulnerabilidades
conhecidas e plantadas de propósito.

### Objetivos específicos

1. Construir uma aplicação-alvo pequena (15 dependências diretas, 113 pacotes no total), com 3
   dependências em versões sabidamente vulneráveis (lodash 4.17.15, minimist 1.2.5 e
   jsonwebtoken 8.5.1).
2. Gerar SBOMs em CycloneDX e SPDX com Syft e Trivy, em quatro cenários de artefato.
3. Rodar os três scanners em varredura direta e a partir de cada SBOM.
4. Medir: componentes encontrados, vulnerabilidades detectadas, falsos positivos e negativos
   (contra uma verdade de referência) e tempo extra do pipeline SBOM.
5. Publicar código, dados, logs e artigo no formato SBC, em um repositório reprodutível.

## Escopo

**Dentro do escopo:** ecossistema npm; 1 aplicação-alvo; 4 cenários de artefato (S1 lockfile, S2
instalado, S3 só manifesto, S4 node_modules sem lockfile); 2 geradores × 2 modos de catalogação × 2
formatos; 3 scanners; bases de vulnerabilidades congeladas localmente (snapshot de 16/12/2026).

**Fora do escopo:** imagens de contêiner e binários; outros ecossistemas (PyPI, Maven); análise de
alcançabilidade (se o código vulnerável é de fato chamado); VEX; detecção de pacotes maliciosos;
assinatura e atestação de SBOM (Sigstore, SLSA).

## Riscos e mitigação

| Risco | Prob. | Impacto | Mitigação |
|---|---|---|---|
| Bases de vulnerabilidades mudam durante o projeto e alteram resultados | Alta | Médio | Usar bases locais congeladas e registrar a data de cada base em `data/processed/versoes_ambiente.json` |
| Ground truth enviesada pelos próprios scanners | Média | Alto | Verdade de referência a partir do `npm audit` (GHSA), independente dos 3 scanners, com conferência manual das faixas afetadas |
| Diferenças de ID (CVE × GHSA × NSWG) inflarem FP/FN | Alta | Médio | Normalizar tudo para GHSA usando aliases e revisar manualmente cada divergência (`data/processed/divergencias.csv`) |
| Ferramentas com versões diferentes entre integrantes | Média | Médio | Versões fixadas em `scripts/setup_tools.py` e execução com um único comando |
| Prazo curto (4 semanas) | Alta | Alto | Escopo enxuto (um projeto, um ecossistema), divisão em sprints e issues no GitHub |
| Ausência de um integrante | Média | Médio | Redistribuir as issues e registrar no board do GitHub |

## Entregáveis

Proposta (este documento), fichamentos e tabela comparativa (`docs/02_fichamentos_e_tabela.md`), referências
(`references/`), metodologia e modelo de ameaça (`docs/03_metodologia.md`), ambiente e scripts
(`docs/04_ambiente.md`, `scripts/`), PoC (`poc/run_experiment.py`), dados e figuras (`data/`,
`results/`) e artigo SBC (`artigo/`).
