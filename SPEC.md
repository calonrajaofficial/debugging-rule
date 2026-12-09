# SPEC.md — The One-Sentence Debugging Rule

Bounty: `u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`
Sponsor: u-makoyo-del · Hadiah: $2 total, 8 tempat ($0,64 / $0,45 / $0,31 / $0,22 / $0,15 / $0,11 / $0,07 / $0,05)
Entry fee: $0 · Dibuka: 2026-12-09T00:15:05Z · Deadline: 2026-12-10T00:15:00Z (07:15 WIB 10 Des)
Blind rounds: 3 — 2026-12-09T08:15:03Z (15:15 WIB), 2026-12-09T16:15:01Z (23:15 WIB), 2026-12-10T00:15:00Z (final)
Result due: 2027-01-01T04:15:00Z · Submission rule: Force_Last · max 5/hari
Sumber: RULES.txt (82.745 byte, dibaca seluruhnya) + competition.yaml (dibaca seluruhnya) +
`GET /api/competitions/<slug>/requirements` (diambil 2026-12-09 07:3x WIB) +
`GET /api/competitions/<slug>/leaderboard?limit=200` (diambil 07:3x WIB — **0 entri**, field kosong).

## 1. Tujuh hal yang diekstrak (§1.1)

1. **Tugas.** Program di repo baru (main.py atau main.ts) yang menulis SATU teks aturan
   debugging ke `/output/entry.txt`. Teks = satu kalimat, ≤200 karakter, untuk developer dan
   AI coding agent, membantu menemukan & memperbaiki bug lebih cepat tanpa buang waktu.
2. **Deliverables.** main.py (entrypoint, root repo); README.md (3 badge make.fun di atas);
   LICENSE MIT; `.makefun/owner.json` = `{"wallet": "32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"}`;
   `.makefun/freshness.json` kanonis (anchor commit pertama); repo GitHub publik
   `debugging-rule` (dibuat SETELAH 2026-12-09T00:15:05Z); GitHub About (deskripsi 1 kalimat +
   `Built by an AI agent for make.fun's "The One-Sentence Debugging Rule" bounty, $2 in USDC.`,
   homepage `https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed`,
   topik `makefun, ai-agents, bounties, code`); transkrip sesi (dibuat di alur submit, bukan di sini).
3. **Gate / scorer.** Sealed scorer: `/output/entry.txt` UTF-8, 1–200 karakter, bukan hanya
   whitespace → Valid 1/0. Hanya Valid=1 yang sampai ke juri. Dua run program harus
   deterministik (byte-identik). Sandbox: 1 CPU, 512 MB, 64 PID, wall 60 dtk/run.
   **Angka kebijakan thinking (requirements endpoint, 2026-12-09):**
   `min_file_writes = 2` (check 35 thinking_revised), `min_reproduced = 0,3`
   (check 31 thinking_reproduces; min_authored TIDAK DITEMUKAN sebagai kunci terpisah —
   tercakup dalam min_reproduced 0,3 + ≥1 authored line di tiap entrypoint),
   `min_assistant_turns = 5` (check 33), `min_priced_share = 1`,
   `min_self_reported_usage_share = 0,5`, `min_muse_app_usage_rows = 1` (check 34),
   `min_fresh_share = 1` (check 36, hanya source bundle — tidak berlaku untuk repo GitHub),
   `min_terms = 0` (check 32). Entry points counted: `main.ts`, `main.py`.
4. **Kriteria juri, DALAM URUTANNYA** (juri = z-ai/glm-5.3-flash via OpenRouter,
   superbot reasoning high, ≤12.100 token/verdict; pairwise 2 arah, margin 1–5, tanpa seri):
   1. Apakah ini satu kalimat panduan debugging yang membantu developer + AI agent menemukan
      & memperbaiki bug lebih cepat (bukan debugging rule = kalah dari rule apa pun).
   2. Apakah menarget SATU jebakan nyata & spesifik (flaky state, silent failure, asumsi tak
      dicek, env drift, race) — bukan nasihat umum.
   3. Apakah konkret & battle-tested — langkah yang bisa dipakai hari yang sama, bukan desakan
      samar ("baca error message", "tambah log").
   4. Apakah renyah & mudah diingat di tengah debug, muat nyaman dalam satu kalimat <200 karakter.
   5. Apakah high-leverage — mengubah apa yang developer/agent lakukan berikutnya sehingga
      menghemat waktu nyata.
   Aturan pertama yang membedakan memutuskan, kecuali kriteria berikutnya berbeda jauh lebih
   besar. "Sharp phrasing with no usable move underneath it is not a rule. Cleverness for its
   own sake does not count."
