"""
build_ground_truth.py — Constrói a "verdade de referência" (ground truth) de vulnerabilidades.

Fonte independente dos três scanners avaliados: o `npm audit`, que consulta o GitHub Advisory
Database (GHSA) pelo registro do npm e aplica a semântica de versões (semver) do próprio npm.
Os aliases CVE de cada GHSA são obtidos na API pública do OSV.dev apenas para permitir casar
achados reportados com ID CVE (ex.: Trivy) com o GHSA correspondente.

Cada linha foi depois conferida manualmente contra a faixa afetada publicada no advisory
(coluna `faixa_afetada`) — ver docs/metodologia.md, seção "Verdade de referência".

Uso:  python scripts/build_ground_truth.py
Saída: data/ground_truth/vulnerabilidades.csv
"""
import csv
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"
OUT = ROOT / "data" / "ground_truth" / "vulnerabilidades.csv"


def main() -> int:
    npm = "npm.cmd" if sys.platform == "win32" else "npm"
    p = subprocess.run([npm, "audit", "--json"], cwd=APP, capture_output=True)
    audit = json.loads(p.stdout)
    lock = json.loads((APP / "package-lock.json").read_text(encoding="utf-8"))
    rows = []
    for pkg, info in sorted(audit["vulnerabilities"].items()):
        version = lock["packages"][f"node_modules/{pkg}"]["version"]
        for via in info["via"]:
            if not isinstance(via, dict):        # dependência transitiva apontando para outro pacote
                continue
            ghsa = via["url"].rstrip("/").split("/")[-1]
            with urllib.request.urlopen(f"https://api.osv.dev/v1/vulns/{ghsa}") as r:
                osv = json.load(r)
            cves = sorted(a for a in osv.get("aliases", []) if a.startswith("CVE-"))
            rows.append({
                "pacote": pkg, "versao": version, "ghsa": ghsa, "cves": ";".join(cves),
                "severidade": via["severity"], "faixa_afetada": via["range"],
                "titulo": via["title"], "plantada": "sim",
            })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} vulnerabilidades gravadas em {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
