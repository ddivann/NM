# PowerShell script to create venv, install dependencies, and run lab2
$projectDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Push-Location $projectDir
if (-Not (Test-Path .venv)) {
    python -m venv .venv
}
. .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt
# Pre-compile and check syntax
Write-Host "Checking for Python syntax errors..."
python -m py_compile $(Get-ChildItem -Recurse -Filter *.py | ForEach-Object { $_.FullName })
if ($LASTEXITCODE -ne 0) { Write-Host "Syntax errors detected; aborting."; Exit 1 }
# Run lab02-01
Write-Host "Running lab02_01 (main.py 1):"
python .\main.py 1

# Run lab02_02
Write-Host "Running lab02_02 (main.py 2):"
python .\main.py 2

Pop-Location