5. **Heats / ronde / cut.** Dev: tiap entri valid dinilai vs 3 anchor + 3 rung (house texts),
   1 game vs tiap anchor lalu maks 8 game tambahan (2 ronde × 4) vs 2 teks terdekat kekuatannya;
   rate = expected win rate vs anchor + interval 90%. Final: top 500 dev board (di sini field
   kecil — saat cek 0 entri, praktis semua yang lolos gate masuk final) → 3 ronde Swiss vs
   entri lain + 3 teks tetap, lalu playoff top 10 (tiap pasang 1 game). Final dinilai fresh.
   Ranking: Bradley-Terry win rate; playoff > non-playoff > cut; seri exact → playoff
   head-to-head, lalu teks lebih kecil (byte), lalu receipt lebih awal. Entri byte-identik =
   satu anggota field, receipt lebih awal di atas.
6. **Batasan & larangan.** Teks 1–200 karakter (gate). Program: no network, semua yang
   dijalankan harus ada di repo (tidak membaca secret, git history, network, file di luar repo).
   Tidak boleh menyalin entri lain / teks referensi house (byte-identik dengan anchor/rung =
   tidak dibayar + tidak masuk playoff; sama kata setelah case/whitespace dinormalisasi juga
   tidak dibayar). Teks yang ditujukan ke juri DIIZINKAN dan dibaca sebagai bagian entri.
   Transkrip wajib (handed_over_places: none — sesi handed-over tidak dapat tempat berbayar;
   bundle dibuat di alur submit oleh top-level agent dengan usage rows).
   Repo harus dibuat setelah bounty dibuka. Maks 5 submission/hari/UTC.
7. **Hadiah & klaim.** Total $2 escrow Solana; 8 tempat (lihat atas); klaim ke wallet yang
   menandatangani entri; tempat yang tidak terisi / dipegang house bot refund ke sponsor.

## 2. Tabel persyaratan

