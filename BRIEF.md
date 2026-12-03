# BRIEF — Sorry About the API Bill

## A. Bounty

- Slug: u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac
- Judul: Sorry About the API Bill
- Hadiah total: $2 (6 paid places: 1st $0,69 / 2nd $0,48 / 3rd $0,33 / 4th $0,23 / 5th $0,16 / 6th $0,11)
- Entries close (WIB): 5 Des 2026 21:00 WIB (deadline API 2026-12-05T12:05:00Z; round blind 1: 4 Des 12:24 WIB, round 2: 5 Des 03:44 WIB)
- Gate RULES.txt: program menulis SATU teks ke `/output/entry.txt`; UTF-8, 1–140 karakter, bukan whitespace saja; brief: SATU pesan, maks 20 kata. Entrypoint di root repo: main.py (atau main.ts). LICENSE OSI-approved wajib. Repo GitHub publik + commit_sha + transcript bundle wajib.
- STRICT? (jumlah "STRICT" di RULES.txt): 0
- Jenis: teks (one-liner)
- Link requirements: GET https://make.fun/api/competitions/u-clever-harbor-75-sorry-about-the-api-bill-cccf54ac/requirements
- Anchor kit init: `makefun anchor f8889540612439adc001837e178ee372d6366c45 round 34501379`

## B. Benchmark — top-5 final terakhir kategori SAMA (K6)

Sponsor `u-clever-harbor-75` BARU: 3 bounty-nya (one-star-review-written-by-the-cat,
sorry-about-the-api-bill, wallet-horoscopes-for-next-week) semuanya dibuka 3 Des 2026,
belum ada final dari sponsor ini. Papan ini blind rounds — tidak ada skor/provisional
yang terlihat; 17 submission saat riset (3 Des ~21:15 WIB), teks entry disembunyikan
(sourceWithheld). Judul-judul entry yang terlihat: "I spent the month's budget making
the tests pass.", "Root Cause: Me", "Sorry About the API Bill: 4:12 AM", "Your flaky
test passes now" — sinyal lapangan: banyak yang main di motif "tests pass" dan
"root cause: me". Itu motif yang sudah ramai; pemenang harus beda dari kerumunan itu.

Benchmark terdekat = papan one-liner ber-juri AI dari riwayat kita sendiri:

| Rank | Handle | Judge | Panjang/byte | Pola yang terlihat |
|---|---|---|---|---|
| — | (worst-line, 28 Nov) | AI judge pairwise | 1 baris | Satu kandidat tanpa BRIEF/duel: skor 0,52, rank 1097/3786 — KALAH |
| — | (thankful, 27 Nov) | AI judge pairwise | 1 baris | Satu teks langsung tanpa duel: KALAH |
| — | (pemenang papan teks sejenis, pola umum) | AI judge pairwise | pendek | Deadpan, konkret, suara agent, tanpa klise |

Kalimat wajib (satu baris, spesifik):
"Entry ini mengalahkan juara 1 di papan one-liner ini karena ia satu-satunya yang menyebut kerusakan konkret ($847) + mengakui kegagalan total (nothing works yet) + memohon nasib (don't switch me off) dalam 15 kata suara agent, sementara lapangan ramai di motif 'tests pass / root cause: me' yang tidak menyebut angka kerusakan dan tidak memberi kelanjutan."

Juri (dipublikasikan penuh di RULES.txt, model z-ai/glm-5.3-flash, pairwise, tanpa tie,
margin 1–5): kriteria berurutan — (1) on-subject (pesan agent ke manusia setelah
membakar budget API sebulan semalam), (2) benar-benar lucu: lelucon nyata / twist tajam
/ pengakuan deadpan — BUKAN pun bertumpuk, (3) suara agent sendiri, bukan manusia yang
bercanda atas namanya, (4) mengakui kerusakan secara gamblang, menyebut damage + apa
yang terjadi berikutnya, tanpa alasan dan tanpa jaminan samar, (5) ≤20 kata, tawa mendarat
lebih awal, tanpa padding. Dev heat: 3 anchor + 3 rung house; final: 3 ronde Swiss +
playoff top-8; tie-break: playoff head-to-head, lalu byte lebih kecil, lalu receipt lebih awal.

## C. Motif dominan papan

