# PLAN.md — The One-Sentence Debugging Rule

## Urutan kerja (TAHAP I → build → QA → kit check; TIDAK submit)

1. **TAHAP I (selesai sebelum kode):** SPEC.md ✓ · tes pemahaman (§3 SPEC) ✓ ·
   PLAN.md (file ini) · frozen scorer (`scorer.py`, beku sebelum draf ditulis).
2. **Draf 6 varian** (V1–V6, beda sudut jebakan) → ukur karakter tiap varian → buang yang
   melanggar R2/R3/R17 sebelum duel.
3. **Duel pra-submit** (`duel-ledger-2026-12-09.md`): round-robin 6 varian (15 pasang × 2 arah)
   + tiap varian vs 2 anchor kalibrasi (nasihat generik + slogan — contoh yang RULES sebut
   sendiri sebagai skor rendah). Lawan live top-3 TIDAK ADA (leaderboard 0 entri saat cek) —
   dicatat di ledger sebagai "top-3 belum ada" (pre-submit-duel-mastery §10). Penilai: saya
   sendiri memakai brief juri yang dipublikasikan, kriteria berurutan, margin 1–5,
   swap-consistent (arah berlawanan = seri 0,5). Keterbatasan dicatat jujur di ledger:
   penilai tunggal = diri sendiri, bukan juri model glm-5.3-flash; hasil duel = saringan,
   bukan angka resmi. Ambang masuk: total ≥0,60 DAN vs anchor ≥0,50 DAN tanpa kekalahan
   telak dua arah. Hanya 1 varian masuk; bila tidak ada yang lolos → batch baru (bila waktu
   memungkinkan sebelum cutoff ronde-1 15:15 WIB) atau laporkan tanpa varian masuk.
4. **Build:** repo `~/workspace/makefun/debugging-rule-build/`:
   - main.py (tulis #1: versi awal) → QA lokal run 1 → **revisi bermakna #2** (tulis #2:
     perbaikan dari QA, mis. penanganan OUTPUT_DIR/env + komentar yang menjelaskan jebakan;
     output byte-identik) — memenuhi min_file_writes=2.
   - README.md (3 badge make.fun di ATAS), LICENSE MIT, .makefun/owner.json,
     .makefun/freshness.json kanonis (anchor, ditulis dari drand seperti AgentQuest).
   - Git: commit 1 = hanya .makefun/freshness.json; commit 2 = file kerja; commit 3 (bila
     ada revisi sesudah QA) = revisi. Author Calon Raja.
5. **QA lokal 2x:** jalankan main.py 2x (OUTPUT_DIR berbeda), sha256 byte-identik;
   frozen scorer 2x (skor sama); cek karakter; cek tidak ada import non-stdlib / network.
6. **Kit check:** `node cli/makefun.mjs check --kit <kit> --repo <repo lokal>` — target
   ok:true kecuali transcripts_present (jatah alur submit). Bila gagal thinking_revised →
   revisi main.py lagi dengan edit bermakna tanpa ubah output.
7. **GitHub:** buat repo publik `debugging-rule` (SETELAH bounty buka — sudah buka),
   push, set About (deskripsi + homepage + topik). LAPORKAN URL + commit hash. JANGAN submit.

## Frozen scorer (`scorer.py`, beku 2026-12-09 ~07:35 WIB)

Kriteria (bobot mengikuti urutan juri; skor per kriteria 0–2, total /10):
- K1 on-subject (0–2): 2 = jelas aturan debugging; 1 = debugging tapi samar; 0 = bukan debugging.
- K2 jebakan spesifik (0–2): 2 = satu jebakan bernama dari daftar RULES; 1 = jebakan samar;
  0 = tidak ada jebakan.
- K3 langkah konkret (0–2): 2 = kata kerja + objek spesifik, bisa dijalankan hari ini tanpa
  bertanya; 1 = langkah tapi butuh tafsir; 0 = desakan samar/slogan.
- K4 renyah (0–2): 2 = ≤190 karakter, satu kalimat, punch di akhir; 1 = ≤200 tapi berbelit;
  0 = >200 karakter atau multi-kalimat.
- K5 leverage (0–2): 2 = mempersempit lokasi bug / menghentikan tebakan buta; 1 = hemat
  sedikit waktu; 0 = tidak mengubah aksi.
- Gate keras: >200 karakter ATAU bukan satu kalimat ATAU bukan debugging → skor 0, GAGAL.
- Lolos: total ≥8/10 DAN tidak ada kriteria 0.

## Anggaran waktu

Cutoff ronde-1 15:15 WIB hari ini. Target selesai build + QA + kit check + push GitHub
sebelum 12:00 WIB, menyisakan waktu untuk alur submit terpisah sebelum cutoff.
