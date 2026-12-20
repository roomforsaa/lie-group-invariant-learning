# Tinjauan Literatur — Proyek A: Pembelajaran Fungsi Invarian terhadap Aksi Grup Lie

Status: **Fase 1, draf terverifikasi**. Tinjauan ini bersifat pemetaan literatur, bukan audit kebaruan lengkap. Belum ada klaim kebaruan.

Metode pencarian: Crossref (verifikasi DOI), arXiv API (verifikasi ID), OpenAlex dan Semantic Scholar (pencarian terbatas; Semantic Scholar membatasi laju permintaan dan tidak semua pencarian berhasil). Kandidat yang gagal verifikasi dibuang. Saya belum membaca isi lengkap setiap makalah; klaim "hasil utama" di bawah berasal dari judul dan abstrak yang terverifikasi, dan harus dibaca ulang sebelum dikutip di laporan akhir.

## A. Fondasi klasik (sebelum 2021)

| Sumber | Fondasi matematika | Hasil yang relevan | Hubungan dengan penelitian |
|---|---|---|---|
| [1] Hilbert, 1890 | Teori invarian aljabar | Ring invarian polinomial atas grup linear adalah finitely generated (teorema basis Hilbert, versi invarian) | Dasar invarian polinomial, Eksperimen A1–A3 |
| [2] Derksen & Kemper, 2015 | Teori invarian komputasional | Metode komputasi generator invarian | Referensi komputasi untuk generator |
| [3] Sturmfels, 1993 | Teori invarian algoritmik | Algoritma invarian dan aljabar | Referensi algoritmik |
| [4] Weyl, 1946/1997 (buku) | Grup klasik dan invarian | Teori invarian grup klasik | Referensi historis; sumber lengkap belum diverifikasi DOI-nya |
| [5] Schölkopf & Smola, 2001 | Kernel dan RKHS | Kerangka representasi fungsi | Konteks kernel invarian |
| [6] de Boor, 1978 | B-spline | Basis spline | Dipakai pada integrasi Haar numerik |

## B. Literatur 2016–2020 (fondasi ML-invarian)

| Sumber | Fondasi | Hasil utama (dari judul/abstrak) | Hubungan |
|---|---|---|---|
| [7] Anselmi et al., 2016, TCS | Invarian representasi grup | Pembelajaran representasi invarian tanpa pengawasan | Motivasi invarian berbasis grup |
| [8] Cohen & Welling, arXiv:1602.07576 (2016) | Teori grup | Jaringan konvolusional ekuivarian terhadap grup | Pembanding untuk model ekuivarian |
| [9] Zaheer et al., arXiv:1703.06114 (2017) | Fungsi simetris permutasi | Deep Sets: fungsi invarian permutasi | Eksperimen A3 |
| [10] Sokolic et al., arXiv:1610.04574 (2016) | Teori generalisasi | Batas generalisasi untuk klasifier invarian | Hubungan langsung dengan pertanyaan generalisasi |
| [11] Ravanbakhsh et al., arXiv:1702.08389 (2017) | Berbagi parameter | Ekuivariansi lewat berbagi parameter | Pembanding arsitektur |

## C. Literatur 2021–2026 (lima tahun terakhir)

| Sumber | Fondasi | Hasil utama (dari judul/abstrak) | Hubungan |
|---|---|---|---|
| [12] Elesedy & Zaidi, arXiv:2102.10333 (2021) | Teori generalisasi | "Provably strict generalisation benefit" untuk model ekuivarian | **Sangat dekat** dengan pertanyaan 6 dan 7; harus dibaca penuh |
| [13] Lyle et al., arXiv:2005.00178 (2020) | Teori generalisasi invarian | Manfaat invarian dalam jaringan saraf | **Sangat dekat** dengan pertanyaan 5–6 |
| [14] Kondor & Trivedi, arXiv:1802.03690 (2018) | Teori grup kompak | Generalisasi ekuivariansi untuk grup kompak | Dasar untuk group averaging |
| [15] Maron et al., arXiv:1901.09342 (2019) | Invarian polinomial | Universalitas jaringan invarian | **Relevan** untuk invarian polinomial |
| [16] Finzi et al., arXiv:2104.09459 (2021) | Aljabar Lie | MLP ekuivarian untuk grup matriks arbitrer | Dekat dengan Fase 2 (aljabar Lie) |
| [17] Bronstein et al., arXiv:2104.13478 (2021) | Survei geometrik | Kerangka geometric deep learning | Survei; konteks |
| [18] Gerken et al., doi:10.1007/s10462-023-10502-7 (2023) | Survei ekuivarian | Survei jaringan saraf ekuivarian | Survei; konteks |
| [19] Yarotsky, doi:10.1007/s00365-021-09546-1 (2021) | Aproksimasi | Aproksimasi universal pemetaan invarian oleh jaringan saraf | Dasar aproksimasi |
| [20] Villar et al., arXiv:2106.06610 (2021) | Invarian skalar | Ekuivarian pembelajaran mesin dan skalar universal | Dekat dengan invarian polinomial |

## Ringkasan celah (jujur)

