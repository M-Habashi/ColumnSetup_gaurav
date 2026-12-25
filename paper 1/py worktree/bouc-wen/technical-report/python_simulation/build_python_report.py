"""Rebuild every Article 2 simulation plot without launching Simulink."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


HERE = Path(__file__).resolve().parent
REPORT = HERE.parent


def run(script: Path) -> None:
    subprocess.run([sys.executable, str(script)], cwd=REPORT, check=True)


def main() -> None:
    run(HERE / "simulate_hybrid_report.py")
    run(REPORT / "build_cyclic_protocol.py")
    run(HERE / "validate_python_replication.py")
    print("Article 2 Python plot data rebuilt; all frozen-reference gates pass at 5%.")


if __name__ == "__main__":
    main()
