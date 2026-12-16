"""
run_experiment.py — Prova de conceito (PoC) do projeto
"Cadeia de suprimentos de software e SBOM".

UM ÚNICO COMANDO executa todo o experimento:

    python poc/run_experiment.py            # 3 repetições (padrão)
    python poc/run_experiment.py --reps 1   # execução rápida

O que o script faz (ver docs/metodologia.md):
  1. Prepara quatro cenários a partir de app/ (mesmo projeto, artefatos diferentes):
       S1-lockfile   -> package.json + package-lock.json (repositório de código-fonte)
       S2-instalado  -> S1 + node_modules instalado via `npm ci` (ambiente de build)
       S3-manifesto  -> apenas package.json, sem lockfile (repositório sem lock versionado)
       S4-sem-lock   -> node_modules sem nenhum lockfile (artefato "achatado" de deploy)
  2. Gera SBOMs com Syft e Trivy, cada um em dois modos de catalogação
       (padrão de diretório e "artefato instalado"), nos formatos CycloneDX e SPDX
       (8 SBOMs por cenário).
  3. Executa os scanners Grype, Trivy e OSV-Scanner:
       - varredura DIRETA do diretório (sem SBOM)            -> linha de base
       - varredura A PARTIR de cada um dos 4 SBOMs           -> pipeline SBOM
  4. Compara componentes (SBOM x lockfile) e vulnerabilidades (scanner x ground truth).
  5. Grava dados brutos em data/raw/, métricas em data/processed/ e log em logs/.

Todas as bases de vulnerabilidades são usadas em modo LOCAL/offline durante a medição,
para que o tempo não dependa da rede e o resultado seja reproduzível com o mesmo snapshot.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import shutil
import statistics
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "app"
WORK = ROOT / "work"                       # área temporária (não versionada)
RAW = ROOT / "data" / "raw"
PROC = ROOT / "data" / "processed"
GT_DIR = ROOT / "data" / "ground_truth"
LOGS = ROOT / "logs"
SYSTEM = platform.system().lower()
EXE = ".exe" if SYSTEM == "windows" else ""
TOOLS = ROOT / "tools" / SYSTEM
CACHE = ROOT / "tools" / "cache"

SCENARIOS = ["S1-lockfile", "S2-instalado", "S3-manifesto", "S4-sem-lock"]
# syft / trivy          -> modo padrão para diretórios (`syft dir:` e `trivy fs`): lê lockfiles
# syft-img / trivy-rootfs -> modo "artefato instalado": lê package.json dentro de node_modules
GENERATORS = ["syft", "syft-img", "trivy", "trivy-rootfs"]
FORMATS = ["cyclonedx", "spdx"]
SCANNERS = ["grype", "trivy", "osv-scanner"]

# Variáveis de ambiente: caches locais e nada de auto-update durante a medição
ENV = dict(os.environ)
ENV.update({
    "GRYPE_DB_CACHE_DIR": str(CACHE / "grype"),
    "GRYPE_DB_AUTO_UPDATE": "false",
    "GRYPE_DB_VALIDATE_AGE": "false",
    "GRYPE_CHECK_FOR_APP_UPDATE": "false",
    "SYFT_CHECK_FOR_APP_UPDATE": "false",
    "OSV_SCANNER_LOCAL_DB_CACHE_DIRECTORY": str(CACHE / "osv"),
    "TRIVY_CACHE_DIR": str(CACHE / "trivy"),
    "TRIVY_SKIP_DB_UPDATE": "true",
    "TRIVY_SKIP_JAVA_DB_UPDATE": "true",
    "TRIVY_DISABLE_TELEMETRY": "true",
})

LOG_FH = None


def log(msg: str) -> None:
    """Escreve no terminal e no arquivo de log da execução."""
    line = f"[{datetime.now().strftime('%H:%M:%S')}] {msg}"
    print(line, flush=True)
    if LOG_FH:
        LOG_FH.write(line + "\n")
        LOG_FH.flush()


def tool(name: str) -> str:
    path = TOOLS / f"{name}{EXE}"
    if not path.exists():
        sys.exit(f"Ferramenta {name} não encontrada em {path}. Rode: python scripts/setup_tools.py")
    return str(path)


def run(cmd: list[str], stdout_file: Path | None = None, ok_codes=(0,)) -> float:
    """Executa um comando, salva a saída padrão (se pedido) e devolve o tempo de parede em segundos."""
    t0 = time.perf_counter()
    with open(stdout_file, "wb") if stdout_file else open(os.devnull, "wb") as out:
        p = subprocess.run(cmd, stdout=out, stderr=subprocess.PIPE, env=ENV, cwd=ROOT)
    dt = time.perf_counter() - t0
    if p.returncode not in ok_codes:
        log(f"ERRO ({p.returncode}) em: {' '.join(cmd)}\n{p.stderr.decode(errors='replace')[-1500:]}")
        raise RuntimeError(cmd[0])
    return dt


# --------------------------------------------------------------------------------------
# 1. Preparação dos cenários
# --------------------------------------------------------------------------------------
def prepare_scenarios() -> dict[str, Path]:
    if WORK.exists():
        shutil.rmtree(WORK)
    dirs = {}
    s1 = WORK / "S1-lockfile"
    s1.mkdir(parents=True)
    for f in ("package.json", "package-lock.json"):
        shutil.copy2(APP / f, s1 / f)
    dirs["S1-lockfile"] = s1

    s2 = WORK / "S2-instalado"
    shutil.copytree(APP, s2, ignore=shutil.ignore_patterns("node_modules"))
    npm = "npm.cmd" if SYSTEM == "windows" else "npm"
    log("S2: instalando dependências com `npm ci` (exatamente o que está no lockfile)...")
    subprocess.run([npm, "ci", "--no-audit", "--no-fund", "--loglevel=error"], cwd=s2, check=True, env=ENV)
    dirs["S2-instalado"] = s2

    s3 = WORK / "S3-manifesto"
    s3.mkdir()
    shutil.copy2(APP / "package.json", s3 / "package.json")
    dirs["S3-manifesto"] = s3

    s4 = WORK / "S4-sem-lock"
    shutil.copytree(s2, s4)
    (s4 / "package-lock.json").unlink()
    (s4 / "node_modules" / ".package-lock.json").unlink(missing_ok=True)   # lockfile oculto do npm
    dirs["S4-sem-lock"] = s4
    return dirs


# --------------------------------------------------------------------------------------
# 2. Geração de SBOM e varreduras
# --------------------------------------------------------------------------------------
def sbom_path(out: Path, gen: str, fmt: str) -> Path:
    # O OSV-Scanner reconhece o formato pelo sufixo do arquivo (.cdx.json / .spdx.json)
    return out / f"sbom_{gen}.{ 'cdx' if fmt == 'cyclonedx' else 'spdx'}.json"


def generate_sbom(gen: str, fmt: str, target: Path, dest: Path) -> float:
    if gen.startswith("syft"):
        o = "cyclonedx-json" if fmt == "cyclonedx" else "spdx-json"
        extra = ["--override-default-catalogers", "image"] if gen == "syft-img" else []
        return run([tool("syft"), f"dir:{target}", "-q", *extra, "-o", f"{o}={dest}"])
    o = "cyclonedx" if fmt == "cyclonedx" else "spdx-json"
    sub = "rootfs" if gen == "trivy-rootfs" else "fs"
    return run([tool("trivy"), sub, "-q", "--format", o, "--output", str(dest), str(target)])


def scan(scanner: str, mode: str, target: Path, dest: Path) -> float:
    """mode = 'direto' (diretório) ou caminho de um SBOM."""
    if scanner == "grype":
        src = f"dir:{target}" if mode == "direto" else f"sbom:{mode}"
        return run([tool("grype"), src, "-q", "-o", "json"], dest)
    if scanner == "trivy":
        if mode == "direto":
            return run([tool("trivy"), "fs", "-q", "--scanners", "vuln", "--format", "json",
                        "--output", str(dest), str(target)])
        return run([tool("trivy"), "sbom", "-q", "--format", "json", "--output", str(dest), mode])
    # osv-scanner: saída 1 = "vulnerabilidades encontradas"; 128 = "nenhuma fonte de pacotes" (SBOM vazio).
    # Nenhum dos dois é falha de execução: ambos são resultados válidos do experimento.
    base = [tool("osv-scanner"), "scan", "source", "--offline-vulnerabilities", "--format", "json"]
    # --no-ignore: por padrão o OSV-Scanner pula caminhos listados no .gitignore (e work/ está nele)
    args = ["--no-ignore", "-r", str(target)] if mode == "direto" else ["-L", mode]
    return run(base + args, dest, ok_codes=(0, 1, 128))


# --------------------------------------------------------------------------------------
# 3. Normalização das saídas
# --------------------------------------------------------------------------------------
def npm_components_from_sbom(path: Path) -> set[tuple[str, str]]:
    """Extrai o conjunto (nome, versão) de pacotes npm declarados no SBOM (via PURL)."""
    doc = json.loads(path.read_text(encoding="utf-8"))
    purls = []
    if "components" in doc or "bomFormat" in doc:            # CycloneDX
        stack = list(doc.get("components", []))
        while stack:
            c = stack.pop()
            stack.extend(c.get("components", []) or [])
            if c.get("purl"):
                purls.append(c["purl"])
    else:                                                    # SPDX
        for p in doc.get("packages", []):
            for ref in p.get("externalRefs", []) or []:
                if ref.get("referenceType") == "purl":
                    purls.append(ref["referenceLocator"])
    comps = set()
    for purl in purls:
        if not purl.startswith("pkg:npm/"):
            continue
        body = purl[len("pkg:npm/"):].split("?")[0].split("#")[0]
        name, _, ver = body.rpartition("@")
        comps.add((name.replace("%40", "@"), ver))
    return comps


def findings(scanner: str, path: Path) -> set[tuple[str, str, frozenset]]:
    """Devolve {(pacote, versão, {ids e aliases})} para cada achado do scanner."""
    doc = json.loads(path.read_text(encoding="utf-8").strip() or "{}")
    out = set()
    if scanner == "grype":
        for m in doc.get("matches", []):
            ids = {m["vulnerability"]["id"]} | {r["id"] for r in m.get("relatedVulnerabilities", [])}
            out.add((m["artifact"]["name"], m["artifact"]["version"], frozenset(ids)))
    elif scanner == "trivy":
        for r in doc.get("Results", []) or []:
            for v in r.get("Vulnerabilities", []) or []:
                ids = {v["VulnerabilityID"]} | set(v.get("VendorIDs") or [])
                out.add((v["PkgName"], v["InstalledVersion"], frozenset(ids)))
    else:
        for r in doc.get("results", []) or []:
            for p in r.get("packages", []):
                for v in p.get("vulnerabilities", []):
                    ids = {v["id"]} | set(v.get("aliases") or [])
                    out.add((p["package"]["name"], p["package"]["version"], frozenset(ids)))
    return out


def canonical(fs: set, alias_to_ghsa: dict[str, str]) -> set[tuple[str, str, str]]:
    """Converte cada achado para a chave canônica (pacote, versão, GHSA).

    Achados sem GHSA conhecido mantêm o primeiro ID ordenado (ex.: um CVE),
    o que os faz cair como falso positivo e ser revisados manualmente."""
    keys = set()
    for name, ver, ids in fs:
        ghsa = next((i for i in sorted(ids) if i.startswith("GHSA-")), None)
        if ghsa is None:
            ghsa = next((alias_to_ghsa[i] for i in ids if i in alias_to_ghsa), sorted(ids)[0])
        keys.add((name, ver, ghsa))
    return keys


# --------------------------------------------------------------------------------------
# 4. Ground truth
# --------------------------------------------------------------------------------------
def lock_components() -> set[tuple[str, str]]:
    lock = json.loads((APP / "package-lock.json").read_text(encoding="utf-8"))
    comps = set()
    for key, meta in lock["packages"].items():
        if not key:          # a raiz "" é o próprio projeto
            continue
        name = meta.get("name") or key.split("node_modules/")[-1]
        comps.add((name, meta["version"]))
    return comps


def load_ground_truth():
    gt, alias = set(), {}
    with open(GT_DIR / "vulnerabilidades.csv", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            gt.add((row["pacote"], row["versao"], row["ghsa"]))
            for cve in filter(None, row["cves"].split(";")):
                alias[cve] = row["ghsa"]
    return gt, alias


# --------------------------------------------------------------------------------------
# 5. Orquestração
# --------------------------------------------------------------------------------------
def tool_versions() -> dict:
    def first_line(cmd):
        p = subprocess.run(cmd, capture_output=True, env=ENV)
        return (p.stdout or p.stderr).decode(errors="replace")
    v = {
        "data_execucao": datetime.now().isoformat(timespec="seconds"),
        "so": f"{platform.system()} {platform.release()} ({platform.machine()})",
        "python": platform.python_version(),
        "node": subprocess.run(["node", "--version"], capture_output=True).stdout.decode().strip(),
    }
    for name in ("syft", "grype", "trivy"):
        out = first_line([tool(name), "version"])
        v[name] = next((l.split(":", 1)[1].strip() for l in out.splitlines()
                        if l.lower().startswith("version")), out.strip()[:40])
    v["osv-scanner"] = first_line([tool("osv-scanner"), "--version"]).split()[2]
    grype_db = json.loads(first_line([tool("grype"), "db", "status", "-o", "json"]) or "{}")
    v["grype_db_construido_em"] = grype_db.get("built")
    trivy_meta = CACHE / "trivy" / "db" / "metadata.json"
    if trivy_meta.exists():
        v["trivy_db_atualizado_em"] = json.loads(trivy_meta.read_text())["UpdatedAt"]
    osv_zip = CACHE / "osv" / "osv-scalibr" / "npm" / "all.zip"
    if osv_zip.exists():
        v["osv_db_baixado_em"] = datetime.fromtimestamp(osv_zip.stat().st_mtime).isoformat(timespec="seconds")
    return v


def warm_up() -> None:
    """Garante que as bases locais existam (único passo que usa a rede)."""
    log("Verificando/baixando bases de vulnerabilidades locais (fora da medição)...")
    if not (CACHE / "grype").exists():
        e = dict(ENV, GRYPE_DB_AUTO_UPDATE="true")
        subprocess.run([tool("grype"), "db", "update"], env=e, check=True)
    if not (CACHE / "trivy" / "db").exists():
        e = dict(ENV, TRIVY_SKIP_DB_UPDATE="false")
        subprocess.run([tool("trivy"), "image", "--download-db-only"], env=e, check=True)
    if not (CACHE / "osv" / "osv-scalibr" / "npm" / "all.zip").exists():
        subprocess.run([tool("osv-scanner"), "scan", "source", "--offline-vulnerabilities",
                        "--download-offline-databases", "-L", str(APP / "package-lock.json")],
                       env=ENV, capture_output=True)
    # SBOMs do modo "instalado" também listam workflows do GitHub Actions encontrados dentro de
    # node_modules (pacotes publicados com a pasta .github/). Sem a base offline desse ecossistema,
    # o OSV-Scanner aborta. Baixamos só ela, com um SBOM mínimo de um único componente.
    if not (CACHE / "osv" / "osv-scalibr" / "GitHub Actions" / "all.zip").exists():
        WORK.mkdir(parents=True, exist_ok=True)
        stub = WORK / "stub_actions.cdx.json"
        stub.write_text(json.dumps({"bomFormat": "CycloneDX", "specVersion": "1.5", "version": 1, "components": [
            {"type": "library", "name": "actions/checkout", "version": "v4",
             "purl": "pkg:github/actions/checkout@v4"}]}), encoding="utf-8")
        subprocess.run([tool("osv-scanner"), "scan", "source", "--offline-vulnerabilities",
                        "--download-offline-databases", "-L", str(stub)], env=ENV, capture_output=True)


def main() -> int:
    global LOG_FH
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")   # acentos no console do Windows
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--reps", type=int, default=3, help="repetições de cada medição de tempo (padrão 3)")
    args = ap.parse_args()

    for d in (RAW, PROC, LOGS):
        d.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    LOG_FH = open(LOGS / f"run_{stamp}.log", "w", encoding="utf-8")
    log(f"Início do experimento — {args.reps} repetição(ões) por medição")

    warm_up()
    versions = tool_versions()
    (PROC / "versoes_ambiente.json").write_text(json.dumps(versions, indent=2, ensure_ascii=False), encoding="utf-8")
    log("Versões: " + json.dumps(versions, ensure_ascii=False))

    gt_vulns, alias = load_ground_truth()
    gt_comps = lock_components()
    log(f"Ground truth: {len(gt_comps)} componentes (lockfile) e {len(gt_vulns)} vulnerabilidades")

    dirs = prepare_scenarios()
    comp_rows, scan_rows, time_rows, detail_rows = [], [], [], []

    for sc in SCENARIOS:
        target, out = dirs[sc], RAW / sc
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        log(f"===== Cenário {sc} =====")

        # ---- 2a. geração de SBOMs ----
        gen_time = {}
        for gen in GENERATORS:
            for fmt in FORMATS:
                dest = sbom_path(out, gen, fmt)
                ts = [generate_sbom(gen, fmt, target, dest) for _ in range(args.reps)]
                gen_time[(gen, fmt)] = statistics.median(ts)
                for i, t in enumerate(ts):
                    time_rows.append([sc, "geracao_sbom", gen, fmt, "", i + 1, round(t, 3)])
                comps = npm_components_from_sbom(dest)
                tp = len(comps & gt_comps)
                union = comps | gt_comps
                comp_rows.append([sc, gen, fmt, len(comps), tp, len(gt_comps - comps), len(comps - gt_comps),
                                  round(tp / len(gt_comps), 4), round(tp / len(union), 4) if union else 0.0,
                                  round(gen_time[(gen, fmt)], 3)])
                for n, v in sorted(gt_comps - comps):
                    detail_rows.append([sc, f"sbom:{gen}/{fmt}", "componente_ausente", n, v, ""])
                for n, v in sorted(comps - gt_comps):
                    detail_rows.append([sc, f"sbom:{gen}/{fmt}", "componente_extra", n, v, ""])
                log(f"SBOM {gen}/{fmt}: {len(comps)} componentes npm ({tp}/{len(gt_comps)} do lockfile) "
                    f"em {gen_time[(gen, fmt)]:.2f}s")

        # ---- 2b. varreduras ----
        modes = [("direto", "-", "-")] + [(str(sbom_path(out, g, f)), g, f) for g in GENERATORS for f in FORMATS]
        for scanner in SCANNERS:
            base_time = None
            for mode, gen, fmt in modes:
                label = "direto" if mode == "direto" else f"{gen}-{fmt}"
                dest = out / f"scan_{scanner}_{label}.json"
                ts = [scan(scanner, mode, target, dest) for _ in range(args.reps)]
                t_scan = statistics.median(ts)
                for i, t in enumerate(ts):
                    time_rows.append([sc, "varredura", scanner, label, "", i + 1, round(t, 3)])
                found = canonical(findings(scanner, dest), alias)
                tp, fp, fn = found & gt_vulns, found - gt_vulns, gt_vulns - found
                prec = len(tp) / len(found) if found else 0.0
                rec = len(tp) / len(gt_vulns)
                f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
                t_total = t_scan + (gen_time[(gen, fmt)] if mode != "direto" else 0.0)
                if mode == "direto":
                    base_time = t_scan
                extra = t_total - base_time
                scan_rows.append([sc, scanner, label, len(found), len(tp), len(fp), len(fn),
                                  round(prec, 4), round(rec, 4), round(f1, 4),
                                  round(t_scan, 3), round(t_total, 3), round(extra, 3)])
                for k in sorted(fp):
                    detail_rows.append([sc, f"{scanner}:{label}", "falso_positivo", *k])
                for k in sorted(fn):
                    detail_rows.append([sc, f"{scanner}:{label}", "falso_negativo", *k])
                log(f"{scanner:11s} {label:16s} achados={len(found):2d} VP={len(tp)} FP={len(fp)} FN={len(fn)} "
                    f"tempo={t_scan:.2f}s total={t_total:.2f}s extra={extra:+.2f}s")

    def write(name, header, rows):
        with open(PROC / name, "w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(header)
            w.writerows(rows)

    write("componentes.csv", ["cenario", "gerador", "formato", "componentes_npm", "vp", "ausentes", "extras",
                              "cobertura", "jaccard", "tempo_geracao_s"], comp_rows)
    write("vulnerabilidades.csv", ["cenario", "scanner", "entrada", "achados", "vp", "fp", "fn", "precisao",
                                   "revocacao", "f1", "tempo_varredura_s", "tempo_total_s", "tempo_extra_s"], scan_rows)
    write("tempos_brutos.csv", ["cenario", "etapa", "ferramenta", "entrada", "obs", "repeticao", "segundos"], time_rows)
    write("divergencias.csv", ["cenario", "configuracao", "tipo", "pacote", "versao", "id"], detail_rows)
    log(f"Concluído. Métricas em {PROC}, dados brutos em {RAW}, log em {LOGS / f'run_{stamp}.log'}")
    log("Próximo passo: python scripts/make_figures.py")
    LOG_FH.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
