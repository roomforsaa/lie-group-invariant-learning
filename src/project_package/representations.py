"""Fitur invarian dan ekuivarian eksplisit untuk SO(2) dan permutasi."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def invariant_so2_features(x: FloatArray) -> FloatArray:
    """Fitur invarian terhadap SO(2) untuk satu vektor 2D: [||x||^2].

    Terbukti (Proposisi 2.5) bahwa polinomial invarian SO(2) pada R^2
    adalah polinomial dalam ||x||^2.
    """
    if x.shape != (2,):
        raise ValueError("x harus berbentuk (2,)")
    return np.array([float(x @ x)], dtype=np.float64)


def symmetric_permutation_features(x: FloatArray) -> FloatArray:
    """Fitur invarian permutasi: jumlah dan jumlah kuadrat (polinomial simetris dasar).

    Ini adalah fungsi simetris; keduanya invarian terhadap S_n.
    """
    if x.ndim != 1:
        raise ValueError("x harus vektor 1D")
    return np.array([float(np.sum(x)), float(np.sum(x * x))], dtype=np.float64)
