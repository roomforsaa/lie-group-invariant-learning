"""Jalankan eksperimen SO(2): python scripts/run_so2_experiment.py configs/exp_so2_models.json"""

from __future__ import annotations

import sys
from pathlib import Path

from project_package.experiments_so2 import SO2Config, run

ROOT = Path(__file__).resolve().parent.parent


def main(argv: list[str]) -> int:
    """Titik masuk CLI."""
    if len(argv) != 2:
        print("Pemakaian: python scripts/run_so2_experiment.py <config.json>", file=sys.stderr)
        return 2
    cfg = SO2Config.from_json(Path(argv[1]))
    rows = run(cfg, ROOT / "results" / "tables")
    print(f"Selesai: {len(rows)} baris untuk {cfg.nama}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
