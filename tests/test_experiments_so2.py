"""Uji modul eksperimen SO(2): invariansi target dan fitur, konfigurasi, dan reproducibility."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pytest

from project_package.experiments_so2 import (
    SO2Config,
    features_invariant,
    rotate,
    target,
)


def test_target_is_so2_invariant() -> None:
    """f(Rx) = f(x) untuk target SO(2) (sesuai Proposisi 2.4 dan 2.5)."""
    rng = np.random.default_rng(0)
    x = rng.normal(size=(100, 2))
    for theta in [0.3, 1.7, 4.0]:
        np.testing.assert_allclose(target(rotate(x, theta)), target(x), atol=1e-12)


def test_features_invariant_explicit() -> None:
    """Fitur eksplisit [||x||^2, ||x||^4] invarian terhadap rotasi."""
    rng = np.random.default_rng(1)
    x = rng.normal(size=(50, 2))
    for theta in [0.5, 2.2]:
        np.testing.assert_allclose(
            features_invariant(rotate(x, theta)), features_invariant(x), atol=1e-12
        )


def test_target_matches_manual_value() -> None:
    """Nilai tangan: x=(3,4): ||x||^2=25, f = 25 + 0.5*625 = 337.5."""
    x = np.array([[3.0, 4.0]])
    assert float(target(x)[0]) == pytest.approx(337.5, abs=1e-12)


def test_config_loads_project_json() -> None:
    """Konfigurasi proyek dapat dimuat."""
    p = Path(__file__).resolve().parent.parent / "configs" / "exp_so2_models.json"
    cfg = SO2Config.from_json(p)
    assert cfg.seed == 20261221
    assert cfg.sample_sizes == [20, 50, 200, 1000]


def test_config_rejects_invalid(tmp_path: Path) -> None:
    """ulangan < 1 ditolak."""
    bad = {
        "nama": "x",
        "seed": 1,
        "sample_sizes": [10],
        "ulangan": 0,
        "n_test": 5,
        "noise_sigma": 0.1,
        "mlp_hidden": [4],
        "mlp_max_iter": 10,
        "augment_rotations": 1,
        "group_avg_rotations": 1,
    }
    p = tmp_path / "bad.json"
    p.write_text(json.dumps(bad), encoding="utf-8")
    with pytest.raises(ValueError):
        SO2Config.from_json(p)
