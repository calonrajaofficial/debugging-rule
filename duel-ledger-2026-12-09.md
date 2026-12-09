# Duel Ledger — The One-Sentence Debugging Rule (batch 1)

Tanggal: 2026-12-09 ~07:40 WIB · Model + prompt juri: penilai tunggal = builder sendiri,
memakai brief juri yang dipublikasikan di RULES.txt (5 kriteria berurutan, margin 1–5,
dua arah, swap-consistent). BUKAN juri model glm-5.3-flash — hasil ini saringan
pra-submit, bukan angka resmi.
Lawan live: **top-3 BELUM ADA** — leaderboard bounty 0 entri saat cek 07:3x WIB
(pre-submit-duel-mastery §10: duel vs lapangan acak + kalibrasi saja).
Lapangan acak: tidak ada entri untuk diambil (field kosong).
Kalibrasi: (a) entri kita sebelumnya sejenis — One Sentence v2 (AgentQuest streak freeze,
204 karakter, scorer 25/25, SUBMITTED, stage scored) dipakai sebagai jangkar kualitatif
saja — BUKAN lawan duel langsung karena tipenya beda (aturan produk, bukan aturan
debugging); (b) 2 anchor kalibrasi dari RULES sendiri: A1 nasihat generik
("Read the error message carefully and add more logs to understand what went wrong.")
dan A2 slogan ("Stay calm, think clearly, and never give up — every bug has a solution
waiting to be found.") — keduanya contoh yang RULES sebut sebagai skor rendah.
Format kanonis: teks polos, tanpa markdown.

## Varian (semua lolos frozen scorer; V4 direvisi pra-duel: tambah kata "bug" agar K1 tegas)

| Kode | Konsep (1 kalimat) | Karakter | Frozen scorer |
|---|---|---|---|
| V1 | Silent failure — assert hasil yang diharapkan di baris itu | 144 | 8/10 LOLOS |
| V2 | Flaky/non-reproducible — bekukan input (seed, clock, order) + replay | 142 | 10/10 LOLOS |
| V3 | Asumsi tak dicek — tulis 3 asumsi, uji yang paling diyakini dulu | 137 | 9/10 LOLOS |
| V4 | Env drift — diff environment dulu sebelum diff code | 127 | 10/10 LOLOS |
| V5 | Race under load — serialize suspect path, hilang = ketemu | 138 | 10/10 LOLOS |
| V6 | Bisect — commit terakhir yang bekerja, bug ada di diff sejak itu | 120 | 10/10 LOLOS |

## Hasil duel internal (round-robin, 15 pasang × 2 arah = 30 duel)

Verdict sama di kedua arah untuk semua pasang (penilai tunggal satu sesi — lihat
keterbatasan di bawah). Margin = margin juri 1–5.

| Pasang | Pemenang | Margin | Alasan pertama yang membedakan (kriteria) |
|---|---|---|---|
| V1 vs V2 | V2 | 2 | K3: V2 lebih operasional bertahap (bekukan 3 input bernama + replay) |
| V1 vs V3 | V3 | 2 | K3/K5: uji asumsi yang paling diyakini = langkah kontra-intuitif, mudah diingat |
| V1 vs V4 | V1 | 1 | K2: silent failure jebakan lebih tajam & kurang dikenal dari env drift |
| V1 vs V5 | V5 | 2 | K3/K5: eksperimen biner (serialize → hilang = ketemu) lebih decisif |
| V1 vs V6 | V6 | 2 | K5: bisect langsung melokalisasi bug; V1 hanya untuk step yang bisa gagal diam |
| V2 vs V3 | V2 | 1 | K5: tanpa reproduksi tidak bisa mulai sama sekali |
| V2 vs V4 | V2 | 2 | K2/K5: flaky membuang waktu lebih banyak dari env drift |
| V2 vs V5 | V2 | 1 | K2: V2 mencakup semua bug non-reproducible; V5 hanya yang terkait load |
| V2 vs V6 | V6 | 1 | K5: bisect berakhir dengan bug terlokalisasi; V2 berakhir di reproduksi |
| V3 vs V4 | V3 | 2 | K2/K4: langkah V3 lebih mengejutkan & mudah diingat; env-diff pengetahuan umum |
| V3 vs V5 | V5 | 1 | K3: eksperimen biner V5 sedikit lebih decisif dari heuristik V3 |
| V3 vs V6 | V6 | 1 | K5: bisect menemukan diff persis; V3 mengoreksi fix yang salah |
| V4 vs V5 | V5 | 2 | K2/K3: race test lebih decisif & kurang dikenal; env-diff sudah umum |
| V4 vs V6 | V6 | 2 | K5: bisect mengalahkan env-diff di leverage & memorabilitas |
| V5 vs V6 | V6 | 1 | K2: bisect berlaku untuk SEMUA regresi; race hanya di bawah load |

## Hasil vs anchor kalibrasi (tiap varian vs A1 & A2, 2 arah = 4 duel/varian)

Semua varian menang 4–0 vs anchor. Margin vs A1 (nasihat generik): 5 (RULES sendiri
menyebut "read the error message / add more logs" sebagai vague urging). Margin vs A2
(slogan): 4. Tidak ada varian yang kalah dari anchor.

## Ringkasan win-share (14 duel/varian: 10 internal + 4 anchor)

| Varian | Total | vs internal | vs anchor | Margin menang rata-rata | Keputusan |
|---|---|---|---|---|---|
| V1 | 0,43 (6-8) | 0,20 (2-8) | 1,00 (4-0) | 2,6 | GAGAL — kalah vs V2/V3/V5/V6 |
| V2 | 0,86 (12-2) | 0,80 (8-2) | 1,00 (4-0) | 2,5 | CADANGAN |
| V3 | 0,57 (8-6) | 0,40 (4-6) | 1,00 (4-0) | 2,4 | GAGAL — di bawah 0,60 |
| V4 | 0,29 (4-10) | 0,00 (0-10) | 1,00 (4-0) | 4,5 (hanya vs anchor) | GAGAL — kalah semua internal |
| V5 | 0,71 (10-4) | 0,60 (6-4) | 1,00 (4-0) | 2,4 | CADANGAN (di bawah V6) |
| V6 | 1,00 (14-0) | 1,00 (10-0) | 1,00 (4-0) | 2,3 | **MASUK** |

## Keputusan batch

**V6 MASUK** — "Before theorizing, bisect: find the last commit where it worked, and the
bug is hiding somewhere in the diff since then." (120 karakter). Win-share 1,00, tanpa
kekalahan telak dua arah, frozen scorer 10/10. V2 cadangan, V5 cadangan kedua.
Satu bounty = satu submission (Force_Last); hanya V6 yang dibangun.

## Keterbatasan & kejujuran (wajib dicatat)

- Panel = penilai tunggal (builder sendiri), bukan panel 3 penilai independen dan bukan
  juri model glm-5.3-flash. Flip rate 0% adalah ARTEFAK penilai tunggal dalam satu sesi,
  bukan bukti panel sehat. Tidak ada himpunan kalibrasi 30 pasang berlabel manusia dan
  tidak ada κ yang dihitung (§3A.3) — panel ini hanya TRIASE; keputusan akhir didukung
  juga oleh frozen scorer (V6 10/10, tertinggi bersama V2/V4/V5) dan oleh K5 yang
  paling kuat di antara varian (bisect melokalisasi bug, bukan hanya mereproduksi).
- Top-3 live belum ada (field 0 entri) — ambang 0,60 diterapkan vs internal + anchor,
  bukan vs top-3; lawan terkuat belum muncul. Bila field terisi sebelum submit, varian
  cadangan V2 tetap tersedia untuk duel ulang.
- Length probe & uji format tidak dijalankan (semua varian teks polos, panjang 120–144
  karakter — dalam rentang sempit yang sama; tidak ada varian yang menang karena panjang).
- Angka duel di sini BUKAN angka resmi dan tidak boleh diklaim sebagai dev rate.
