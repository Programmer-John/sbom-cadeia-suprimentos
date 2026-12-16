# Item 3 — Lacuna, perguntas de pesquisa, metodologia e modelo de ameaça

## Lacuna de pesquisa

Os estudos recentes sobre SBOM se dividem em três frentes. A primeira compara **geradores** quanto à
completude e correção dos componentes, em npm [Rabbi et al. 2024] e em vários ecossistemas
[Yu et al. 2024]. A segunda mede como o **gerador e o formato** alteram as vulnerabilidades
reportadas, em imagens Docker [O'Donoghue et al. 2024] e em Python [Benedetti et al. 2025]. A
terceira mede a **variabilidade entre scanners** para o mesmo SBOM [Nemoto et al. 2026]. Esses
trabalhos usam corpora grandes sem uma verdade de referência controlada: eles medem quanto as
ferramentas *discordam*, não quanto elas *acertam*. Nenhum deles isola o efeito do **tipo de
artefato** que alimenta o gerador (repositório com lockfile, ambiente instalado, repositório sem
lockfile ou artefato de deploy sem lockfile) nem do **modo de catalogação** da ferramenta. Também
nenhum quantifica o **tempo extra** do pipeline "gerar SBOM → varrer SBOM" em relação à varredura
direta. Falta, portanto, uma avaliação ponta a ponta, pequena e reprodutível, com vulnerabilidades
plantadas e conhecidas, que diga ao mantenedor de um projeto Node.js **em que condições** o SBOM é
confiável e quanto ele custa.

## Perguntas de pesquisa (PP) e hipóteses (H)

| | Pergunta | Hipótese |
|---|---|---|
| **PP1** | Quão completos são os SBOMs de Syft e Trivy (por modo de catalogação e formato) em cada tipo de artefato, em relação ao lockfile? | **H1:** com lockfile, ambos cobrem ≥ 95% dos componentes; sem lockfile, a cobertura cai muito no modo padrão. |
| **PP2** | Como a detecção (VP, FP, FN, precisão e revocação) de Grype, Trivy e OSV-Scanner varia entre a varredura direta e a varredura a partir de cada SBOM, nos quatro cenários? | **H2:** quando o SBOM está completo, os três scanners atingem revocação ≥ 0,9 sobre as vulnerabilidades plantadas; as diferenças restantes são poucos FP causados pelas bases distintas. |
| **PP3** | Qual é o tempo extra do pipeline SBOM (geração + varredura) em relação à varredura direta? | **H3:** o tempo extra é inferior a 2 s por execução no projeto-alvo. |

## Procedimento

1. **Aplicação-alvo** (`app/`): API Express mínima com 15 dependências diretas, versões exatas e
   113 entradas no `package-lock.json` (111 pares nome@versão únicos). Três dependências estão
   propositalmente vulneráveis: `lodash@4.17.15`, `minimist@1.2.5` e `jsonwebtoken@8.5.1`. As demais
   estão em versões sem advisories conhecidos na data do experimento.
2. **Verdade de referência** (`scripts/build_ground_truth.py`):
   - *componentes:* os pares (nome, versão) do `package-lock.json`;
   - *vulnerabilidades:* advisories do GitHub Advisory Database (GHSA) devolvidos pelo `npm audit`.
     Essa fonte é independente dos três scanners porque usa a semântica semver do próprio npm. Os
     aliases CVE vêm da API do OSV.dev. Cada faixa afetada foi conferida à mão. Resultado: **9
     vulnerabilidades** (5 no lodash, 3 no jsonwebtoken e 1 no minimist).
3. **Cenários de artefato** (mesmo projeto, artefatos diferentes):
   - **S1-lockfile:** `package.json` + `package-lock.json` (repositório de código-fonte);
   - **S2-instalado:** S1 + `node_modules` instalado com `npm ci` (ambiente de build/CI);
   - **S3-manifesto:** apenas `package.json` (repositório que não versiona o lockfile);
   - **S4-sem-lock:** `node_modules` sem nenhum lockfile (artefato de deploy "achatado", comum em
     camadas de contêiner).
4. **Geração de SBOM:** 2 ferramentas × 2 modos × 2 formatos = 8 SBOMs por cenário.
   - `syft` (`syft dir:`, catalogadores padrão de diretório) e `syft-img`
     (`--override-default-catalogers image`, que lê os pacotes instalados);
   - `trivy` (`trivy fs`) e `trivy-rootfs` (`trivy rootfs`, que lê os pacotes instalados);
   - formatos CycloneDX JSON e SPDX JSON.
5. **Detecção:** Grype, Trivy e OSV-Scanner em (a) **varredura direta** do diretório
   (`grype dir:`, `trivy fs`, `osv-scanner scan source -r`) e (b) **a partir de cada um dos 8
   SBOMs**. São 27 configurações por cenário e 108 no total.
6. **Normalização:** cada achado vira a chave (pacote, versão, GHSA). Os IDs CVE são mapeados para
   GHSA pelos aliases. Achados sem GHSA conhecido mantêm o próprio ID e são revisados à mão em
   `data/processed/divergencias.csv`.
7. **Repetições:** cada geração e cada varredura roda **3 vezes**; reportamos a mediana do tempo.
   Os achados são gravados na última repetição; uma execução preliminar independente produziu os mesmos
   conjuntos de achados em S1 e S2.

## Métricas

| Métrica | Definição |
|---|---|
| Componentes encontrados | nº de pares (nome, versão) npm distintos no SBOM, extraídos via PURL |
| Cobertura de componentes | \|SBOM ∩ lockfile\| / \|lockfile\| |
| Jaccard | \|SBOM ∩ lockfile\| / \|SBOM ∪ lockfile\| |
| VP / FP / FN | achados ∩ GT, achados − GT, GT − achados (chave pacote, versão, GHSA) |
| Precisão, revocação, F1 | VP/(VP+FP), VP/(VP+FN), média harmônica |
| Tempo de varredura | mediana de 3 execuções (tempo de parede, s) |
| **Tempo extra** | (tempo de geração do SBOM + varredura do SBOM) − varredura direta do mesmo scanner |

**Métrica principal:** revocação sobre as vulnerabilidades plantadas. Um FN significa uma
vulnerabilidade real que o pipeline não mostrou ao mantenedor.

## Critérios de sucesso

- A PoC executa com **um único comando** (`python poc/run_experiment.py`) e gera todas as tabelas,
  logs e dados brutos.
- As três PP são respondidas com dados, e as hipóteses H1–H3 são aceitas ou rejeitadas de forma
  explícita.
- Todas as divergências (componentes ausentes ou extras, FP e FN) são explicadas.
- O resultado pode ser reproduzido por outro integrante, com as mesmas versões fixadas das
  ferramentas.

## Modelo de ameaça e escopo

**Ativo protegido:** a aplicação em produção e a decisão de *triagem* do mantenedor ("preciso
atualizar alguma dependência?").

**Adversário:** um atacante que explora vulnerabilidades **conhecidas** (CVE/GHSA públicos) em
dependências diretas ou transitivas. Exemplos: poluição de protótipo no lodash e no minimist e
forjamento de tokens no jsonwebtoken.

**Defesa avaliada:** o pipeline de transparência *SBOM → scanner*. A ameaça central ao defensor é
o **ponto cego silencioso**: um SBOM incompleto ou vazio que o scanner aceita sem erro e que produz
um relatório "sem vulnerabilidades". Isso cria uma falsa sensação de segurança.

| Ameaça ao pipeline | Cenário que a exercita |
|---|---|
| Componentes omitidos pelo gerador (cobertura < 100%) | S1–S4, todos os modos |
| Artefato sem lockfile → inventário vazio | S3, S4 |
| Modo de catalogação inadequado ao artefato | `syft`/`trivy` vs `syft-img`/`trivy-rootfs` |
| Divergência de base/ID entre scanners (FP e duplicatas) | todos |
| Base de vulnerabilidades desatualizada | controlado: snapshot congelado e datado |

**Fora do escopo:** pacotes maliciosos sem advisory (*typosquatting*, *dependency confusion*);
adulteração do próprio SBOM; ataques de confusão de parser [Yu et al. 2024]; alcançabilidade;
imagens de contêiner e binários.

## Arquitetura da PoC

```mermaid
flowchart LR
  A[app/ Node.js<br/>15 deps diretas<br/>3 vulneráveis] --> P[Preparação<br/>dos cenários]
  P --> S1[S1 lockfile]
  P --> S2[S2 instalado]
  P --> S3[S3 manifesto]
  P --> S4[S4 sem lock]
  S1 & S2 & S3 & S4 --> G[Geradores<br/>Syft dir / Syft img<br/>Trivy fs / Trivy rootfs]
  G --> F[SBOMs<br/>CycloneDX + SPDX]
  F --> V[Scanners<br/>Grype / Trivy / OSV-Scanner]
  S1 & S2 & S3 & S4 -- varredura direta --> V
  DB[(Bases locais congeladas<br/>Grype DB / Trivy DB / OSV npm)] --> V
  GT[(Verdade de referência<br/>lockfile + npm audit GHSA)] --> M
  F --> M[Métricas<br/>cobertura, VP/FP/FN, tempo extra]
  V --> M
  M --> R[CSV + figuras + artigo]
```

A versão vetorial do diagrama (TikZ) está em `artigo/figuras/arquitetura.tex`.
