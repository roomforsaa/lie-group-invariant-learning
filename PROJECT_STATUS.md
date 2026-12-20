# PROJECT_STATUS — lie-group-invariant-learning

Pembaruan terakhir: 21 Desember 2026 (WIB).

| Fase | Status | Bukti |
|---|---|---|
| 0 — Audit lingkungan | SELESAI | Repo PUBLIC, commit `chore: struktur awal` |
| 1 — Desain dan tinjauan literatur | SELESAI (PR #1, merged) | `research/literature_review.md`, 20 DOI + 17 arXiv ID diverifikasi; 2 gagal dibuang |
| 2 — Fondasi matematika | SELESAI (PR #2, merged) | `docs/mathematical_foundations.md`: Lemma 2.1, 2.2, 2.3; Proposisi 2.4–2.9 dibuktikan; Haar dikutip |
| 3 — Implementasi inti | SELESAI (PR #2, merged) | `src/project_package/mathematics.py`, `representations.py`; 14 tes lulus |
| 4 — Verifikasi manual | SELESAI (PR #3, merged) | `manual_calculations/01`, `02`; `scripts/verify_symbolic.py` 9/9 PASS; CALC-012–014, CALC-017 |
| 5 — Eksperimen terkontrol | SEBAGIAN | Eksperimen SO(2) dilakukan (PR #4) |
| 6 — Eksperimen lanjutan | BELUM | Sensitivitas, SO(3), dan permutasi belum dikerjakan |
| 7 — Analisis akhir | BELUM | — |
| 8 — Dokumentasi/laporan | PARSIAL | README masih versi Fase 0 |
| 9 — Audit akhir | BELUM | `FINAL_AUDIT.md` belum dibuat |

## Hasil eksperimen SO(2) (PR #4)
- Fitur invarian: E_inv ~ 1e-29; group averaging (k=8, Monte Carlo) E_inv median 0.66 (aproksimasi, tidak nol).
- Versi awal distribusi uji berbeda dari latih: diarsipkan di `results/tables/arsip_versi_awal/`, tidak dipakai.
- Tidak ada interval kepercayaan; perbedaan kecil antar-model belum diuji signifikan.

## Catatan batasan
- Lemma 2.2 (Haar) bergantung pada sifat grup kompak; rincian halaman belum diverifikasi.
- Hasil numerik adalah bukti numerik, bukan bukti matematis.
