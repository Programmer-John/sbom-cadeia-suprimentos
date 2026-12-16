# Execução completa com um comando (Windows PowerShell):  .\run.ps1   (ou  .\run.ps1 --reps 1)
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
$py = if (Get-Command py -ErrorAction SilentlyContinue) { "py" } else { "python" }
& $py scripts/setup_tools.py
Push-Location app; npm ci --no-audit --no-fund; Pop-Location
& $py scripts/build_ground_truth.py
& $py poc/run_experiment.py @args
& $py -m pip install -q -r requirements.txt
& $py scripts/make_figures.py
