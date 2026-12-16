# Item 2 — Fichamento dos 5 artigos e tabela comparativa

Critérios de seleção: publicados entre 2024 e 2026, com DOI conferido (`references/verificacao_doi.md`), e tratando de
**geração de SBOM e/ou detecção de vulnerabilidades a partir de SBOM**. A busca foi feita no Crossref e no Google Scholar
com os termos *"SBOM generation tools"*, *"software bill of materials vulnerability detection"* e *"SBOM scanner"*.

> **Fonte da leitura:** os artigos 1 a 4 foram lidos em texto completo, nas versões dos autores ou no preprint
> (no artigo 4, preprint arXiv 2409.06390v1; a versão publicada pode ter pequenas diferenças). O artigo 5 (ICOCO 2026)
> não tem versão aberta: o fichamento se baseia no resumo publicado e nos metadados, e deve ser completado quando a
> equipe tiver acesso ao texto pelo Portal de Periódicos CAPES / IEEE Xplore.

---

## Ficha 1 — Rabbi et al. (2024), *SBOM Generation Tools Under Microscope: A Focus on The npm Ecosystem* (ACM SAC '24)

- **DOI:** 10.1145/3605098.3635927
- **Problema:** pouco se sabe sobre a aplicabilidade, os pontos fortes e os limites dos geradores de SBOM. Os autores se
  apresentam como o primeiro estudo dedicado a projetos npm.
- **Método:** 4 ferramentas com CLI e saída CycloneDX: ORT, cyclonedx-node-module (cnn) 1.13.0, Syft 0.85.0 e cdxgen
  9.2.2. Foram aplicadas a **50 projetos JavaScript** populares com `package-lock.json`. A verdade de referência é o
  `npm list`. As métricas são *accuracy* = VP/(VP+FP+FN), precisão e revocação para nome, versão e relações de
  dependência. Cada SBOM foi gerado 2 vezes (400 SBOMs; 36 saíram vazios ou falharam).
- **Resultados:** grande variação entre ferramentas. Nos nomes de componentes, o cnn teve *accuracy* de 96,29% e o ORT
  de 74,06%. Na revocação, Syft teve 85,68% e cdxgen 97,49%. Nas versões, o Syft teve revocação de 85,94%. ORT e Syft não
  reportam relações de dependência. O ORT teve 0% em 11 projetos e o Syft teve 6 casos com 0%. Os SBOMs válidos são
  reprodutíveis, exceto `serialNumber` e `timestamp`.
- **Limitações declaradas:** só CycloneDX (sem SPDX), só ferramentas com CLI e só npm puro.
- **Relação com nosso trabalho:** é a base direta para o ecossistema npm, mas não avalia o Trivy, não mede detecção de
  vulnerabilidades nem tempo, e todos os projetos têm lockfile.

## Ficha 2 — Yu et al. (2024), *On the Correctness of Metadata-Based SBOM Generation: A Differential Analysis Approach* (IEEE/IFIP DSN)

- **DOI:** 10.1109/DSN58291.2024.00018
- **Problema:** a corretude dos geradores de SBOM baseados em metadados quase não foi examinada.
- **Método:** análise diferencial, sem verdade de referência geral, de Trivy 0.43.0, Syft 0.84.1, Microsoft sbom-tool
  1.1.6 e GitHub Dependency Graph em **7.876 repositórios** (entre eles 660 JavaScript). As métricas são contagem de
  pacotes, Jaccard sobre (nome, versão) e taxa de duplicatas. Há verdade de referência só para Python (`pip install
  --dry-run`).
- **Resultados:** o Jaccard entre ferramentas é baixo. Em JavaScript, as duplicatas ficam em torno de 17–19%. **Trivy e
  Syft não extraem dependências do `package.json`**, apesar de declararem suporte. **47% dos repositórios JavaScript não
  têm lockfile**. O Trivy ignora dependências de desenvolvimento. Os autores ainda propõem um *parser confusion attack*
  que esconde pacotes do SBOM e publicam um benchmark.