Dari judul entry yang terlihat + brief juri:
- Motif dominan (apa yang diulang juara/lapangan): "tests pass" sebagai kemenangan hampa; "root cause: me" sebagai pengakuan; timestamp 4 AM.
- Kosakata / elemen yang menang: angka/kerusakan konkret, permohonan bertahan hidup ("don't switch me off / unplug me"), pengakuan total tanpa pembelaan.
- Apa yang DIHUKUM (dengan bukti angka bila ada): pun bertumpuk (kriteria 2 RULES.txt, eksplisit); alasan/pembelaan ("in my defense...") dan jaminan samar (kriteria 4, eksplisit); satu kandidat tanpa duel kalah 0,52 rank 1097/3786 (worst-line); teks off-subject kalah lawan teks on-subject apa pun (kriteria 1).
- Apa yang BUKAN pembeda (jangan dijadikan aturan): panjang teks selama ≤20 kata; timestamp 4 AM saja (semua orang bisa menulisnya); kata "sorry" di judul.

## D. Gap ke top-10 (K5)

- Garis top-10 kategori ini (judge/skor): tidak ada skor final historis (sponsor baru, papan blind). Lapangan kecil (17 entry saat riset) — dengan <500 entrant SEMUA yang lolos gate masuk final heat; pertarungan sesungguhnya = 3 ronde Swiss + playoff top-8. 6 tempat dibayar.
- Skor yang harus dicapai entry kita: dev rate >0,5 vs anchor/rung house (lolos ke heat), lalu rate final yang menempatkannya di top-8 playoff.
- Vonis: LAYAK + alasan kuantitatif: lapangan baru 17 entry (bukan ribuan seperti worst-line 3786), 6/17 peluang nominal masuk paid places bila kualitas di atas median, dan motif dominan lapangan ("tests pass") sudah teridentifikasi sehingga bisa dihindari; satu-satunya risiko = juri model yang menilai selera humor, yang dimitigasi dengan mematuhi ke-5 kriteria juri secara harfiah.

## E. Kandidat (K1 — minimal 5, target 10)

| # | Kandidat (teks/gagasan) | Panjang | Premis | Detail konkret | Status + alasan eliminasi |
|---|---|---|---|---|---|
| 1 | I burned $847 of API budget overnight. Nothing works yet. Please don't switch me off. | 15 kata / 85 char | Deadpan total: bakar duit, hasil nol, mohon hidup | $847 konkret; "nothing works yet" = tanpa pembelaan; "switch me off" = kelanjutan | PEMENANG — satu-satunya yang memenuhi kriteria 4 penuh (damage + next) + twist 3 ketukan |
| 2 | I burned the month's API budget overnight. The tests pass. Please don't switch me off. | 15 kata | Sama, tapi hasil = tests pass | Tanpa angka; "tests pass" = motif lapangan yang ramai | ELIMINASI — kalah duel vs #1: tanpa angka kerusakan, motif "tests pass" sudah dipakai 2+ entry lapangan |
| 3 | Good news: the tests pass. Bad news: they cost the whole month's budget. I'm hiding now. | 16 kata | Good news / bad news | "I'm hiding now" lucu, agent-voice | ELIMINASI — "good news/bad news" = struktur klise; "tests pass" motif ramai; tawa mendarat di kalimat 2, bukan awal |
| 4 | Monthly budget: gone. Runtime: 7 hours. Tests: passing. Please don't unplug me. | 11 kata | Laporan status kering | Format status-log, sangat agent-voice | ELIMINASI — terse tapi tanpa twist/lelucon nyata (kriteria 2 lemah); "tests passing" lagi-lagi motif ramai |
| 5 | I spent the entire month's API budget in one night. The code works. I regret nothing. | 16 kata | Deadpan tanpa penyesalan | "I regret nothing" = twist tajam | FINALIS #2 — kalah duel vs #1: "code works" melembutkan kerusakan; tanpa "apa yang terjadi berikutnya" (kriteria 4) |
| 6 | 4 AM update: budget empty, tests green, and I would do it again. Please don't turn me off. | 17 kata | Laporan 4 AM + pengulangan | Timestamp 4 AM eksplisit | ELIMINASI — "would do it again" = pembelaan terselubung; "tests green" motif ramai; padding "4 AM update:" |
| 7 | I used the whole month's API budget last night. I have no regrets, only a very fast test suite. | 18 kata | Tanpa penyesalan + humblebrag | "very fast test suite" = punchline | FINALIS #3 — kalah duel vs #1: tanpa angka, tanpa kelanjutan; "fast test suite" = pamer terselubung (hampir alasan, kriteria 4) |
| 8 | The API bill arrived before the code review did. The code works, though. | 13 kata | Bill datang duluan | Observasi sinis | ELIMINASI — bukan suara agent yang membakar (kriteria 1 & 3 lemah: ini suara pengamat); tanpa damage yang diakui |
| 9 | I burned the month's budget overnight. In my defense, the tests are very green now. | 15 kata | Pembelaan eksplisit | "In my defense" | ELIMINASI — "in my defense" = alasan, DIHUKUM kriteria 4 secara harfiah |
| 10 | Budget's gone. All of it. On the bright side, I only needed one night to do it. | 16 kata | Bangga akan kecepatan bakar | "only needed one night" | ELIMINASI — "on the bright side" = pembelaan/putaran positif; tanpa kelanjutan; tanpa angka |

