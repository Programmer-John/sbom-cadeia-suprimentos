"""
make_architecture.py — Desenha o diagrama da arquitetura da PoC (results/figures/arquitetura.{pdf,png}).
Uso: python scripts/make_architecture.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "results" / "figures"
OUT.mkdir(parents=True, exist_ok=True)
TEXT, TEXT2, EDGE = "#191919", "#666666", "#9a9a9a"
FILL = {"in": "#eef4fc", "gen": "#fdeee6", "scan": "#e6f7f3", "data": "#f4f4f4", "out": "#ffffff"}

fig, ax = plt.subplots(figsize=(7.6, 3.4))
ax.set_xlim(0, 100)
ax.set_ylim(0, 50)
ax.axis("off")


def box(x, y, w, h, title, body="", kind="in", bold=True):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.3,rounding_size=1.2",
                                facecolor=FILL[kind], edgecolor=EDGE, linewidth=0.8))
    ax.text(x + w / 2, y + h - 2.2, title, ha="center", va="top", fontsize=7.0,
            fontweight="bold" if bold else "normal", color=TEXT)
    if body:
        ax.text(x + w / 2, y + h - 6.8, body, ha="center", va="top", fontsize=5.8, color=TEXT2, linespacing=1.35)
    return (x, y, w, h)


def arrow(p, q, label="", style="-|>", ls="-", rad=0.0):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=9, color=TEXT2, linewidth=0.9,
                                 linestyle=ls, connectionstyle=f"arc3,rad={rad}"))
    if label:
        ax.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 + 1.2, label, ha="center", fontsize=6, color=TEXT2,
                style="italic")


app = box(0.5, 16, 12, 18, "App-alvo", "", "in")
ax.text(6.5, 23.5, "Node.js\n15 deps diretas\n113 pacotes\n3 vulneráveis", ha="center", va="center",
        fontsize=5.8, color=TEXT2, linespacing=1.4)
box(16, 4, 15, 40, "Cenários", "", "in")
for i, (n, d) in enumerate([("S1 lockfile", "package.json + lock"), ("S2 instalado", "S1 + node_modules"),
                            ("S3 manifesto", "só package.json"), ("S4 sem lock", "node_modules s/ lock")]):
    y = 35 - i * 8.2
    ax.text(23.5, y, n, ha="center", fontsize=6.4, fontweight="bold", color=TEXT)
    ax.text(23.5, y - 2.6, d, ha="center", fontsize=5.5, color=TEXT2)
box(36, 18, 17, 22, "Geradores", "Syft: dir | img\nTrivy: fs | rootfs\n\nCycloneDX\nSPDX", "gen")
box(59, 18, 17, 22, "Scanners", "Grype\nTrivy\nOSV-Scanner", "scan")
box(59, 1, 17, 12, "Bases locais", "congeladas e datadas\n(Grype, Trivy, OSV)", "data")
box(82, 18, 17.5, 22, "Métricas", "cobertura · Jaccard\nVP · FP · FN\nprecisão · revocação\ntempo extra", "out")
box(82, 1, 17.5, 12, "Verdade de ref.", "lockfile (componentes)\nnpm audit / GHSA", "data")

arrow((12.8, 25), (16, 25))
arrow((31.3, 29), (36, 29), "")
ax.text(33.6, 30.3, "gera", ha="center", fontsize=6, color=TEXT2, style="italic")
arrow((53.3, 29), (59, 29))
ax.text(56.1, 30.3, "SBOM", ha="center", fontsize=6, color=TEXT2, style="italic")
arrow((31.3, 42), (67.5, 40.3), "", ls="--", rad=-0.18)
ax.text(49.5, 46.6, "varredura direta (sem SBOM)", ha="center", fontsize=6, color=TEXT2, style="italic")
arrow((67.5, 13.3), (67.5, 18))
arrow((76.3, 29), (82, 29))
ax.text(79.1, 30.3, "achados", ha="center", fontsize=6, color=TEXT2, style="italic")
arrow((90.7, 13.3), (90.7, 18))
arrow((44.5, 17.7), (82, 21), "", rad=0.25)
ax.text(47.5, 11.5, "componentes\ndo SBOM", ha="center", fontsize=6, color=TEXT2, style="italic")
for ext in ("pdf", "png"):
    fig.savefig(OUT / f"arquitetura.{ext}", bbox_inches="tight", dpi=220)
print("ok", OUT / "arquitetura.pdf")
