#!/usr/bin/env bash
# Execução completa com um comando (Linux/macOS/Git Bash): ferramentas -> verdade de referência -> PoC -> figuras
set -euo pipefail
cd "$(dirname "$0")"
PY=${PYTHON:-python3}
$PY scripts/setup_tools.py
(cd app && npm ci --no-audit --no-fund)
$PY scripts/build_ground_truth.py
$PY poc/run_experiment.py "$@"
$PY -m pip install -q -r requirements.txt
$PY scripts/make_figures.py