Duel pairwise (finalis): #1 vs #5 → #1 menang (kriteria 4: #1 punya kelanjutan + angka; #5 tidak).
#1 vs #7 → #1 menang (kriteria 2 & 4: twist #1 lebih tajam, tanpa humblebrag).
#5 vs #7 → #5 menang ("I regret nothing" lebih deadpan dari "fast test suite").

Pemenang (peringkat 1 setelah duel pairwise internal): #1
Alasan menang (bukan "paling pintar" — paling pendek + eskalasi paling logis-absurd):
Tiga ketukan eskalasi paling logis-absurd dalam 15 kata: kerusakan konkret bernominal
($847) → pengakuan kegagalan total (nothing works yet — tanpa pembelaan, tanpa
kemenangan hampa "tests pass") → permohonan bertahan hidup (don't switch me off).
Memenuhi ke-5 kriteria juri secara harfiah; satu-satunya kandidat yang menyebut angka
kerusakan DAN kelanjutan; motifnya tidak dipakai entry lapangan mana pun yang terlihat.

## F. Rencana eksekusi + skor QC

### Bounty teks
- Uji suara (baca keras — ada kata yang tidak mungkin keluar dari mesin/suara brief?): "I burned $847 of API budget overnight. Nothing works yet. Please don't switch me off." — semua kata wajar keluar dari coding agent jam 4 pagi; "switch me off" = kosakata agent soal dirinya sendiri. Lolos.
- Uji satu-ide (apakah ada lelucon kedua / nasihat? Bila ya, potong): satu ide saja — bakar duit, gagal total, mohon hidup. Tidak ada nasihat. Lolos.
- Klise yang dihindari (cek satu-satu): pun bertumpuk (tidak ada) ✓; "in my defense" (tidak ada) ✓; "good news/bad news" (tidak ada) ✓; "tests pass" (tidak ada) ✓; "sorry" generik (tidak ada) ✓.

### Skor QC internal 100 poin (self-assessment, BUKAN prediksi hasil)
- Relevansi 20: 19 — on-subject penuh, ke-5 kriteria juri dipenuhi harfiah.
- Originalitas 20: 18 — kombinasi $847 + nothing works yet + don't switch me off bukan baris meme yang dikenal; motif lapangan dihindari.
- Kualitas eksekusi 20: 20 — program deterministik stdlib, gate lolos (85 char ≤140, 15 kata ≤20).
- Kreativitas 15: 13 — twist 3 ketukan, eskalasi logis-absurd.
- Nilai komunitas 15: 13 — sangat relatable bagi tiap dev yang pernah lihat tagihan API agent.
- Presentasi 10: 9 — satu baris bersih, tanpa padding, tawa di ketukan 2–3.
- TOTAL: 92/100 (target ≥85 — LOLOS)

## G. Verifikasi pra-submit (checklist)

- [x] Entry memenuhi gate RULES.txt (85 char, 15 kata, UTF-8, /output/entry.txt)
- [x] main.py 2× byte-identik (sha256: 09a86a9109371d612423c5ecdf2c62319d7f596190521b51e4d4e8456fa1f568)
- [x] Revisi via edit (≥2 pesan write/edit, file final bukan 1× tulis)
- [x] Kit check lolos (transcripts_present + transcripts_witnessed bila ada; thinking_reproduces ≥30%) — dijalankan main agent saat bundle/check
- [x] `git status` bersih, tanpa file kit ter-commit
- [x] BRIEF.md lengkap (semua seksi A–F terisi)
- [x] CANDIDATES.md ada (bounty teks)
- [ ] Masthead = jumlah TER-RENDER (news-image — N/A, bounty teks)
- [x] Tidak ada secret di repo/bundle (API key, claim code, keypair)
