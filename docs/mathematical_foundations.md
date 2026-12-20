# Fondasi Matematika — Proyek A: Invariansi terhadap Aksi Grup

Status: **Fase 2, draf dengan pembuktian**. Setiap hasil di bawah diberi label:
- **[K]** = hasil klasik, dikutip dengan referensi.
- **[T]** = hasil yang dibuktikan di dokumen ini dari definisi.
- **[H]** = hipotesis atau dugaan; belum dibuktikan.

Rujukan memakai nomor pada `research/literature_review.md`.

## 1. Definisi

**Definisi 1.1 (Aksi grup).** Misalkan $G$ grup dan $X$ himpunan. Aksi kiri $G$ pada $X$ adalah pemetaan $G\times X\to X$, $(g,x)\mapsto g\cdot x$, dengan $e\cdot x = x$ dan $g\cdot(h\cdot x)=(gh)\cdot x$.

**Definisi 1.2 (Orbit dan stabilizer).** $G\cdot x=\{g\cdot x: g\in G\}$ dan $G_x=\{g\in G: g\cdot x=x\}$.

**Definisi 1.3 (Fungsi invarian).** $f:X\to\mathbb{R}$ invarian terhadap $G$ jika $f(g\cdot x)=f(x)$ untuk semua $g\in G$, $x\in X$.

**Definisi 1.4 (Fungsi ekuivarian).** $F:X\to Y$ ekuivarian jika $F(g\cdot x)=g\cdot F(x)$ untuk aksi $g\cdot$ pada $Y$.

**Definisi 1.5 (Galat invariansi).** Untuk distribusi $\nu$ atas $G$ dan sampel $x$,
$$E_{\text{inv}}(f)=\mathbb{E}_{g\sim\nu,\,x\sim\mu}\big[(f(g\cdot x)-f(x))^2\big].$$
Ini sama dengan nol jika dan hanya jika $f(g\cdot x)=f(x)$ hampir pasti (lihat Lemma 2.3).

**Definisi 1.6 (Operator rata-rata / Reynolds).** Untuk grup berhingga $G$,
$$\mathcal{R}f(x)=\frac{1}{|G|}\sum_{g\in G} f(g\cdot x).$$

## 2. Lemma dan proposisi (dengan pembuktian)

**Lemma 2.1 [T] (rata-rata grup berhingga bersifat invarian).** Untuk $G$ berhingga dan $f:X\to\mathbb{R}$ sembarang, $\mathcal{R}f$ invarian terhadap $G$.

*Bukti.* Ambil $h\in G$. Dari aksi grup,
$$\mathcal{R}f(h\cdot x)=\frac{1}{|G|}\sum_{g\in G} f(g\cdot(h\cdot x))=\frac{1}{|G|}\sum_{g\in G} f((gh)\cdot x).$$
Pemetaan $g\mapsto gh$ adalah bijeksi $G\to G$ (invers $g\mapsto gh^{-1}$). Maka substitusi $k=gh$ memberi $\sum_{g} f((gh)\cdot x)=\sum_{k} f(k\cdot x)$, sehingga $\mathcal{R}f(h\cdot x)=\mathcal{R}f(x)$. $\blacksquare$

**Lemma 2.2 [T] (rata-rata Haar untuk grup kompak).** Misalkan $G$ grup kompak dengan ukuran Haar ternormalisasi $\mu_G$ ($\mu_G(G)=1$), dan $f:X\to\mathbb{R}$ sehingga $g\mapsto f(g\cdot x)$ kontinu untuk setiap $x$. Maka $\mathcal{R}_Gf(x)=\int_G f(g\cdot x)\,d\mu_G(g)$ invarian terhadap $G$.

*Bukti.* Ambil $h\in G$. Ukuran Haar kiri invarian: $\int_G \phi(hg)\,d\mu_G(g)=\int_G\phi(g)\,d\mu_G(g)$ untuk $\phi$ kontinu (definisi invarian kiri, lalu $\phi(g)=f(g\cdot x)$). Dengan $\phi(g)=f(g\cdot x)$,
$$\mathcal{R}_Gf(h\cdot x)=\int_G f(g\cdot(h\cdot x))\,d\mu_G(g)=\int_G f((gh)\cdot x)\,d\mu_G(g).$$
Ganti $\phi(k)=f(k\cdot x)$: integral di atas adalah $\int_G\phi(gh)\,d\mu_G(g)$. Gunakan invariansi *kanan* ukuran Haar, yang hanya berlaku untuk grup unimodular. Grup kompak selalu unimodular, sehingga invariansi kanan berlaku, dan $\int_G\phi(gh)\,d\mu_G(g)=\int_G\phi(g)\,d\mu_G(g)$. Hasilnya $\mathcal{R}_Gf(h\cdot x)=\mathcal{R}_Gf(x)$. $\blacksquare$