1. Dengan literatur di atas, **gagasan dasar invariansi dan group averaging sudah dipahami dengan baik**. Proyek A tidak boleh mengklaim kebaruan teoretis.
2. Kemungkinan kontribusi yang layak diuji: implementasi terkontrol yang membandingkan MLP biasa, augmentasi, fitur invarian eksplisit, dan group averaging pada grup SO(2), SO(3), dan permutasi dengan galat invariansi yang didefinisikan jelas. Ini replikasi terverifikasi, bukan kebaruan.
3. Yang belum diverifikasi: apakah ada studi yang secara spesifik membandingkan invarian polinomial eksplisit (Hilbert) dengan group averaging pada skala kecil dengan CPU. Pencarian Semantic Scholar tidak berhasil karena pembatasan laju; ini harus dilanjutkan pada Fase 1 berikutnya.

## Daftar pustaka (IEEE)

[1] D. Hilbert, "Ueber die Theorie der algebraischen Formen," *Math. Ann.*, 1890, doi: 10.1007/BF01208503. (Volume dan halaman belum diverifikasi.)
[2] H. Derksen and G. Kemper, *Computational Invariant Theory*, 2nd ed. Berlin, Germany: Springer, 2015, doi: 10.1007/978-3-662-48422-7.
[3] B. Sturmfels, *Algorithms in Invariant Theory*. Vienna, Austria: Springer, 1993, doi: 10.1007/978-3-7091-4368-1.
[4] H. Weyl, *The Classical Groups: Their Invariants and Representations*. Princeton, NJ, USA: Princeton Univ. Press. (Tahun terbit belum pasti: Crossref menampilkan 1947 dan 2016 untuk entri yang berbeda; DOI belum diverifikasi.)
[5] B. Schölkopf and A. J. Smola, *Learning with Kernels*. Cambridge, MA, USA: MIT Press, 2001, doi: 10.7551/mitpress/4175.001.0001.
[6] C. de Boor, *A Practical Guide to Splines*. New York, NY, USA: Springer, 1978, doi: 10.1007/978-1-4612-6333-3.
[7] F. Anselmi, J. Z. Leibo, L. Rosasco, J. Mutch, A. Tacchetti, and T. Poggio, "Unsupervised learning of invariant representations," *Theor. Comput. Sci.*, 2016, doi: 10.1016/j.tcs.2015.06.048.
[8] T. S. Cohen and M. Welling, "Group equivariant convolutional networks," arXiv:1602.07576, 2016.
[9] M. Zaheer, S. Kottur, S. Ravanbakhsh, B. Póczos, R. Salakhutdinov, and A. J. Smola, "Deep sets," arXiv:1703.06114, 2017.
[10] J. Sokolić, R. Giryes, G. Sapiro, and M. R. D. Rodrigues, "Generalization error of invariant classifiers," arXiv:1610.04574, 2016.
[11] S. Ravanbakhsh, J. Schneider, and B. Póczos, "Equivariance through parameter-sharing," arXiv:1702.08389, 2017.
[12] B. Elesedy and S. Zaidi, "Provably strict generalisation benefit for equivariant models," arXiv:2102.10333, 2021.
[13] C. Lyle, M. van der Wilk, M. Kwiatkowska, Y. Gal, and B. Bloem-Reddy, "On the benefits of invariance in neural networks," arXiv:2005.00178, 2020.
[14] R. Kondor and S. Trivedi, "On the generalization of equivariance and convolution in neural networks to the action of compact groups," arXiv:1802.03690, 2018.
[15] H. Maron, E. Fetaya, N. Segol, and Y. Lipman, "On the universality of invariant networks," arXiv:1901.09342, 2019.
[16] M. Finzi, M. Welling, and A. G. Wilson, "A practical method for constructing equivariant multilayer perceptrons for arbitrary matrix groups," arXiv:2104.09459, 2021.
[17] M. M. Bronstein, J. Bruna, T. Cohen, and P. Veličković, "Geometric deep learning: Grids, groups, graphs, geodesics, and gauges," arXiv:2104.13478, 2021.
[18] J. E. Gerken, J. Aronsson, O. Carlsson, H. Linander, F. Ohlsson, dan C. Petersson, "Geometric deep learning and equivariant neural networks," *Artif. Intell. Rev.*, 2023, doi: 10.1007/s10462-023-10502-7. (Crossref memuat enam penulis pertama; penulis ke-7 dan seterusnya belum diverifikasi.)
[19] D. Yarotsky, "Universal approximations of invariant maps by neural networks," *Constr. Approx.*, 2021, doi: 10.1007/s00365-021-09546-1.
[20] S. Villar, D. W. Hogg, K. Storey-Fisher, W. Yao, and B. Blum-Smith, "Scalars are universal: Equivariant machine learning, structured like classical physics," arXiv:2106.06610, 2021.

Catatan verifikasi: daftar penulis [18] hanya memuat enam nama dari Crossref; daftar lengkap belum dicocokkan dengan arXiv 2105.13926. Harus dicek ulang sebelum laporan final.


## Catatan verifikasi yang belum selesai
- Volume, nomor, dan halaman untuk entri jurnal dan prosiding belum diverifikasi dari sumber penerbit. Entri yang bertanda "belum diverifikasi" tidak boleh dikutip dengan rincian itu di laporan final.
- Entri buku dengan tahun terbit yang berbeda di Crossref harus diperiksa di halaman penerbit.
- Koreksi dari audit ini: Tikhomirov dan Kolmogorov tidak berada dalam *Selected Works of A. N. Kolmogorov* seperti versi awal draf; judul buku induk diganti dengan entri Crossref.
