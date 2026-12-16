"""
make_figures.py — Gera as figuras (PDF + PNG) e as tabelas LaTeX a partir de data/processed/.

Uso:  python scripts/make_figures.py
Saídas:
  results/figures/fig_cobertura.{pdf,png}     cobertura de componentes (cenário × gerador)
  results/figures/fig_revocacao.{pdf,png}     VP/9 por scanner e entrada (cenário × configuração)
  results/figures/fig_tempo.{pdf,png}         tempo total do pipeline (geração + varredura), S2
  artigo/tabelas/*.tex                        tabelas incluídas no artigo
  results/resumo.md                           resumo textual dos números
"""
import csv
import json
from collections import defaultdict
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PROC = ROOT / "data" / "processed"
FIG = ROOT / "results" / "figures"
TAB = ROOT / "artigo" / "tabelas"
FIG.mkdir(parents=True, exist_ok=True)
TAB.mkdir(parents=True, exist_ok=True)

SCEN = ["S1-lockfile", "S2-instalado", "S3-manifesto", "S4-sem-lock"]
SCEN_LBL = {"S1-lockfile": "S1\nlockfile", "S2-instalado": "S2\ninstalado",
            "S3-manifesto": "S3\nmanifesto", "S4-sem-lock": "S4\nsem lock"}
GENS = ["syft", "syft-img", "trivy", "trivy-rootfs"]
GEN_LBL = {"syft": "Syft (dir)", "syft-img": "Syft (img)", "trivy": "Trivy (fs)", "trivy-rootfs": "Trivy (rootfs)"}
SCANNERS = ["grype", "trivy", "osv-scanner"]
SC_LBL = {"grype": "Grype", "trivy": "Trivy", "osv-scanner": "OSV-Scanner"}

# Paleta validada (skill dataviz): rampa sequencial azul e duas cores categóricas
BLUE, ORANGE = "#257de0", "#f47230"
TEXT, TEXT2, GRID = "#191919", "#666666", "#dddddd"
SEQ = LinearSegmentedColormap.from_list("seq_blue", ["#f3f7fd", "#9cc3f0", "#257de0", "#0b3d78"])

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.edgecolor": GRID, "axes.labelcolor": TEXT,
    "xtick.color": TEXT2, "ytick.color": TEXT2, "axes.titlesize": 10, "axes.titleweight": "bold",
    "pdf.fonttype": 42,
})


def read(name):
    with open(PROC / name, encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


comp = read("componentes.csv")
vul = read("vulnerabilidades.csv")
n_gt_comp = int(comp[0]["vp"]) + int(comp[0]["ausentes"])
GT_V = 9


def save(fig, name):
    for ext in ("pdf", "png"):
        fig.savefig(FIG / f"{name}.{ext}", bbox_inches="tight", dpi=200)
    plt.close(fig)


def heat(ax, data, rows, cols, fmt, vmax):
    ax.imshow(data, cmap=SEQ, vmin=0, vmax=vmax, aspect="auto")
    for i in range(len(rows)):
        for j in range(len(cols)):
            v = data[i][j]
            ax.text(j, i, fmt(v), ha="center", va="center", fontsize=8,
                    color="white" if v > 0.55 * vmax else TEXT)
    ax.set_xticks(range(len(cols)), cols)
    ax.set_yticks(range(len(rows)), rows)
    ax.tick_params(length=0)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xticks([x - 0.5 for x in range(1, len(cols))], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, len(rows))], minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0)


# ---------------- Figura 1: cobertura de componentes ----------------
cov = {(r["cenario"], r["gerador"], r["formato"]): r for r in comp}
same_fmt = all(cov[(s, g, "cyclonedx")]["vp"] == cov[(s, g, "spdx")]["vp"] for s in SCEN for g in GENS)
data = [[int(cov[(s, g, "cyclonedx")]["vp"]) for g in GENS] for s in SCEN]
fig, ax = plt.subplots(figsize=(5.2, 2.6))
heat(ax, data, [SCEN_LBL[s].replace("\n", " ") for s in SCEN], [GEN_LBL[g] for g in GENS],
     lambda v: f"{v}/{n_gt_comp}", n_gt_comp)
ax.xaxis.tick_top()
save(fig, "fig_cobertura")

# ---------------- Figura 2: vulnerabilidades plantadas detectadas ----------------
vk = {(r["cenario"], r["scanner"], r["entrada"]): r for r in vul}
entradas = ["direto"] + [f"{g}-cyclonedx" for g in GENS]
ent_lbl = {"direto": "direto", **{f"{g}-cyclonedx": f"via {GEN_LBL[g]}" for g in GENS}}
rows, data = [], []
for sc in SCANNERS:
    for e in entradas:
        rows.append(f"{SC_LBL[sc]} · {ent_lbl[e]}")
        data.append([int(vk[(s, sc, e)]["vp"]) for s in SCEN])
fig, ax = plt.subplots(figsize=(5.0, 5.2))
heat(ax, data, rows, [SCEN_LBL[s] for s in SCEN], lambda v: f"{v}/{GT_V}", GT_V)
ax.xaxis.tick_top()
for y in (len(entradas) - 0.5, 2 * len(entradas) - 0.5):
    ax.axhline(y, color=TEXT2, linewidth=1)
save(fig, "fig_revocacao")