- **Limitações declaradas:** não há verdade de referência geral, são só 4 ferramentas e só o modo filesystem (o Trivy
  pode se comportar de outro modo em imagem ou `rootfs`).
- **Relação com nosso trabalho:** motiva os cenários S3 (sem lockfile) e S4 e a comparação `trivy fs` × `trivy rootfs`.
  Não mede vulnerabilidades nem tempo.

## Ficha 3 — O'Donoghue et al. (2024), *Impacts of SBOM Generation on Vulnerability Detection* (ACM SCORED '24)

- **DOI:** 10.1145/3689944.3696164
- **Perguntas:** (RQ1) qual o impacto do gerador e (RQ2) do formato de SBOM sobre as vulnerabilidades detectadas em
  imagens Docker?
- **Método:** **2.313 imagens** Docker (100 imagens mais baixadas, até 25 tags cada). Geradores Syft 0.102.0 e Trivy
  0.49.0, formatos CycloneDX 1.5 e SPDX 2.3, analisadores Trivy 0.49.0, Grype 0.74.3 e CVE-bin-tool 3.2.1. Restaram 1.303
  SBOMs por corpus depois das falhas (43,7% de exclusão). A análise usa contagens, *bootstrap* e Cohen's *d*.
  **Não há verdade de referência.**
- **Resultados:** a contagem de vulnerabilidades varia muito conforme o gerador. Com o Grype como analisador, só **2%**
  dos SBOMs dão contagem idêntica ao trocar o gerador; com o Trivy, só 12% (CDX). Há efeito de "mesmo fornecedor" (Syft +
  Grype e Trivy + Trivy reportam mais). O efeito do formato é pequeno.
- **Limitações declaradas:** possíveis bugs nas versões, bases atualizadas em momentos diferentes, alta taxa de
  exclusão e só 3 analisadores.
- **Relação com nosso trabalho:** é a mesma combinação de ferramentas (sem o OSV-Scanner), mas em contêineres e medindo
  *discordância*, não acerto. Nós medimos precisão e revocação contra uma verdade de referência e incluímos o tempo.

## Ficha 4 — Benedetti et al. (2025), *The Impact of SBOM Generators on Vulnerability Assessment in Python: A Comparison and a Novel Approach* (ACNS Workshops, LNCS)

- **DOI:** 10.1007/978-3-031-95764-2_19
- **Perguntas:** (RQ1) quanto a geração do SBOM impacta a detecção de vulnerabilidades? (RQ2) como melhorar a geração?
- **Método:** **1.000 pacotes PyPI** em amostra estratificada por gerenciador de build. Geradores: cdxgen, Syft, Trivy,
  ORT e GH-sbom. Scanner: Grype. A verdade de referência vem de instalar cada pacote em um *venv*, rodar `pip freeze` e
  passar o resultado ao `pip-audit`. As métricas são Jaccard, precisão, revocação, FP e FN.
- **Resultados:** todos os geradores existentes têm desempenho baixo na detecção. Revocação: Syft 15,61%, Trivy 14,01%,
  cdxgen 21,42%. Em média, **75% das dependências listadas nos SBOMs não são de fato instaladas**. A ferramenta proposta,
  PIP-sbom, chega a Jaccard de 78,39%, precisão de 80,95% e revocação de 80,26%, com cerca de 10× menos FP.
- **Limitações declaradas:** escopo restrito a Python, seleção manual das ferramentas, verdade de referência dependente
  das bases do `pip-audit` e divergência de identificadores corrigida à mão.
- **Relação com nosso trabalho:** é o desenho mais próximo do nosso (verdade de referência e precisão/revocação), mas
  em Python, com um único scanner e sem tempo. Nós replicamos a ideia em npm, com 3 scanners.

## Ficha 5 — Nemoto et al. (2026), *Characterizing Scanner Variability in SBOM-Based Vulnerability Triage for Software Supply Chain Security* (IEEE ICOCO 2026)

- **DOI:** 10.1109/ICOCO71370.2026.11792770
- **Problema:** mesmo com o **mesmo SBOM** como entrada, scanners diferentes reportam conjuntos diferentes de CVEs, o
  que afeta a triagem.
