"""Analisis hasil eksperimen SO(2): tabel ringkas (median dan kuartil) dan grafik log-log.

Jalankan: python scripts/analyze_so2.py results/tables/exp_so2_models_raw.csv
"""

from __future__ import annotations

import csv
import statistics as st
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODELS = ["mlp_biasa", "mlp_augmentasi", "group_avg", "fitur_invarian"]


def quartiles(xs: list[float]) -> tuple[float, float, float]:
    """Q1, median, Q3 (metode inklusif)."""
    q = st.quantiles(xs, n=4, method="inclusive")
    return q[0], q[1], q[2]


def load(path: Path) -> dict[tuple[str, int], list[dict[str, float]]]:
    """Kelompokkan baris CSV per (model, n)."""
    by: dict[tuple[str, int], list[dict[str, float]]] = defaultdict(list)
    with path.open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            by[(row["model"], int(float(row["n"])))].append(
                {
                    "test_mse": float(row["test_mse"]),
                    "inv_error": float(row["inv_error"]),
                    "parameter": float(row["parameter"]),
                }
            )
    return by


def main(argv: list[str]) -> int:
    """Titik masuk CLI."""
    path = Path(argv[1]) if len(argv) > 1 else ROOT / "results/tables/exp_so2_models_raw.csv"
    by = load(path)
    ns = sorted({n for _, n in by})
    print("model,n,ulangan,mse_Q1,mse_median,mse_Q3,inv_median,parameter")
    summary = []
    for m in MODELS:
        for n in ns:
            rs = by[(m, n)]
            mse = [r["test_mse"] for r in rs]
            inv = [r["inv_error"] for r in rs]
            q1, med, q3 = quartiles(mse)
            summary.append((m, n, q1, med, q3, st.median(inv), rs[0]["parameter"]))
            print(
                f"{m},{n},{len(rs)},{q1:.6g},{med:.6g},{q3:.6g},{st.median(inv):.6g},{int(rs[0]['parameter'])}"
            )
    try:
        import matplotlib

        matplotlib.use("Agg")
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(6.4, 4.2))
        for m in MODELS:
            rows = [s for s in summary if s[0] == m]
            xs = [s[1] for s in rows]
            ys = [max(s[3], 1e-30) for s in rows]
            ax.loglog(xs, ys, "o-", label=m)
        ax.set_xlabel("ukuran sampel latih n")
        ax.set_ylabel("MSE uji (median)")
        ax.set_title("Galat uji vs n (SO(2), target invarian)", fontsize=10)
        ax.legend(fontsize=8)
        ax.grid(True, which="both", alpha=0.3)
        out = ROOT / "results/figures/so2_mse_vs_n.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        fig.tight_layout()
        fig.savefig(out, dpi=120)
        print(f"Grafik disimpan: {out.relative_to(ROOT)}")
    except ImportError:
        print("matplotlib tidak tersedia; grafik dilewati")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
