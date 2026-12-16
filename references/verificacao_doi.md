# Verificação dos DOIs (Pessoa 4)

Data da conferência: **16/12/2026**.

Método: cada DOI foi resolvido em `https://doi.org/<DOI>` (negociação de conteúdo
`Accept: application/x-bibtex`) e conferido na API do Crossref
(`https://api.crossref.org/works/<DOI>`). Título, autores, ano, veículo e páginas
batem com o que está em `referencias.bib`. Para refazer:

```bash
curl -sL -H "Accept: application/x-bibtex" https://doi.org/10.1145/3605098.3635927
```

| # | Chave BibTeX | DOI | Resolve? | Ano | Veículo (Crossref) |
|---|---|---|---|---|---|
| 1 | Rabbi2024npm | 10.1145/3605098.3635927 | ✅ | 2024 | SAC '24 (ACM), p. 1233–1241 |
| 2 | Yu2024Correctness | 10.1109/DSN58291.2024.00018 | ✅ | 2024 | DSN 2024 (IEEE), p. 29–36 |
| 3 | ODonoghue2024Impacts | 10.1145/3689944.3696164 | ✅ | 2024* | SCORED '24 / CCS '24 (ACM), p. 67–76 |
| 4 | Benedetti2025Python | 10.1007/978-3-031-95764-2_19 | ✅ | 2025 | ACNS Workshops, LNCS (Springer), p. 487–509 |
| 5 | Nemoto2026Variability | 10.1109/ICOCO71370.2026.11792770 | ✅ | 2026 | ICOCO 2026 (IEEE), p. 1–8 |
| 6 | Stalnaker2024BOMs | 10.1145/3597503.3623347 | ✅ | 2024 | ICSE '24 (ACM), p. 1–13 |
| 7 | Nocera2025Adoption | 10.1016/j.jss.2025.112540 | ✅ | 2025 | J. Systems and Software, v. 230 |
| 8 | ManziMuneza2025NTIA | 10.1109/SANER-C66551.2025.00019 | ✅ | 2025 | SANER-C 2025 (IEEE), p. 81–88 |

\* O Crossref registra a data de emissão "2023-11-19" para o DOI 3, mas o próprio registro
indica *Proceedings of the 2024 Workshop on SCORED* (evento CCS '24, outubro de 2024).
Usamos 2024, que é o ano do evento e dos anais.