*Catatan asumsi.* Bukti memakai (i) keberadaan dan ketunggalan ukuran Haar [K, lihat Derksen & Kemper 2015, referensi [2]; rujukan teori Haar belum diverifikasi halaman spesifiknya], (ii) grup kompak unimodular [K], dan (iii) kontinuitas $g\mapsto f(g\cdot x)$ agar integral terdefinisi. **Hasil ini tidak berlaku** untuk grup nonkompak tanpa asumsi tambahan; dokumen ini tidak mengklaim hal itu.

**Lemma 2.3 [T] (galat nol berarti invarian).** Jika $\nu$ memiliki dukungan penuh pada $G$ dan $\mu$ memiliki dukungan penuh pada $X$, dan $f$ kontinu, maka $E_{\text{inv}}(f)=0$ jika dan hanya jika $f$ invarian.

*Bukti.* Jika $f$ invarian, integran bernilai nol di mana-mana. Sebaliknya, misalkan $E_{\text{inv}}(f)=0$. Integran $(f(g\cdot x)-f(x))^2\ge 0$ kontinu, sehingga nol pada seluruh dukungan $\nu\otimes\mu$. Dengan dukungan penuh, nol pada seluruh $G\times X$, sehingga $f(g\cdot x)=f(x)$ untuk semua $g, x$. $\blacksquare$

**Proposisi 2.4 [T] (SO(2) dan norma).** Misalkan $X=\mathbb{R}^2$ dengan aksi rotasi $R_\theta$. Maka $f(x)=\|x\|^2$ invarian.

*Bukti.* $R_\theta$ ortogonal, sehingga $\|R_\theta x\|^2=(R_\theta x)^\top(R_\theta x)=x^\top R_\theta^\top R_\theta x=x^\top x$. $\blacksquare$

**Proposisi 2.5 [T] (invarian polinomial SO(2) pada R²).** Himpunan polinomial bernilai real di $\mathbb{R}^2$ yang invarian terhadap $\{R_\theta:\theta\in\mathbb{R}\}$ adalah tepat $\mathbb{R}[\|x\|^2]$, yaitu polinomial dalam $q(x)=x_1^2+x_2^2$.

*Bukti.* Gunakan koordinat kompleks $z=x_1+ix_2$, sehingga $R_\theta$ bersesuaian dengan $z\mapsto e^{i\theta}z$. Setiap polinomial real $f$ dapat ditulis $f(z)=\sum_{a,b\ge0}c_{ab}z^a\bar z^b$ (hingga $a+b\le d$). Tulis $z=re^{i\varphi}$ dengan $r>0$. Maka
$$f(re^{i\varphi})=\sum_{a,b}c_{ab}\,r^{a+b}e^{i(a-b)\varphi}=\sum_{k\in\mathbb{Z}}\Big(\sum_{a-b=k}c_{ab}\,r^{a+b}\Big)e^{ik\varphi}.\tag{2.5.1}$$
Invariansi berarti $\varphi\mapsto f(re^{i\varphi})$ konstan untuk setiap $r$. Koefisien Fourier untuk $k\neq0$ dalam (2.5.1) harus nol:
$$\sum_{a-b=k}c_{ab}\,r^{a+b}=0\qquad\text{untuk semua }r>0,\ k\neq0.$$
Untuk $k$ tetap, pasangan $(a,b)$ dengan $a-b=k$ memberi $a+b=2b+k$, sehingga setiap pasangan memiliki pangkat $r$ yang berbeda. Ini polinomial dalam $r$ yang nol untuk semua $r>0$, sehingga setiap koefisiennya nol: $c_{ab}=0$ untuk $a\neq b$. Akibatnya $f(z)=\sum_a c_{aa}(z\bar z)^a=\sum_a c_{aa}\|x\|^{2a}$. Karena $f$ real, $c_{aa}\in\mathbb{R}$. Sebaliknya, setiap polinomial dalam $\|x\|^2$ invarian (Proposisi 2.4). $\blacksquare$

*Catatan.* Ini membuktikan bahwa $\|x\|^2$ adalah generator ring invarian SO(2) pada satu vektor di $\mathbb{R}^2$. Tidak ada klaim generalisasi ke $\mathbb{R}^{2\times m}$ atau SO(3) di dokumen ini.

