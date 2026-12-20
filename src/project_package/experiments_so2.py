"""Eksperimen terkontrol: MLP biasa, augmentasi, fitur invarian, dan group averaging.

Target: f(x) = ||x||^2 + 0.5 ||x||^4 pada R^2 (invarian terhadap SO(2)).
Semua keluaran reproducible (seed tetap). Ini bukti numerik, bukan bukti matematis.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
from numpy.typing import NDArray
from sklearn.neural_network import MLPRegressor

from project_package.mathematics import rotation_matrix_so2

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class SO2Config:
    """Konfigurasi eksperimen SO(2)."""

    nama: str
    seed: int
    sample_sizes: list[int]
    ulangan: int
    n_test: int
    noise_sigma: float
    mlp_hidden: list[int]
    mlp_max_iter: int
    augment_rotations: int
    group_avg_rotations: int

    @staticmethod
    def from_json(path: Path) -> SO2Config:
        """Muat konfigurasi dari JSON dan validasi dasar."""
        raw = json.loads(path.read_text(encoding="utf-8"))
        cfg = SO2Config(
            nama=raw["nama"],
            seed=int(raw["seed"]),
            sample_sizes=[int(v) for v in raw["sample_sizes"]],
            ulangan=int(raw["ulangan"]),
            n_test=int(raw["n_test"]),
            noise_sigma=float(raw["noise_sigma"]),
            mlp_hidden=[int(v) for v in raw["mlp_hidden"]],
            mlp_max_iter=int(raw["mlp_max_iter"]),
            augment_rotations=int(raw["augment_rotations"]),
            group_avg_rotations=int(raw["group_avg_rotations"]),
        )
        if cfg.ulangan < 1 or min(cfg.sample_sizes) < 2:
            raise ValueError("konfigurasi tidak valid")
        return cfg


def target(x: FloatArray) -> FloatArray:
    """Target invarian SO(2): f(x) = ||x||^2 + 0.5 ||x||^4."""
    r2 = np.sum(x * x, axis=1)
    return r2 + 0.5 * r2**2


def rotate(x: FloatArray, theta: float) -> FloatArray:
    """Rotasi seluruh sampel (baris) dengan R_theta."""
    return x @ rotation_matrix_so2(theta).T


def features_invariant(x: FloatArray) -> FloatArray:
    """Fitur invarian eksplisit: [||x||^2, ||x||^4] (dibuktikan invarian SO(2), Proposisi 2.5)."""
    r2 = np.sum(x * x, axis=1, keepdims=True)
    return np.hstack([r2, r2**2])


def augment(
    x: FloatArray, y: FloatArray, k: int, rng: np.random.Generator
) -> tuple[FloatArray, FloatArray]:
    """Augmentasi: untuk setiap sampel, tambahkan k rotasi acak dengan label yang sama."""
    xs, ys = [x], [y]
    for _ in range(k):
        theta = rng.uniform(0, 2 * np.pi, size=x.shape[0])
        rot = np.stack([_rot_vec(x[i], theta[i]) for i in range(x.shape[0])])
        xs.append(rot)
        ys.append(y)
    return np.vstack(xs), np.concatenate(ys)


def _rot_vec(v: FloatArray, theta: float) -> FloatArray:
    """Rotasi satu vektor 2D."""
    return rotation_matrix_so2(theta) @ v


def group_average_predict(
    model: MLPRegressor, x: FloatArray, k: int, rng: np.random.Generator
) -> FloatArray:
    """Group averaging numerik: rata-rata prediksi model pada k rotasi acak (estimasi Haar)."""
    preds = []
    for _ in range(k):
        theta = float(rng.uniform(0, 2 * np.pi))
        preds.append(model.predict(rotate(x, theta)))
    return np.mean(np.stack(preds), axis=0)


def _feature_model_predict(model: MLPRegressor):  # type: ignore[no-untyped-def]
    """Pembungkus prediksi model fitur invarian (tanpa menangkap variabel loop)."""

    def predict(z: FloatArray) -> FloatArray:
        return model.predict(features_invariant(z))

    return predict


def _group_avg_fn(model: MLPRegressor, k: int, rng: np.random.Generator):  # type: ignore[no-untyped-def]
    """Pembungkus group averaging dengan generator acak eksplisit (bukan seed tetap)."""

    def predict(z: FloatArray) -> FloatArray:
        return group_average_predict(model, z, k, rng)

    return predict


def invariance_error(predict, x: FloatArray, rng: np.random.Generator, k: int = 16) -> float:
    """E_inv = rata-rata (f(g.x) - f(x))^2 untuk g acak (Monte Carlo)."""
    base = predict(x)
    errs = []
    for _ in range(k):
        theta = float(rng.uniform(0, 2 * np.pi))
        errs.append(np.mean((predict(rotate(x, theta)) - base) ** 2))
    return float(np.mean(errs))


def run(cfg: SO2Config, out_dir: Path) -> list[dict[str, float | str]]:
    """Jalankan grid model x ukuran sampel x ulangan dan simpan CSV."""
    out_dir.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, float | str]] = []
    master = np.random.default_rng(cfg.seed)
    for n in cfg.sample_sizes:
        for u in range(cfg.ulangan):
            rng = np.random.default_rng(master.integers(0, 2**32 - 1))
            x_tr = rng.normal(size=(n, 2))
            y_tr = target(x_tr) + rng.normal(scale=cfg.noise_sigma, size=n)
            x_te = rng.normal(size=(cfg.n_test, 2))
            y_te = target(x_te)

            for name in ["mlp_biasa", "mlp_augmentasi", "fitur_invarian", "group_avg"]:
                t0 = time.perf_counter()
                if name == "fitur_invarian":
                    ftr = features_invariant(x_tr)
                    fte = features_invariant(x_te)
                    model = MLPRegressor(
                        hidden_layer_sizes=(1,),
                        activation="identity",
                        solver="lbfgs",
                        max_iter=cfg.mlp_max_iter,
                        random_state=int(rng.integers(0, 2**31 - 1)),
                    )
                    model.fit(ftr, y_tr)
                    pred_te = model.predict(fte)
                    inv_err = invariance_error(_feature_model_predict(model), x_te[:200], rng)
                    params = sum(p.size for p in model.coefs_) + sum(
                        b.size for b in model.intercepts_
                    )
                elif name == "mlp_augmentasi":
                    xa, ya = augment(x_tr, y_tr, cfg.augment_rotations, rng)
                    model = MLPRegressor(
                        hidden_layer_sizes=tuple(cfg.mlp_hidden),
                        solver="lbfgs",
                        max_iter=cfg.mlp_max_iter,
                        random_state=int(rng.integers(0, 2**31 - 1)),
                    )
                    model.fit(xa, ya)
                    pred_te = model.predict(x_te)
                    inv_err = invariance_error(model.predict, x_te[:200], rng)
                    params = sum(p.size for p in model.coefs_) + sum(
                        b.size for b in model.intercepts_
                    )
                else:
                    model = MLPRegressor(
                        hidden_layer_sizes=tuple(cfg.mlp_hidden),
                        solver="lbfgs",
                        max_iter=cfg.mlp_max_iter,
                        random_state=int(rng.integers(0, 2**31 - 1)),
                    )
                    model.fit(x_tr, y_tr)
                    if name == "mlp_biasa":
                        pred_te = model.predict(x_te)
                        inv_err = invariance_error(model.predict, x_te[:200], rng)
                    else:
                        pred_te = group_average_predict(model, x_te, cfg.group_avg_rotations, rng)
                        inv_err = invariance_error(
                            _group_avg_fn(model, cfg.group_avg_rotations, rng),
                            x_te[:200],
                            rng,
                        )
                    params = sum(p.size for p in model.coefs_) + sum(
                        b.size for b in model.intercepts_
                    )
                test_mse = float(np.mean((pred_te - y_te) ** 2))
                rows.append(
                    {
                        "model": name,
                        "n": float(n),
                        "ulangan": float(u),
                        "test_mse": test_mse,
                        "inv_error": float(inv_err),
                        "parameter": float(params),
                        "waktu_s": time.perf_counter() - t0,
                    }
                )
    cols = ["model", "n", "ulangan", "test_mse", "inv_error", "parameter", "waktu_s"]
    lines = [",".join(cols)]
    for r in rows:
        lines.append(",".join(str(r[c]) if isinstance(r[c], str) else f"{r[c]:.10g}" for c in cols))
    (out_dir / f"{cfg.nama}_raw.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (out_dir / f"{cfg.nama}_config.json").write_text(
        json.dumps(asdict(cfg), indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return rows
