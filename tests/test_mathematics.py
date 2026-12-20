"""Uji unit untuk operasi matematis dasar (Fase 3).

Setiap uji mengacu pada hasil di docs/mathematical_foundations.md.
"""

from __future__ import annotations

import numpy as np
import pytest

from project_package.mathematics import (
    act_permutation,
    all_permutations,
    invariance_error,
    reynolds_finite,
    reynolds_so2_exact_polynomial_mean,
    rotation_matrix_so2,
)


def test_rotation_is_orthogonal_with_det_one() -> None:
    """R^T R = I dan det(R) = 1 untuk theta acak."""
    rng = np.random.default_rng(20261221)
    for theta in rng.uniform(-10, 10, size=50):
        r = rotation_matrix_so2(float(theta))
        np.testing.assert_allclose(r.T @ r, np.eye(2), atol=1e-12)
        assert abs(np.linalg.det(r) - 1.0) < 1e-12


def test_norm_squared_is_invariant_under_so2() -> None:
    """Proposisi 2.4: ||R x||^2 = ||x||^2."""
    rng = np.random.default_rng(1)
    for _ in range(100):
        x = rng.normal(size=2)
        theta = rng.uniform(0, 2 * np.pi)
        y = rotation_matrix_so2(theta) @ x
        assert abs(float(y @ y) - float(x @ x)) < 1e-12


def test_reynolds_so2_squared_first_coordinate_manual_case() -> None:
    """Perhitungan tangan 01: x=(3,4) memberi rata-rata x_1^2 = 25/2 = 12.5 (Proposisi 2.8)."""
    x = np.array([3.0, 4.0])
    assert reynolds_so2_exact_polynomial_mean(x, 2) == pytest.approx(12.5, abs=1e-12)
    assert reynolds_so2_exact_polynomial_mean(x, 1) == pytest.approx(0.0, abs=1e-12)


def test_reynolds_so2_matches_numerical_integral_random() -> None:
    """Proposisi 2.8 divalidasi numerik dengan integral trapesium berperiode (bukan bukti)."""
    rng = np.random.default_rng(7)
    theta = np.linspace(0.0, 2 * np.pi, 4001)[:-1]
    for _ in range(20):
        x = rng.normal(size=2)
        y1 = x[0] * np.cos(theta) - x[1] * np.sin(theta)
        numeric = float(np.mean(y1**2))
        assert abs(numeric - reynolds_so2_exact_polynomial_mean(x, 2)) < 1e-10


def test_s3_reynolds_manual_case() -> None:
    """Perhitungan tangan 02: x=(1,2,6) memberi R(x_1)=3 dan R(x_1^2)=41/3."""
    x = np.array([1.0, 2.0, 6.0])
    elems = all_permutations(3)
    assert len(elems) == 6
    r1 = reynolds_finite(lambda v: v[0], elems, x)
    r2 = reynolds_finite(lambda v: v[0] ** 2, elems, x)
    assert r1 == pytest.approx(3.0, abs=1e-12)
    assert r2 == pytest.approx(41.0 / 3.0, abs=1e-12)


def test_reynolds_of_finite_group_is_invariant() -> None:
    """Lemma 2.1: rata-rata grup berhingga invarian terhadap grup itu."""
    rng = np.random.default_rng(3)
    elems = all_permutations(4)
    x = rng.normal(size=4)
    f = lambda v: float(np.sin(v[0]) + v[1] ** 2 * v[2])  # noqa: E731
    base = reynolds_finite(f, elems, x)
    for sigma in elems:
        y = act_permutation(sigma, x)
        assert reynolds_finite(f, elems, y) == pytest.approx(base, abs=1e-10)


def test_act_permutation_rejects_invalid_input() -> None:
    """Input tidak valid harus ditolak."""
    with pytest.raises(ValueError):
        act_permutation((0, 0, 1), np.zeros(3))
    with pytest.raises(ValueError):
        act_permutation((0, 1), np.zeros(3))


def test_reynolds_finite_rejects_empty_group() -> None:
    """Grup kosong tidak terdefinisi."""
    with pytest.raises(ValueError):
        reynolds_finite(lambda v: 0.0, [], np.zeros(2))


def test_invariance_error_zero_for_invariant_function() -> None:
    """E_inv = 0 untuk fungsi invarian (||x||^2 di bawah rotasi)."""
    rng = np.random.default_rng(11)

    def sampler_x() -> np.ndarray:
        return rng.normal(size=2)

    def sampler_g():  # type: ignore[no-untyped-def]
        theta = float(rng.uniform(0, 2 * np.pi))
        r = rotation_matrix_so2(theta)
        return lambda v: r @ v

    err = invariance_error(lambda v: float(v @ v), sampler_x, sampler_g, n_samples=200)
    assert err < 1e-20


def test_invariance_error_positive_for_noninvariant_function() -> None:
    """E_inv > 0 untuk x_1 (tidak invarian)."""
    rng = np.random.default_rng(12)

    def sampler_x() -> np.ndarray:
        return rng.normal(size=2)

    def sampler_g():  # type: ignore[no-untyped-def]
        theta = float(rng.uniform(0, 2 * np.pi))
        r = rotation_matrix_so2(theta)
        return lambda v: r @ v

    err = invariance_error(lambda v: float(v[0]), sampler_x, sampler_g, n_samples=200)
    assert err > 0.1


def test_invariance_error_rejects_nonpositive_samples() -> None:
    """n_samples harus positif."""
    with pytest.raises(ValueError):
        invariance_error(lambda v: 0.0, lambda: np.zeros(2), lambda: lambda v: v, 0)
