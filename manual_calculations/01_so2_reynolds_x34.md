# Perhitungan tangan 01 — Rata-rata SO(2) pada x = (3, 4)

Tanggal: 21 Desember 2026. Zona waktu: WIB. Entri bukti: lihat `proofs/` (dicatat terpisah di workspace skripsi).

## Asumsi
- Aksi $R_\theta x$ dengan $R_\theta=\begin{pmatrix}\cos\theta & -\sin\theta\\ \sin\theta & \cos\theta\end{pmatrix}$.
- Rata-rata Haar ternormalisasi pada SO(2) sama dengan $\frac{1}{2\pi}\int_0^{2\pi}\cdot\,d\theta$.
- $x=(3,4)^\top$, sehingga $\|x\|=5$.

## Langkah 1: Nilai $\|x\|^2$
$$\|x\|^2=3^2+4^2=9+16=25.$$

## Langkah 2: Entri pertama $(R_\theta x)_1$
$$(R_\theta x)_1=3\cos\theta-4\sin\theta.$$
Dengan $r=5$ dan $\cos\varphi=3/5$, $\sin\varphi=4/5$ (sehingga $\varphi=\arctan(4/3)$):
$$3\cos\theta-4\sin\theta=5\cos(\theta+\varphi).$$
Verifikasi: $5(\cos\theta\cos\varphi-\sin\theta\sin\varphi)=5(\tfrac35\cos\theta-\tfrac45\sin\theta)=3\cos\theta-4\sin\theta$. ✓

## Langkah 3: Rata-rata $x_1$ (fungsi tidak invarian)
$$\frac{1}{2\pi}\int_0^{2\pi}5\cos(\theta+\varphi)\,d\theta=\frac{5}{2\pi}\big[\sin(\theta+\varphi)\big]_0^{2\pi}=0.$$

## Langkah 4: Rata-rata $(R_\theta x)_1^2$
$$(R_\theta x)_1^2=25\cos^2(\theta+\varphi)=\frac{25}{2}\big(1+\cos(2\theta+2\varphi)\big).$$
$$\frac{1}{2\pi}\int_0^{2\pi}\frac{25}{2}\big(1+\cos(2\theta+2\varphi)\big)d\theta=\frac{25}{2}\Big(1+\frac{1}{2\pi}\big[\tfrac{\sin(2\theta+2\varphi)}{2}\big]_0^{2\pi}\Big)=\frac{25}{2}=12.5.$$

## Langkah 5: Cek Proposisi 2.8
$\frac12\|x\|^2=\frac12\cdot25=12.5$. Cocok dengan Langkah 4. ✓

## Langkah 6: Cek numerik sebagai pembanding (bukan bukti)
Trapesium periodik dengan $N=8$ titik (Proposisi 2.6, $N>d=2$) harus memberi hasil eksak. Hasil kode diletakkan di `tests/test_invariants.py` dan dicatat di bagian "Perbandingan kode" pada entri bukti.

## Hasil
- Rata-rata $x_1$: $0$ (tidak invarian, nilai awal $3$).
- Rata-rata $x_1^2$: $12.5$ (sama dengan $\|x\|^2/2$).

## Validasi independen
Dua jalur menghasilkan $12.5$: integral analitik (Langkah 4) dan Proposisi 2.8. Keduanya dihitung terpisah.