**Proposisi 2.6 [T] (rata-rata trapesium periodik bersifat eksak untuk trigonometri).** Misalkan $p(\theta)=\sum_{|k|\le d}c_k e^{ik\theta}$ dan $N>d$. Definisikan $\hat p_N=\frac1N\sum_{j=0}^{N-1}p(2\pi j/N)$. Maka $\hat p_N=\frac{1}{2\pi}\int_0^{2\pi}p(\theta)\,d\theta$.

*Bukti.* $\frac1N\sum_{j=0}^{N-1}e^{ik\cdot 2\pi j/N}=1$ jika $N\mid k$, dan $0$ jika tidak (deret geometri dengan rasio $\omega^k\neq1$, $\omega=e^{2\pi i/N}$, dan $\omega^{kN}=1$). Untuk $|k|\le d<N$, $N\mid k$ hanya jika $k=0$. Sisi kanan $\frac{1}{2\pi}\int_0^{2\pi} e^{ik\theta}d\theta=\delta_{k0}$. Keduanya sama. $\blacksquare$

**Proposisi 2.7 [T] (Reynolds SO(2) dengan trapesium).** Jika $f(R_\theta x)$ adalah polinomial trigonometri dalam $\theta$ berderajat $\le d$ (misal $f$ polinomial berderajat $\le d$ di $x$), maka rata-rata $\frac{1}{2\pi}\int f(R_\theta x)\,d\theta$ dihitung eksak oleh trapesium periodik dengan $N>d$ titik.

*Bukti.* Entri $R_\theta x=(x_1\cos\theta-x_2\sin\theta,\;x_1\sin\theta+x_2\cos\theta)$ adalah trigonometri berderajat $\le1$. Monomial derajat $\le d$ dalam entri tersebut berderajat trigonometri $\le d$. Terapkan Proposisi 2.6. $\blacksquare$

**Proposisi 2.8 [T] (Reynolds dari $x_1^2$ pada SO(2)).** Untuk $x\in\mathbb{R}^2$, $\frac{1}{2\pi}\int_0^{2\pi}(R_\theta x)_1^2\,d\theta=\frac{1}{2}\|x\|^2$.

*Bukti.* $(R_\theta x)_1=x_1\cos\theta-x_2\sin\theta=r\cos(\theta+\varphi)$ dengan $r=\|x\|$. Maka $(R_\theta x)_1^2=r^2\cos^2(\theta+\varphi)=\frac{r^2}{2}(1+\cos(2\theta+2\varphi))$. Integral $\frac{1}{2\pi}\int_0^{2\pi}\cos(2\theta+2\varphi)d\theta=0$. Hasil $r^2/2$. $\blacksquare$

**Proposisi 2.9 [T] (permutasi berhingga).** Untuk $S_n$ bekerja dengan $(\sigma\cdot x)_i=x_{\sigma^{-1}(i)}$, rata-rata $\mathcal{R}f$ dari $f(x)=x_1$ adalah $\frac1n\sum_i x_i$, dan dari $f(x)=x_1^2$ adalah $\frac1n\sum_i x_i^2$.

*Bukti.* Untuk setiap $i$, ada tepat $(n-1)!$ permutasi $\sigma$ dengan $\sigma^{-1}(1)=i$. Maka $\sum_{\sigma}x_{\sigma^{-1}(1)}=(n-1)!\sum_i x_i$, dan dibagi $|S_n|=n!$ memberi $\frac1n\sum_i x_i$. Argumen yang sama untuk kuadrat. $\blacksquare$

## 3. Hasil yang tidak diklaim

- **[H]** Bahwa $\mathcal{R}$ memberi *semua* fungsi invarian: tidak benar secara umum. Untuk SO(2), hanya polinomial dalam $\|x\|^2$ yang invarian polinomial; fungsi invarian nonpolinomial tetap ada.
- **[H]** Bahwa augmentasi data setara dengan group averaging dalam kapasitas atau generalisasi: tidak dibuktikan dan tidak diklaim.
- **[H]** Bahwa model invarian eksplisit meningkatkan sample efficiency: ini hipotesis H2 pada `docs/methodology.md`, dan hanya bisa diuji secara empiris.

## 4. Hubungan ke Fase berikutnya

- Lemma 2.1 dan 2.2 menjadi dasar implementasi `reynolds_finite` dan `reynolds_so2`.
- Proposisi 2.5 dan 2.8 dijadikan uji unit dan contoh perhitungan tangan di `manual_calculations/`.
- Proposisi 2.6 menjelaskan mengapa jumlah titik trapesium $N$ harus lebih besar dari derajat trigonometri.
