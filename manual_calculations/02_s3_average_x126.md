# Perhitungan tangan 02 — Rata-rata S₃ pada x = (1, 2, 6)

Tanggal: 21 Desember 2026. Zona waktu: WIB.

## Asumsi
- $S_3$ bekerja dengan $(\sigma\cdot x)_i=x_{\sigma^{-1}(i)}$.
- Rata-rata Reynolds $\mathcal{R}f(x)=\frac{1}{|S_3|}\sum_{\sigma\in S_3}f(\sigma\cdot x)$, $|S_3|=6$.

## Langkah 1: Daftar 6 permutasi dan hasil $\sigma\cdot x$
Tuliskan vektor $\sigma\cdot x$ untuk setiap $\sigma$ (permutasi entri):

| No | $\sigma\cdot x$ | $(\sigma\cdot x)_1$ | $(\sigma\cdot x)_1^2$ |
|---|---|---|---|
| 1 | (1, 2, 6) | 1 | 1 |
| 2 | (1, 6, 2) | 1 | 1 |
| 3 | (2, 1, 6) | 2 | 4 |
| 4 | (2, 6, 1) | 2 | 4 |
| 5 | (6, 1, 2) | 6 | 36 |
| 6 | (6, 2, 1) | 6 | 36 |

## Langkah 2: Rata-rata $f(x)=x_1$
$$\mathcal{R}f(x)=\frac{1}{6}(1+1+2+2+6+6)=\frac{18}{6}=3.$$
Cek dengan Proposisi 2.9: $\frac13(1+2+6)=\frac{9}{3}=3$. ✓

## Langkah 3: Rata-rata $f(x)=x_1^2$
$$\mathcal{R}f(x)=\frac{1}{6}(1+1+4+4+36+36)=\frac{82}{6}=\frac{41}{3}\approx13.667.$$
Cek dengan Proposisi 2.9: $\frac13(1+4+36)=\frac{41}{3}$. ✓

## Langkah 4: Verifikasi invariansi $\mathcal{R}f$
Ambil $\tau=(12)$ (tukar entri 1 dan 2). Maka $\tau\cdot x=(2,1,6)$, dan $\mathcal{R}f(\tau\cdot x)=\frac{1}{6}\sum_\sigma f(\sigma\tau\cdot x)$. Karena $\sigma\mapsto\sigma\tau$ bijeksi (Lemma 2.1), hasilnya sama dengan $\mathcal{R}f(x)=41/3$. Dalam angka: rata-rata untuk $\tau\cdot x=(2,1,6)$ adalah $\frac{1}{6}(4+4+1+1+36+36)=\frac{82}{6}=\frac{41}{3}$. ✓

## Hasil
- $\mathcal{R}(x_1)=3$ dan $\mathcal{R}(x_1^2)=41/3$.
- $\mathcal{R}(x_1^2)$ invarian; $x_1^2$ tidak invarian (nilai berbeda untuk $\sigma\cdot x$).

## Validasi independen
Rumus Proposisi 2.9 menghasilkan $3$ dan $41/3$, sama dengan tabel enam permutasi.
