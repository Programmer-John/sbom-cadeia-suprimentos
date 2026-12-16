# Roteiro dos vídeos — cada integrante explica a sua parte

Duração sugerida: **3 a 5 minutos por pessoa**. Formato: tela compartilhada com o arquivo indicado aberto e a pessoa
narrando. Ordem de apresentação: 1 → 5, seguindo a lógica do artigo.

---

## 1. João Guilherme — Líder da equipe / Product Owner · *Introdução e Trabalhos Relacionados*

**Arquivos na tela:** `docs/01_proposta.md`, `docs/02_fichamentos_e_tabela.md`, Tabela 1 do artigo.

1. **Apresentação (20 s):** "Sou o João Guilherme, líder do grupo e Product Owner. Organizei as tarefas no GitHub e
   fiquei com a introdução e os trabalhos relacionados."
2. **O problema (1 min):** um software moderno é feito de peças de terceiros. Nossa API tem 15 dependências, mas
   instala 113 pacotes. Se uma peça tem falha, o sistema todo herda a falha: é o ataque à *cadeia de suprimentos*.
   Exemplos conhecidos: SolarWinds e Log4Shell.
3. **O que é SBOM (1 min):** é a "lista de ingredientes" do software. Cada componente aparece com nome e versão.
   O governo dos EUA passou a exigir o SBOM (Ordem Executiva 14028 / NTIA), e há dois formatos padrão: CycloneDX e SPDX.
   Ferramentas como Syft e Trivy **geram** a lista, e scanners como Grype, Trivy e OSV-Scanner **comparam** a lista
   com bases de vulnerabilidades.
4. **O que os 5 artigos mostraram (1,5 min), um por frase:**
   - Rabbi (2024): geradores de SBOM para npm erram componentes.
   - Yu (2024): Syft e Trivy não leem o `package.json` sozinho, e 47% dos projetos JavaScript não têm lockfile.
   - O'Donoghue (2024): trocar o gerador muda muito as vulnerabilidades encontradas em contêineres.
   - Benedetti (2025): em Python, os geradores encontram no máximo cerca de 21% das vulnerabilidades.
   - Nemoto (2026): os três scanners que usamos discordam muito entre si.
5. **A lacuna (30 s):** esses estudos medem *quanto as ferramentas discordam*, mas não *quanto acertam*. Também não
   testam o tipo de arquivo usado para gerar o SBOM nem medem o tempo. Foi isso que o nosso trabalho fez.

> **Dica:** é uma parte conceitual. Não precisa explicar código nem números do experimento, só contar a história.

---

## 2. Paulo Cardoso — *Execução dos scanners e métricas*

**Arquivos na tela:** `data/processed/vulnerabilidades.csv`, `results/figures/fig_revocacao.png`, `logs/`.

1. Os três scanners rodaram de duas formas: **direto** na pasta do projeto e **a partir de cada SBOM**.
2. As métricas: VP (vulnerabilidade real encontrada), FP (alarme falso), FN (vulnerabilidade real não encontrada),
   precisão e revocação. A métrica principal é a revocação: quantas das 9 vulnerabilidades plantadas apareceram.
3. Mostrar a Figura de revocação: o resultado é **tudo (9/9) ou nada (0/9)**, conforme o SBOM esteja completo ou vazio.
4. O único FP: o Trivy reporta `NSWG-ECO-516`, que é uma duplicata do CVE-2020-8203 com outro identificador.
5. Cada medição foi repetida 3 vezes, e usamos a mediana do tempo.

---

## 3. Jefferson Alves — *Código, geração de SBOMs e reprodutibilidade*

**Arquivos na tela:** `app/package.json`, `poc/run_experiment.py`, `README.md`, terminal rodando `.\run.ps1 --reps 1`.

1. A aplicação-alvo é uma API de pedidos em Express. Ela tem 15 dependências, e 3 estão em versões vulneráveis de
   propósito: lodash 4.17.15, minimist 1.2.5 e jsonwebtoken 8.5.1.
2. Os **4 cenários**: S1 (com lockfile), S2 (instalado), S3 (só `package.json`) e S4 (`node_modules` sem lockfile).
3. Os SBOMs foram gerados com Syft e Trivy, cada um em 2 modos (padrão e "instalado") e em 2 formatos (CycloneDX e SPDX).
4. **Um comando roda tudo:** `.\run.ps1`. As versões das ferramentas são fixadas em `scripts/setup_tools.py`.
5. Mostrar onde ficam os SBOMs gerados (`data/raw/`) e o log (`logs/`).

---

## 4. Vinícius Mendes — *Metodologia, ameaças à validade e referências*

**Arquivos na tela:** `docs/03_metodologia.md`, `references/verificacao_doi.md`.

1. As 3 perguntas de pesquisa e as hipóteses H1, H2 e H3.
2. A **verdade de referência**: os componentes vêm do lockfile, e as vulnerabilidades vêm do `npm audit` (GitHub
   Advisory Database), uma fonte independente dos scanners. São 9 vulnerabilidades.
3. O **modelo de ameaça**: o perigo é o *ponto cego silencioso*, quando o SBOM está incompleto e o relatório sai "limpo".
4. **Ameaças à validade:** é um único projeto pequeno; a referência usa a mesma família de dados (GHSA); as bases
   foram congeladas em 16/12/2026; e o bug do `.gitignore` no OSV-Scanner foi encontrado e corrigido.
5. Os DOIs foram conferidos no doi.org e no Crossref, e as referências estão em BibTeX e ABNT.

---

## 5. Sávio Vinícius — Scrum Master · *Resultados, conclusão e entrega*

**Arquivos na tela:** Figuras 2 e 4 do artigo, `results/resumo.md`, GitHub (board, issues, tags, PR).

1. **PP1:** com lockfile, os SBOMs cobrem 100% dos pacotes. Sem lockfile, ficam vazios no modo padrão.
2. **PP2:** com SBOM completo, os 3 scanners acham 9/9. Com SBOM vazio, os 3 acham 0/9 e não dão erro. Isso
   aconteceu em 54 das 108 configurações.
3. **PP3:** o SBOM custa no máximo cerca de 1,4 s a mais. O OSV-Scanner é o mais lento (cerca de 11 s), porque
   carrega a base de dados offline.
4. **Conclusão:** o elo fraco é o **artefato**, não o scanner. Recomendações: versionar o lockfile, usar o modo
   certo de geração e validar o SBOM antes de confiar no relatório.
5. **Organização:** mostrar o board (A fazer / Em andamento / Revisão / Concluído), as 22 issues, as tags
   `sprint-1` a `sprint-4` e `v1.0`, e o Pull Request para o Product Owner.
