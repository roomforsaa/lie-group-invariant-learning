"""Verifikasi simbolik (SymPy) untuk hasil Fase 2 dan perhitungan tangan Proyek A.

Jalankan: python scripts/verify_symbolic.py
Keluaran berupa PASS/FAIL per klaim. Verifikasi simbolik ini independen dari NumPy.
"""

from __future__ import annotations

import itertools
import sys

import sympy as sp

theta, x1, x2, r, phi = sp.symbols("theta x1 x2 r phi", real=True)


def check(name: str, ok: bool, detail: str) -> bool:
    """Cetak satu baris hasil verifikasi."""
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: {detail}")
    return ok


def so2_mean(expr: sp.Expr) -> sp.Expr:
    """Rata-rata Haar SO(2): (1/2pi) integral_0^{2pi} expr d theta."""
    return sp.simplify(sp.integrate(expr, (theta, 0, 2 * sp.pi)) / (2 * sp.pi))


def main() -> int:
    results: list[bool] = []

    # Perhitungan tangan 01: x=(3,4)
    y1 = 3 * sp.cos(theta) - 4 * sp.sin(theta)
    m1 = so2_mean(y1)
    m2 = so2_mean(y1**2)
    results.append(check("01 rata-rata x1 pada (3,4)", sp.simplify(m1) == 0, f"= {m1}"))
    results.append(
        check("01 rata-rata x1^2 pada (3,4)", sp.simplify(m2 - sp.Rational(25, 2)) == 0, f"= {m2}")
    )

    # Proposisi 2.8 generik: rata-rata (R_theta x)_1^2 = ||x||^2 / 2
    g = (x1 * sp.cos(theta) - x2 * sp.sin(theta)) ** 2
    gen = so2_mean(sp.expand(g))
    results.append(
        check(
            "Proposisi 2.8 umum",
            sp.simplify(gen - (x1**2 + x2**2) / 2) == 0,
            f"= {sp.simplify(gen)}",
        )
    )

    # Invariansi ||R_theta x||^2 = ||x||^2 secara simbolik
    rot = sp.Matrix([[sp.cos(theta), -sp.sin(theta)], [sp.sin(theta), sp.cos(theta)]])
    xv = sp.Matrix([x1, x2])
    nrm = sp.simplify((rot * xv).dot(rot * xv) - xv.dot(xv))
    results.append(check("Proposisi 2.4 (norma invarian)", nrm == 0, f"selisih = {nrm}"))

    # Perhitungan tangan 02: S_3 pada (1,2,6)
    xs = (1, 2, 6)
    perms = list(itertools.permutations(range(3)))
    vecs = [tuple(xs[p[i]] for i in range(3)) for p in perms]
    avg1 = sp.Rational(sum(v[0] for v in vecs), len(vecs))
    avg2 = sp.Rational(sum(v[0] ** 2 for v in vecs), len(vecs))
    results.append(check("02 rata-rata x1 S3", avg1 == 3, f"= {avg1}"))
    results.append(check("02 rata-rata x1^2 S3", avg2 == sp.Rational(41, 3), f"= {avg2}"))

    # Lemma 2.1 (S3, f=x1^2): rata-rata Reynolds di titik sigma.x harus sama dengan di titik x.
    base_pt = (1, 2, 6)

    def reynolds_sq_at(point: tuple[int, int, int]) -> sp.Rational:
        """Rata-rata Reynolds f=x1^2 di titik point (enumerasi S3)."""
        pts = [tuple(point[p[i]] for i in range(3)) for p in perms]
        return sp.Rational(sum(q[0] ** 2 for q in pts), len(pts))

    ok_inv = all(reynolds_sq_at(tuple(base_pt[s[i]] for i in range(3))) == avg2 for s in perms)
    results.append(
        check("Lemma 2.1 (S3, f=x1^2)", ok_inv, "R f(sigma.x) = R f(x) untuk setiap sigma")
    )

    # Proposisi 2.5 (contoh): z^2 * zbar = r^3 e^{i phi} bukan invarian terhadap fase.
    # Uji: rata-rata fase (1/2pi) integral f d phi harus 0, sedangkan f(r e^{i phi}) tidak konstan.
    z = r * sp.exp(sp.I * phi)
    poly = sp.expand(z**2 * sp.conjugate(z))
    mean_phase = sp.simplify(sp.integrate(poly, (phi, 0, 2 * sp.pi)) / (2 * sp.pi))
    nonconst = sp.simplify(sp.diff(poly, phi)) != 0
    results.append(
        check(
            "Proposisi 2.5 (z^2 zbar bukan invarian)",
            mean_phase == 0 and nonconst,
            f"rata-rata fase = {mean_phase}, turunan terhadap phi tidak nol: {nonconst}",
        )
    )
    # Kontras: |z|^2 = r^2 invarian (turunan terhadap phi nol)
    inv_ok = sp.simplify(sp.diff(sp.expand(z * sp.conjugate(z)), phi)) == 0
    results.append(
        check("Proposisi 2.5 kontras (|z|^2 invarian)", inv_ok, "turunan terhadap phi = 0")
    )

    passed = sum(results)
    print(f"\nRingkasan: {passed}/{len(results)} PASS")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
