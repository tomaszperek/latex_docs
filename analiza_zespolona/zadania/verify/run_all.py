#!/usr/bin/env python3
"""
Uruchamia wszystkie 3 skrypty weryfikacyjne (SymPy + mpmath) dla 76 zadań
z analizy zespolonej:
  - verify_prop.py      (propI+II-rozwiazania.tex: 9 zadań)
  - verify_zadania.py   (zadania.tex + zdania_rozw.tex: 40 zadań)
  - verify_dodatkowe.py (zadania_dodatkowe.tex + zadania_dodatkowe_rozw.tex: 27 zadań)
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = [
    ("propI+II-rozwiazania.tex (9 zadań)", HERE / "verify_prop.py"),
    ("zadania.tex + zdania_rozw.tex (40 zadań)", HERE / "verify_zadania.py"),
    ("zadania_dodatkowe.tex + zadania_dodatkowe_rozw.tex (27 zadań)", HERE / "verify_dodatkowe.py"),
]


def main() -> int:
    failed = []
    for label, script in SCRIPTS:
        print(f"\n{'=' * 72}\n>>> {label}: {script.name}\n{'=' * 72}")
        res = subprocess.run([sys.executable, str(script)], check=False)
        if res.returncode != 0:
            failed.append(script.name)

    print(f"\n{'=' * 72}")
    if failed:
        print(f"BŁĄD: Nie powiodły się skrypty: {', '.join(failed)}")
        return 1
    print("WSZYSTKIE 76 ZADAŃ ZWERYFIKOWANE POMYŚLNIE (0 błędów)!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
