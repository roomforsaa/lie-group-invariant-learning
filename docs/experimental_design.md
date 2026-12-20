# Desain dan hasil eksperimen — Proyek A (SO(2), target invarian)

Status: **eksperimen pertama selesai** (bukti numerik, bukan bukti matematis).

## Pertanyaan
Pada target yang dijamin invarian SO(2), bagaimana galat uji dan galat invariansi $E_{\text{inv}}$ dari empat model berubah terhadap ukuran sampel latih $n$?

## Konfigurasi (`configs/exp_so2_models.json`)
- Target: $f(x)=\|x\|^2+\tfrac12\|x\|^4$ pada $\mathbb{R}^2$ (invarian SO(2), dibenarkan oleh Proposisi 2.4–2.5).
- Distribusi $x\sim N(0,I_2)$ untuk **latih dan uji**. Noise latih $\sigma=0.05$.
- $n\in\{20,50,200,1000\}$, 10 ulangan per $n$, seed utama 20261221.
- Empat model, kapasitas sebanding (~65 parameter untuk MLP; 5 untuk fitur invarian):
  1. `mlp_biasa`: MLP satu lapis tersembunyi 16 unit, `lbfgs`.
  2. `mlp_augmentasi`: sama, dengan 8 rotasi acak per sampel latih (label sama).
  3. `group_avg`: MLP sama, prediksi uji = rata-rata 8 rotasi acak (estimasi Haar, **aproksimasi**).
  4. `fitur_invarian`: fitur eksplisit $[\|x\|^2,\|x\|^4]$, regresi linear (`identity`, 1 unit).
- $E_{\text{inv}}$ dihitung Monte Carlo dengan 16 rotasi pada 200 titik uji.

## Catatan versi (penting untuk kejujuran)
- Versi pertama memakai distribusi uji $N(0,1.5^2)$ sedangkan latih $N(0,I)$. Ini menghasilkan ketidakcocokan distribusi (MSE MLP ratusan). Keluaran itu **diarsipkan**, bukan dihapus, di `results/tables/arsip_versi_awal/`. Hasil versi awal **tidak dipakai** untuk kesimpulan.
- Versi kedua (hasil di bawah) memakai distribusi yang sama. Perbaikan ini dilakukan sebelum melihat hasil versi kedua.

## Hasil (median, dari `results/tables/exp_so2_models_summary.csv`)

| model | n=20 | n=50 | n=200 | n=1000 | $E_{\text{inv}}$ median (semua n) |
|---|---|---|---|---|---|
| mlp_biasa | 41.56 | 26.77 | 7.81 | 2.09 | 6.53 |
| mlp_augmentasi | 13.96 | 6.47 | 2.44 | 0.87 | 1.59 |
| group_avg | 36.56 | 19.17 | 5.58 | 1.05 | 0.66 |
| fitur_invarian | 8.8e-4 | 1.6e-4 | 4.8e-5 | 4.6e-6 | ~1e-29 |

## Interpretasi (dipisah dari fakta)
- **Fakta numerik:** fitur invarian memiliki $E_{\text{inv}}\approx10^{-29}$ (batas presisi mesin), sesuai invariansi eksak secara analitik.
- **Fakta numerik:** group averaging menurunkan $E_{\text{inv}}$ dibanding MLP biasa, tetapi tidak nol. Ini wajar karena hanya 8 rotasi Monte Carlo, sehingga invariansi hanya **aproksimasi**.
- **Fakta numerik:** pada target ini, galat uji fitur invarian turun lebih cepat dan jauh lebih kecil daripada model lain.
- **Interpretasi:** keunggulan fitur invarian terutama karena target berada tepat di kelas fungsi yang dimilikinya. Ini tidak membuktikan keunggulan umum.
- **Hipotesis H2 (sample efficiency):** didukung pada target ini, tetapi karena target dipilih sebagai fungsi invarian yang sederhana, hasil ini tidak dapat digeneralisasi.

## Keterbatasan
1. Satu target sintetis dan satu grup (SO(2)). Tidak ada SO(3) atau permutasi pada tahap ini.
2. Kapasitas MLP kecil (16 unit); hasil bisa berbeda untuk model yang lebih besar.
3. Tidak ada grafik sensitivitas terhadap noise atau jumlah rotasi augmentasi/group averaging (dijadwalkan di Fase 6).
4. Pelatihan `lbfgs` dengan `max_iter=2000`; beberapa run mungkin tidak konvergen penuh. Kekonvergenan tidak diperiksa per-run.
5. Group averaging memakai $k=8$ rotasi; invariansi eksak memerlukan integrasi Haar yang tepat, yang tidak dilakukan di sini.

## Reproduksi
```
python scripts/run_so2_experiment.py configs/exp_so2_models.json
python scripts/analyze_so2.py results/tables/exp_so2_models_raw.csv > results/tables/exp_so2_models_summary.csv
```
