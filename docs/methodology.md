# Desain Penelitian — Proyek A (Lie group invariant learning)

Status: **Fase 1, draf**.

## Pertanyaan penelitian
Lihat `research/research_questions.md`.

## Hipotesis (dinyatakan sebagai hipotesis, bukan hasil)
- H1: Pada data sintetis dengan grup SO(2) yang diketahui, fitur invarian eksplisit (norma kuadrat) menurunkan galat invariansi E_inv menjadi mendekati nol secara eksak, sedangkan MLP biasa tidak.
- H2: Pada sampel kecil, model dengan fitur invarian eksplisit memerlukan data pelatihan lebih sedikit untuk mencapai galat uji tertentu dibanding MLP biasa. (Ini hipotesis; belum diuji.)
- H3: Jika fungsi target tidak invarian, model dengan invarian eksplisit gagal secara sistematis (bias struktural). (Hipotesis.)

## Asumsi matematis
- Grup kompak (SO(2), SO(3)) dan grup berhingga (permutasi). Untuk grup nonkompak tidak ada klaim.
- Aksi kontinu. Haar measure ternormalisasi.

## Variabel dan metrik
- Variabel bebas: jenis model, jumlah sampel pelatihan, sudut sampel transformasi.
- Metrik: galat invariansi E_inv = rata-rata |f(g·x) − f(x)|², training/test loss, sample efficiency.
- Dibedakan: invariansi eksak (analitik) dan invariansi aproksimasi (numerik).

## Metode pembanding
MLP biasa; MLP dengan augmentasi; model dengan fitur invarian eksplisit; group averaging (grup berhingga secara eksak, grup kontinu dengan kuadratur).

## Kemungkinan kegagalan
- Galat kuadratur pada group averaging kontinu.
- Model baseline dengan kapasitas tidak sebanding.
- Hasil negatif (H2 bisa tidak terbukti) harus dilaporkan.

## Batasan
Semua hasil bersifat sintetis dan CPU-scale. Tidak ada generalisasi ke dataset nyata.