# ---------------- Figura 3: tempo do pipeline (S2, CycloneDX) ----------------
gen_t = {(r["cenario"], r["gerador"], r["formato"]): float(r["tempo_geracao_s"]) for r in comp}
fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.4), sharex=False)
for ax, sc in zip(axes, SCANNERS):
    labels, scan_t, gen_v = [], [], []
    for e in entradas:
        r = vk[("S2-instalado", sc, e)]
        labels.append(ent_lbl[e].replace("via ", ""))
        scan_t.append(float(r["tempo_varredura_s"]))
        gen_v.append(0.0 if e == "direto" else gen_t[("S2-instalado", e.rsplit("-", 1)[0], "cyclonedx")])
    y = list(range(len(labels)))[::-1]
    ax.barh(y, gen_v, color=ORANGE, height=0.6, label="geração do SBOM")
    ax.barh(y, scan_t, left=gen_v, color=BLUE, height=0.6, label="varredura")
    for yi, g, s in zip(y, gen_v, scan_t):
        ax.text(g + s, yi, f" {g + s:.1f}s", va="center", fontsize=7, color=TEXT)
    ax.set_yticks(y, labels if sc == SCANNERS[0] else [""] * len(labels))
    ax.set_title(SC_LBL[sc], loc="left")
    ax.set_xlim(0, max(g + s for g, s in zip(gen_v, scan_t)) * 1.35)
    ax.grid(axis="x", color=GRID, linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel("segundos (mediana)")
axes[0].legend(loc="upper center", bbox_to_anchor=(1.7, -0.32), ncol=2, frameon=False)
save(fig, "fig_tempo")

# ---------------- Tabelas LaTeX ----------------
with open(TAB / "tab_componentes.tex", "w", encoding="utf-8") as fh:
    fh.write("\\begin{tabular}{llrrrrr}\n\\toprule\n")
    fh.write("Cenário & Gerador & Comp. & VP & Ausentes & Extras & Tempo (s) \\\\\n\\midrule\n")
    for s in SCEN:
        for i, g in enumerate(GENS):
            r = cov[(s, g, "cyclonedx")]
            name = s if i == 0 else ""
            fh.write(f"{name} & {GEN_LBL[g]} & {r['componentes_npm']} & {r['vp']} & {r['ausentes']} & "
                     f"{r['extras']} & {float(r['tempo_geracao_s']):.2f} \\\\\n")
        if s != SCEN[-1]:
            fh.write("\\midrule\n")
    fh.write("\\bottomrule\n\\end{tabular}\n")

with open(TAB / "tab_vulnerabilidades.tex", "w", encoding="utf-8") as fh:
    fh.write("\\begin{tabular}{llrrrrrr}\n\\toprule\n")
    fh.write("Scanner & Entrada & \\multicolumn{4}{c}{VP (de 9) por cenário} & FP & Extra (s) \\\\\n")
    fh.write(" & & S1 & S2 & S3 & S4 & (S1) & (S2) \\\\\n\\midrule\n")
    for sc in SCANNERS:
        for i, e in enumerate(entradas):
            vps = " & ".join(vk[(s, sc, e)]["vp"] for s in SCEN)
            fh.write(f"{SC_LBL[sc] if i == 0 else ''} & {ent_lbl[e]} & {vps} & {vk[('S1-lockfile', sc, e)]['fp']} & "
                     f"{float(vk[('S2-instalado', sc, e)]['tempo_extra_s']):+.2f} \\\\\n")
        if sc != SCANNERS[-1]:
            fh.write("\\midrule\n")
    fh.write("\\bottomrule\n\\end{tabular}\n")

# ---------------- Resumo textual ----------------
lines = ["# Resumo dos resultados (gerado por scripts/make_figures.py)", "",
         f"- Componentes no lockfile (verdade de referência): {n_gt_comp}",
         f"- CycloneDX e SPDX com os mesmos componentes em todos os casos: {'sim' if same_fmt else 'NÃO'}", ""]
fmt_same_v = all(vk[(s, sc, f"{g}-cyclonedx")]["vp"] == vk[(s, sc, f"{g}-spdx")]["vp"] and
                 vk[(s, sc, f"{g}-cyclonedx")]["fp"] == vk[(s, sc, f"{g}-spdx")]["fp"]
                 for s in SCEN for sc in SCANNERS for g in GENS)
lines.append(f"- Achados idênticos entre CycloneDX e SPDX para todo scanner/gerador/cenário: {'sim' if fmt_same_v else 'NÃO'}")
lines += ["", "| cenário | scanner | entrada | achados | VP | FP | FN | rev. | t_var | t_total | extra |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
for r in vul:
    lines.append(f"| {r['cenario']} | {r['scanner']} | {r['entrada']} | {r['achados']} | {r['vp']} | {r['fp']} | "
                 f"{r['fn']} | {r['revocacao']} | {r['tempo_varredura_s']} | {r['tempo_total_s']} | {r['tempo_extra_s']} |")
lines += ["", "| cenário | gerador | formato | comp. | VP | ausentes | extras | cobertura | jaccard | t_ger |",
          "|---|---|---|---|---|---|---|---|---|---|"]
for r in comp:
    lines.append("| " + " | ".join(r[k] for k in ["cenario", "gerador", "formato", "componentes_npm", "vp", "ausentes",
                                                    "extras", "cobertura", "jaccard", "tempo_geracao_s"]) + " |")
(ROOT / "results" / "resumo.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("Figuras em", FIG, "| tabelas em", TAB, "| resumo em results/resumo.md")

# ---------------- Deixa a pasta artigo/ autocontida (pronta para o Overleaf) ----------------
import shutil  # noqa: E402

(ROOT / "artigo" / "figuras").mkdir(exist_ok=True)
for pdf in FIG.glob("*.pdf"):
    shutil.copy2(pdf, ROOT / "artigo" / "figuras" / pdf.name)
shutil.copy2(ROOT / "references" / "referencias.bib", ROOT / "artigo" / "referencias.bib")
print("Figuras e referencias.bib copiadas para artigo/ (envie a pasta artigo/ inteira ao Overleaf)")
