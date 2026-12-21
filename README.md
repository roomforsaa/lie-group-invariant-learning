# lie-group-invariant-learning

Repositori riset kecil tentang pembelajaran fungsi yang invarian terhadap aksi grup Lie, ditulis dalam Bahasa Indonesia. Fokusnya adalah derivasi, verifikasi, dan implementasi terkontrol, bukan klaim kebaruan.

> **Status:** Fase 0–6 (sebagian) selesai. Analisis akhir dan audit akhir belum dikerjakan. Lihat [`PROJECT_STATUS.md`](PROJECT_STATUS.md).

## Pertanyaan

Apakah fitur yang invarian secara eksplisit menurunkan galat uji dan galat invariansi dibanding MLP biasa, augmentasi data, dan group averaging, pada target yang memang invarian terhadap SO(2)?

## Hasil utama (bukti numerik)

Target: $f(x)=\|x\|^2+\tfrac12\|x\|^4$ pada $\mathbb{R}^2$, $x\sim N(0,I_2)$, 10 ulangan per ukuran sampel.

| Model | MSE uji median, $n=20$ | $n=1000$ | $E_{\text{inv}}$ median |
|---|---|---|---|
| MLP biasa (65 parameter) | 41.56 | 2.09 | 10.05 (n=20) |
| MLP + augmentasi rotasi | 13.96 | 0.87 | 2.09 (n=20) |
| MLP + group averaging (k=8, aproksimasi) | 36.56 | 1.05 | 1.03 (n=20) |
| Fitur invarian eksplisit (5 parameter) | 8.8e-4 | 4.6e-6 | ~1e-29 |

Angka berasal dari `results/tables/exp_so2_models_summary.csv`. Tidak ada interval kepercayaan, jadi perbedaan kecil antar-model belum diuji signifikan.

## Yang dibuktikan dan yang tidak

- **Dibuktikan** (`docs/mathematical_foundations.md`): rata-rata Reynolds untuk grup berhingga invarian (Lemma 2.1); rata-rata Haar untuk grup kompak invarian (Lemma 2.2); galat invariansi nol ekuivalen dengan invarian (Lemma 2.3); $\|x\|^2$ dan polinomial dalam $\|x\|^2$ adalah invarian SO(2) dan hanya itu (Proposisi 2.4–2.5); rumus rata-rata SO(2) dan permutasi (Proposisi 2.6–2.9).
- **Dikutip, tidak dibuktikan ulang:** keberadaan dan sifat unimodular ukuran Haar (rujukan [2] di `research/literature_review.md`).
- **Tidak diklaim:** bahwa fitur invarian selalu lebih baik. Hasil di atas hanya berlaku untuk target yang memang berada di kelas fungsi fitur tersebut.
- **Aproksimasi, bukan eksak:** group averaging di eksperimen memakai 8 rotasi Monte Carlo, sehingga $E_{\text{inv}}$-nya tidak nol.

## Verifikasi

- `pytest -q`: 19 tes lulus.
- `ruff check src tests scripts`: bersih.
- `python scripts/verify_symbolic.py`: 9/9 cek simbolik (SymPy) lulus; keluaran di `results/experiment_logs/verify_symbolic_output.txt`.
- Perhitungan tangan: `manual_calculations/01_so2_reynolds_x34.md` (x=(3,4), rata-rata $x_1^2 = 12.5$) dan `02_s3_average_x126.md` (x=(1,2,6), rata-rata $x_1^2 = 41/3$).

## Cara menjalankan

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q && ruff check src tests scripts
python scripts/verify_symbolic.py
python scripts/run_so2_experiment.py configs/exp_so2_models.json
python scripts/analyze_so2.py results/tables/exp_so2_models_raw.csv > results/tables/exp_so2_models_summary.csv
```

Seed utama: 20261221. Eksperimen berjalan di CPU, sekitar satu menit.

## Struktur

- `docs/` — fondasi matematika, metodologi, desain eksperimen.
- `research/` — tinjauan literatur terverifikasi (format IEEE), pertanyaan penelitian.
- `manual_calculations/` — perhitungan tangan yang bisa diperiksa langkah demi langkah.
- `src/project_package/` — implementasi: aksi grup, rata-rata Reynolds, fitur invarian, eksperimen.
- `tests/` — tes unit dan tes eksperimen.
- `scripts/` — verifikasi simbolik, eksperimen, dan analisis.
- `results/` — CSV mentah, ringkasan, grafik, dan log versi perangkat lunak.

Arsip hasil versi awal yang memakai distribusi uji berbeda ada di `results/tables/arsip_versi_awal/` dan tidak dipakai untuk kesimpulan.

## Literatur

Daftar lengkap ada di [`research/literature_review.md`](research/literature_review.md). Topik ini sudah mapan. Contoh rujukan utama: Cohen & Welling (arXiv:1602.07576), Elesedy & Zaidi (arXiv:2102.10333), Kondor & Trivedi (arXiv:1802.03690), Yarotsky (doi:10.1007/s00365-021-09546-1).

## Lisensi

MIT, lihat [`LICENSE`](LICENSE).
