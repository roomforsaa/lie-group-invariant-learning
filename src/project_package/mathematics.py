"""Operasi matematis dasar: aksi grup, rata-rata Reynolds, dan galat invariansi.

Semua fungsi mengikuti notasi pada ``docs/mathematical_foundations.md``.
"""

from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from itertools import permutations

import numpy as np
from numpy.typing import NDArray

FloatArray = NDArray[np.float64]


def rotation_matrix_so2(theta: float) -> FloatArray:
    """Matriks rotasi R_theta di SO(2).

    Args:
        theta: sudut dalam radian.

    Returns:
        Matriks 2x2 dengan R^T R = I dan det(R) = 1.
    """
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]], dtype=np.float64)


def act_permutation(sigma: Sequence[int], x: FloatArray) -> FloatArray:
    """Aksi permutasi (sigma . x)_i = x_{sigma^{-1}(i)}.

    Args:
        sigma: permutasi indeks 0..n-1 sebagai tuple, dengan sigma[i] = j.
        x: vektor panjang n.

    Returns:
        Vektor hasil permutasi.

    Raises:
        ValueError: jika sigma bukan permutasi dari 0..n-1 atau panjangnya tidak sama dengan x.
    """
    n = len(sigma)
    if sorted(sigma) != list(range(n)):
        raise ValueError("sigma harus permutasi dari 0..n-1")
    if x.shape != (n,):
        raise ValueError("panjang x harus sama dengan panjang sigma")
    inv = np.empty(n, dtype=int)
    for i, j in enumerate(sigma):
        inv[j] = i
    return x[inv]


def reynolds_finite(
    f: Callable[[FloatArray], float],
    group_elements: Iterable[Sequence[int]],
    x: FloatArray,
    act: Callable[[Sequence[int], FloatArray], FloatArray] = act_permutation,
) -> float:
    """Rata-rata Reynolds untuk grup berhingga yang dieksplisitkan elemennya.

    R f(x) = (1/|G|) sum_{g in G} f(g . x).

    Args:
        f: fungsi bernilai real.
        group_elements: enumerasi seluruh elemen grup.
        x: titik masukan.
        act: aksi grup pada vektor.

    Returns:
        Nilai rata-rata.

    Raises:
        ValueError: jika grup kosong.
    """
    elems = list(group_elements)
    if not elems:
        raise ValueError("grup tidak boleh kosong")
    total = 0.0
    for g in elems:
        total += float(f(act(g, x)))
    return total / len(elems)


def all_permutations(n: int) -> list[tuple[int, ...]]:
    """Semua permutasi S_n, sebagai daftar tuple."""
    if n < 1:
        raise ValueError("n harus >= 1")
    return list(permutations(range(n)))


def reynolds_so2_exact_polynomial_mean(x: FloatArray, power: int) -> float:
    """Rata-rata Haar SO(2) untuk x_1^p secara eksak lewat deret Fourier.

    Hanya untuk p = 0, 1, 2 (kasus yang dibuktikan di dokumen Fase 2).
    Untuk p = 2 hasilnya ||x||^2 / 2 (Proposisi 2.8); untuk p = 1 hasilnya 0.

    Args:
        x: vektor 2D.
        power: pangkat, salah satu dari 0, 1, 2.

    Raises:
        ValueError: jika pangkat di luar 0..2.
    """
    if x.shape != (2,):
        raise ValueError("x harus berbentuk (2,)")
    if power == 0:
        return 1.0
    if power == 1:
        return 0.0
    if power == 2:
        return float(x @ x) / 2.0
    raise ValueError("power di luar kasus terbukti (0, 1, 2)")


def invariance_error(
    f: Callable[[FloatArray], float],
    sampler_x: Callable[[], FloatArray],
    sampler_g: Callable[[], Callable[[FloatArray], FloatArray]],
    n_samples: int,
) -> float:
    """Galat invariansi E_inv = rata-rata (f(g.x) - f(x))^2 dengan Monte Carlo.

    Ini estimasi numerik, bukan bukti invariansi eksak.

    Args:
        f: fungsi uji.
        sampler_x: pengambil sampel x.
        sampler_g: menghasilkan fungsi aksi g pada vektor.
        n_samples: jumlah sampel (>= 1).

    Returns:
        Estimasi E_inv.

    Raises:
        ValueError: jika n_samples < 1.
    """
    if n_samples < 1:
        raise ValueError("n_samples harus >= 1")
    acc = 0.0
    for _ in range(n_samples):
        x = sampler_x()
        g_act = sampler_g()
        d = float(f(g_act(x))) - float(f(x))
        acc += d * d
    return acc / n_samples
