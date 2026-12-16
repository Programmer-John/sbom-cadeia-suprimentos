"""
setup_tools.py - Baixa as versões FIXADAS (pinned) das ferramentas usadas no experimento.

Ferramentas:
  - Syft        (gerador de SBOM)
  - Grype       (scanner de vulnerabilidades da Anchore)
  - Trivy       (gerador de SBOM + scanner da Aqua Security)
  - OSV-Scanner (scanner do Google baseado no banco OSV.dev)

Os binários são baixados para ./tools/<so>/ e NÃO são versionados no Git.
Uso:  python scripts/setup_tools.py
"""
import io
import platform
import stat
import sys
import tarfile
import urllib.request
import zipfile
from pathlib import Path

# Versões fixadas para garantir reprodutibilidade (registradas também em docs/ambiente.md)
VERSIONS = {
    "syft": "1.57.2",
    "grype": "0.122.1",
    "trivy": "0.77.0",
    "osv-scanner": "2.7.1",
}

ROOT = Path(__file__).resolve().parent.parent
SYSTEM = platform.system().lower()          # windows | linux | darwin
ARCH = "arm64" if platform.machine().lower() in ("arm64", "aarch64") else "amd64"
EXE = ".exe" if SYSTEM == "windows" else ""
DEST = ROOT / "tools" / SYSTEM


def urls():
    """Monta as URLs oficiais de release (GitHub) para o SO/arquitetura atual."""
    v = VERSIONS
    ext = "zip" if SYSTEM == "windows" else "tar.gz"
    trivy_os = {"windows": "windows", "linux": "Linux", "darwin": "macOS"}[SYSTEM]
    trivy_arch = {"amd64": "64bit", "arm64": "ARM64"}[ARCH]
    trivy_ext = "zip" if SYSTEM == "windows" else "tar.gz"
    return {
        "syft": f"https://github.com/anchore/syft/releases/download/v{v['syft']}/syft_{v['syft']}_{SYSTEM}_{ARCH}.{ext}",
        "grype": f"https://github.com/anchore/grype/releases/download/v{v['grype']}/grype_{v['grype']}_{SYSTEM}_{ARCH}.{ext}",
        "trivy": f"https://github.com/aquasecurity/trivy/releases/download/v{v['trivy']}/trivy_{v['trivy']}_{trivy_os}-{trivy_arch}.{trivy_ext}",
        "osv-scanner": f"https://github.com/google/osv-scanner/releases/download/v{v['osv-scanner']}/osv-scanner_{SYSTEM}_{ARCH}{EXE}",
    }


def extract(name: str, data: bytes, url: str) -> None:
    """Extrai apenas o executável da ferramenta a partir do arquivo baixado."""
    target = DEST / f"{name}{EXE}"
    if url.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            member = next(m for m in z.namelist() if Path(m).name == f"{name}{EXE}")
            target.write_bytes(z.read(member))
    elif url.endswith(".tar.gz"):
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as t:
            member = next(m for m in t.getmembers() if Path(m.name).name == name)
            target.write_bytes(t.extractfile(member).read())
    else:  # binário direto (osv-scanner)
        target.write_bytes(data)
    target.chmod(target.stat().st_mode | stat.S_IEXEC)


def main() -> int:
    DEST.mkdir(parents=True, exist_ok=True)
    for name, url in urls().items():
        target = DEST / f"{name}{EXE}"
        if target.exists():
            print(f"[ok] {name} já existe em {target}")
            continue
        print(f"[..] baixando {name} {VERSIONS[name]} -> {url}")
        with urllib.request.urlopen(url) as r:
            extract(name, r.read(), url)
        print(f"[ok] {name} instalado em {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