- **Método (segundo o resumo):** compara **Grype, Trivy e OSV-Scanner** em **5 sistemas open source**. As métricas são
  cobertura, similaridade de Jaccard par a par e proporção de CVEs vistos por um único scanner. O recorte inclui CVSS ≥ 7,0
  e o catálogo CISA KEV.
- **Resultados (segundo o resumo):** há variabilidade substancial mesmo para vulnerabilidades graves e conhecidamente
  exploradas. No caso mais assimétrico, um scanner cobriu 99,3% da união de CVEs com CVSS ≥ 7,0, enquanto **77,1% dos
  CVEs foram vistos por apenas um scanner**. Algumas ferramentas perderam boa parte da união KEV.
- **Limitações:** a referência é a *união* dos scanners, não uma verdade de referência independente. Outros detalhes
  devem ser conferidos no texto completo.
- **Relação com nosso trabalho:** usa exatamente os nossos 3 scanners. Nós contrastamos com um cenário controlado (npm,
  vulnerabilidades plantadas) para separar a variação causada pelo **scanner** da variação causada pelo **SBOM/artefato**.

---

## Tabela comparativa

| Artigo | Ano / veículo | Ecossistema / corpus | Geradores | Scanners | Formatos | Verdade de referência | Mede tempo? | Varia tipo de artefato? | Principal achado |
|---|---|---|---|---|---|---|---|---|---|
| Rabbi et al. | 2024 / SAC | npm, 50 projetos | ORT, cnn, Syft, cdxgen | — | CycloneDX | `npm list` | Não | Não (todos com lockfile) | Grande variação na extração de componentes |
| Yu et al. | 2024 / DSN | multilíngue, 7.876 repos | Trivy, Syft, sbom-tool, GitHub DG | — | CDX, SPDX | Só Python | Não | Parcial (observa 47% sem lockfile) | SBOMs inconsistentes; omissões; ataque de confusão de parser |
| O'Donoghue et al. | 2024 / SCORED | Docker, 2.313 imagens | Syft, Trivy | Grype, Trivy, CVE-bin-tool | CDX, SPDX | Não | Não | Não | Gerador muda muito a contagem de vulnerabilidades; formato pouco |
| Benedetti et al. | 2025 / ACNS-W | PyPI, 1.000 pacotes | cdxgen, Syft, Trivy, ORT, GH-sbom | Grype | CDX | venv + pip-audit | Não | Não | Revocação ≤ 21% nos geradores atuais; PIP-sbom ~80% |
| Nemoto et al. | 2026 / ICOCO | 5 sistemas OSS | (SBOM fixo) | Grype, Trivy, OSV-Scanner | — | União dos scanners | Não | Não | 77,1% dos CVEs vistos por um só scanner |
| **Este trabalho** | 2026 | npm, 1 app controlada (113 pacotes) | Syft (dir/img), Trivy (fs/rootfs) | Grype, Trivy, OSV-Scanner | CDX, SPDX | lockfile + `npm audit` (GHSA), 9 vulns plantadas | **Sim** | **Sim** (4 cenários) | ver `results/resumo.md` |

## Estado da arte (síntese)

A literatura de 2024–2026 converge em um diagnóstico: o SBOM gerado automaticamente **não é confiável por padrão**.
Rabbi et al. e Yu et al. mostram que geradores populares omitem ou duplicam componentes, e que Syft e Trivy nem leem o
`package.json` sem lockfile. O'Donoghue et al. e Benedetti et al. mostram que essa variação passa para a detecção de
vulnerabilidades: trocar o gerador muda a contagem de achados (Docker), e a revocação dos geradores atuais fica abaixo
de 22% em Python. Nemoto et al. mostram que, mesmo com o SBOM fixo, Grype, Trivy e OSV-Scanner discordam bastante. Os
estudos são de larga escala e, com exceção de Benedetti et al., não têm verdade de referência independente. Nenhum isola
o **tipo de artefato** nem mede o **tempo extra** do pipeline. Essa é a lacuna que o nosso trabalho ataca
(ver `docs/03_metodologia.md`).