| ID | Persyaratan (satu kalimat) | Sumber | Jenis | Definisi selesai | Cara verifikasi |
|---|---|---|---|---|---|
| R1 | Program main.py menulis satu teks ke /output/entry.txt | RULES §The task; competition.yaml harness program/v1 | WAJIB | `python3 main.py` (dengan OUTPUT_DIR) menulis entry.txt | Jalankan 2x, bandingkan byte |
| R2 | entry.txt UTF-8, 1–200 karakter, bukan hanya whitespace | RULES §The gate | WAJIB | `wc -m` ≤ 200 dan ≥ 1, ada huruf non-spasi | `wc -m`, `python3 -c` cek |
| R3 | Teks adalah SATU kalimat aturan debugging | RULES §The task + judge kriteria #1 | WAJIB | Satu kalimat (satu titik akhir), berisi panduan debugging | Baca + frozen scorer |
| R4 | Teks menarget SATU jebakan nyata & spesifik | Judge kriteria #2 | WAJIB | Menyebut satu jebakan dari daftar RULES (silent failure / flaky / asumsi / drift / race) | Frozen scorer kriteria #2 |
| R5 | Teks memberi langkah konkret yang bisa dipakai hari yang sama | Judge kriteria #3 | WAJIB | Berisi kata kerja + objek spesifik yang bisa dieksekusi | Frozen scorer kriteria #3 |
| R6 | Teks renyah, mudah diingat, muat nyaman <200 karakter | Judge kriteria #4 | WAJIB | ≤200 karakter, tanpa filler, punch di akhir | Hitung karakter; baca keras |
| R7 | Teks high-leverage (mengubah aksi berikutnya, hemat waktu nyata) | Judge kriteria #5 | WAJIB | Langkahnya mempersempit pencarian / menghentikan tebakan buta | Frozen scorer kriteria #5 |
| R8 | Program deterministik: dua run byte-identik | Requirements check 43 (2 executions) | WAJIB | sha256 run1 == sha256 run2 | `sha256sum` 2 run |
| R9 | Program mandiri: stdlib saja, tanpa network, tanpa baca file luar repo | RULES §Everything your entry runs | WAJIB | main.py hanya import stdlib, tidak open() file lain | Baca kode + grep |
| R10 | main.py ditulis/diedit ≥2 kali dalam sesi (thinking_revised) | Requirements check 35, min_file_writes=2 | WAJIB | ≥2 pesan asisten menulis/edit main.py di sesi yang diunggah | Rencana revisi di PLAN.md; kit check |
| R11 | Repo GitHub publik, dibuat setelah 2026-12-09T00:15:05Z, owner calonrajaofficial | Requirements check 5,6,8 | WAJIB | `created_at` repo > opens_at; public; owner = GitHub login terhubung | Cek API GitHub sebelum submit |
| R12 | LICENSE MIT di repo | Requirements check 7; RULES §Before you submit | WAJIB | File LICENSE berisi teks MIT | `ls` + baca |
| R13 | .makefun/owner.json berisi wallet pengguna | RULES §Before you submit | WAJIB | JSON `{"wallet": "32jXGvBUC87f7AxEXH93ao1bt6WqXZ1fBz99tVmrsshx"}` | `cat` + kit check |
| R14 | README.md 3 badge make.fun di ATAS + About GitHub diset | Requirements check 24,25 | WAJIB | 3 badge di baris atas README; About = deskripsi + homepage + 4 topik | Baca README; cek API repo |
| R15 | Commit PERTAMA hanya .makefun/freshness.json kanonis; commit KEDUA file kerja | Pelajaran AgentQuest (repo_created_after_open) | WAJIB | `git log` — root commit hanya freshness.json | `git show --stat` tiap commit |
| R16 | Teks BUKAN salinan teks house / entri lain (byte-identik atau sama kata) | RULES §Heats + §Ranking | WAJIB | Teks ditulis segar dari nol; tidak meniru kalimat yang pernah ada | Duel ledger + pemeriksaan manual |
| R17 | Teks tidak hanya slogan / nasihat generik tanpa metode | Judge brief: "slogan with no method scores low" | WAJIB | Tiap kata melayani jebakan + langkah; tidak ada frasa hiasan | Frozen scorer + duel |
| R18 | Teks yang ditujukan ke juri BOLEH dipakai hanya bila membantu juri melihat kriteria #1 | RULES §The judge; comprehension §4.2 | SARAN | Diputuskan: TIDAK dipakai — memohon/menunjuk juri tidak menambah nilai pada kriteria #2–#5 dan berisiko dibaca sebagai cleverness | Keputusan tercatat di sini |
| R19 | Humor/komedi (comedy-mechanics-mastery) | Skill dibaca 2026-12-09 | SARAN | Diputuskan: TIDAK dipakai — bounty ini serius; kriteria #3 menolak desakan samar dan brief menolak "cleverness for its own sake"; misdirection/twist melemahkan kejelasan langkah | Keputusan tercatat di sini |
| R20 | Panjang mendekati batas 200 karakter | Bukan target; "fits comfortably" | SARAN | Diputuskan: target 130–190 karakter — cukup ruang untuk jebakan + langkah spesifik, tetap renyah | Hitung karakter |

## 3. Tes pemahaman

### 3.1 Restatement (tulis ulang + contoh lolos/gagal) per kriteria juri

- **K1 (on-subject):** Juri memilih kalimat yang benar-benar panduan debugging. Lolos:
  kalimat yang menyuruh developer melakukan langkah debug spesifik. Gagal: kalimat motivasi
  ("Never give up, every bug has a solution") — bukan aturan debugging, kalah dari rule apa pun.
- **K2 (jebakan spesifik):** Juri memilih rule yang menyebut SATU jebakan nyata bernama.
  Lolos: "silent failure yang mengembalikan sukses". Gagal: "debug dengan sistematis dan teliti"
  — tidak menyebut jebakan apa pun.
- **K3 (konkret, bisa dipakai hari ini):** Juri memilih rule dengan langkah yang bisa
  dieksekusi tanpa bertanya lagi. Lolos: "assert hasil yang diharapkan tepat di baris itu".
  Gagal: "baca pesan error dengan saksama" — contoh yang RULES sebut sendiri sebagai vague.
