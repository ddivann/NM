# Lab 2

This folder contains lab 2 scripts. To run the scripts you can create a Python virtual environment and run `main.py` with arguments `1` (lab02_01) or `2` (lab02_02).

Windows (PowerShell):
```
cd lab2
python -m venv .venv
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python main.py 1
python main.py 2
```

Linux/macOS (bash):
```
cd lab2
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py 1
python main.py 2
```

Notes:
- The project requires `numpy`.
- I fixed issues in `main.py` and `app/equation.py` to avoid import and return value mismatches.
