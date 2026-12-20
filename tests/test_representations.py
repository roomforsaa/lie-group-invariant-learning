"""Uji untuk fitur invarian eksplisit."""

from __future__ import annotations

import numpy as np
import pytest

from project_package.mathematics import rotation_matrix_so2
from project_package.representations import (
    invariant_so2_features,
    symmetric_permutation_features,
)


def test_so2_feature_invariant() -> None:
    """Fitur ||x||^2 tetap sama di bawah rotasi."""
    x = np.array([3.0, 4.0])
    f0 = invariant_so2_features(x)
    f1 = invariant_so2_features(rotation_matrix_so2(0.7) @ x)
    np.testing.assert_allclose(f0, f1, atol=1e-12)
    assert f0[0] == pytest.approx(25.0)


def test_permutation_features_invariant() -> None:
    """Jumlah dan jumlah kuadrat invarian permutasi."""
    x = np.array([1.0, 2.0, 6.0])
    base = symmetric_permutation_features(x)
    for y in [x[[1, 0, 2]], x[[2, 1, 0]], x[[0, 2, 1]]]:
        np.testing.assert_allclose(symmetric_permutation_features(y), base)


def test_feature_input_validation() -> None:
    """Input salah bentuk harus ditolak."""
    with pytest.raises(ValueError):
        invariant_so2_features(np.zeros(3))
    with pytest.raises(ValueError):
        symmetric_permutation_features(np.zeros((2, 2)))