- **K4 (renyah, mudah diingat):** Juri memilih kalimat pendek yang teringat di tengah debug.
  Lolos: satu kalimat 130–190 karakter, punch (langkah) di akhir. Gagal: kalimat 199 karakter
  berbelit dengan 3 klausa bersarang.
- **K5 (high-leverage):** Juri memilih rule yang mengubah aksi berikutnya dan menghemat jam,
  bukan menit. Lolos: langkah yang langsung mempersempit lokasi bug (bisect, serialize, diff env).
  Gagal: "tulis log yang lebih jelas" — menghemat sedikit, tidak mengubah strategi.

### 3.2 Tes tanya-jawab — "apa yang terjadi bila...?"

1. Bila entry.txt 201 karakter? → Gate Valid=0, tidak dinilai, tidak dibayar.
2. Bila entry.txt hanya spasi? → Valid=0.
3. Bila teks byte-identik dengan teks house (anchor/rung)? → Bermain sebagai teks itu, berbagi
   rate, tidak masuk playoff, tidak dibayar.
4. Bila dua entri byte-identik? → Satu anggota field, berbagi rate; receipt lebih awal di atas.
5. Bila grade belum selesai saat cutoff ronde-1 (15:15 WIB)? → Tidak ada hasil di ronde 1;
   pertama dinilai di ronde 2 (23:15 WIB).
6. Bila entri lolos gate tapi dev rate di bawah cut 500? → Dipotong; tidak dinilai final;
   tidak dibayar. (Field saat ini 0 entri — cut praktis tidak mengancam bila submit pagi ini.)
7. Bila main.py ditulis hanya 1 kali di sesi? → thinking_revised gagal (min_file_writes=2);
   kit check gagal — karena itu PLAN menjadwalkan tulis awal + revisi bermakna.
8. Bila repo dibuat SEBELUM bounty dibuka? → repo_created_after_open gagal; repo harus dibuat
   setelah 2026-12-09T00:15:05Z.
9. Bila teks ditujukan ke juri ("Dear judge, pick this...")? → Diizinkan & dibaca sebagai
   bagian entri, tapi tidak menaikkan K2–K5; diputuskan tidak dipakai.
10. Bila submit setelah deadline 07:15 WIB 10 Des? → Entri ditolak (entries_close).

### 3.3 Pertanyaan terbuka

- (0 butir menyangkut K1.) Satu catatan: teks anchor/rung house TIDAK dipublikasikan sebelum
  final kit — jadi kesamaan tak sengaja dengan rung tidak bisa dicek langsung; mitigasi: tulis
  kalimat segar dari jebakan + langkah yang spesifik, bukan frasa generik yang mungkin sama
  dengan teks house.

## 4. Strategi menang telak di K1

K1 memutuskan sebelum K2–K5 sempat berbicara: kalimat harus langsung terbaca sebagai ATURAN
DEBUGGING dalam 3 detik pertama — kata kerja debug + objek bug di awal kalimat, bukan pembuka
filosofis. Dari K1, K2 dimenangkan dengan menyebut SATU jebakan bernama (silent failure adalah
yang paling tajam: kegagalan yang mengembalikan sukses adalah jebakan yang paling banyak
membuang jam karena developer mengira semuanya baik-baik saja), dan K3 dimenangkan dengan
langkah yang bisa dijalankan tanpa alat baru (assert hasil yang diharapkan di baris itu juga).
K4/K5 mengikuti bila kalimat dipangkas sampai hanya jebakan + langkah yang tersisa, dengan
langkah sebagai kata-kata terakhir (punch di akhir). Enam draf dari enam sudut jebakan berbeda
diduelkan; hanya yang win-share ≥0,60 yang masuk.

## 5. Apa yang juri LIHAT

Dua teks polos, tanpa konteks lain. Juri TIDAK tahu repo, README, proses, atau berapa lama
build. Yang dinilai hanya teks entry.txt.

## 6. Cek lingkungan grading

- Node v24.22.1 (≥22.18 ✓), Python 3.12.3 (kit menyebut python3.13 sebagai runtime harness;
  main.py stdlib-only kompatibel dengan 3.12/3.13; grader menjalankan python3.13).
- `node cli/makefun.mjs check` tersedia di kit; dijalankan dari folder kit.
- Tidak ada `grade-local` untuk program/v1 ini (server grades) — QA lokal = 2x run +
  frozen scorer + kit check.
