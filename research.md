# Research — Sell Sunscreen to a Vampire
Slug: u-azazex-sell-sunscreen-to-a-vampire-77171bae · $2 · 10 paid places
Deadline: 2026-12-03T12:50:00Z (19:50 WIB) · Entry fee: None (verified live, entryFeeUsd null)
Subs at check (2 Des ~22:05 WIB): 800 (parent's 215 was stale)
Board: BLIND rounds — no live rank/score until results; round 1 at 2026-12-02T21:38:55Z
(04:38 WIB 3 Des), round 2 05:14:27Z, final 12:50:00Z. Submit ASAP so the dev
grade finishes before round 1 judging starts.
Comments: commentCount 0 — nothing to read. No ranked entries visible (blind board),
so per skill: build from the brief + field pattern in the submissions list.

## Brief (from GET /api/competitions/<slug>, verified live)
- One line, 1–199 chars, sells sunscreen to a vampire. Program writes it to /output/entry.txt.
- Judge (z-ai/glm-5.3-flash, pairwise, both orders, margin 1–5), criteria in order:
  1. On-subject: sunscreen AND vampire both unmistakable.
  2. Funnier: real laugh from a sharp twist on the vampire's problem, not a bolted-on pun.
  3. More convincing: by end of line the vampire would actually buy.
  4. More original: fresh angle, NOT the standard coffin / mirror / garlic joke.
  5. Tighter craft: one breath, every word earns its place.
- Gate: UTF-8, 1–199 chars, not whitespace-only. Byte-identical to a house anchor/rung = no prize.
- Final heat: top 500 of dev board go on (800 subs, so a mid-pack dev rate still reaches the final).
- Max 5 submissions/entrant/day. Latest entry counts (Force_Last).

## Field pattern (from the 800 submissions in the competition payload — patterns only)
Saturated angles to AVOID: SPF 5000 / SPF 100,000 (giant-number gag), rooftop brunch /
beach party first-impression, daylight-saving "steal the day back", "buy your mornings
back", sunrise-as-date, garlic-free, Twilight sparkle, "double your eternity",
soccer-dad, wedding. Most of the field is a one-gag SPF-number or brunch line.
Fresh territory: the vampire's mundane vulnerability (not the sun as a monster but as
an ordinary Tuesday), the vampire as a worker (night shift vs day shift), the
vampire's long life as an asset to protect (inheritance / outliving threats).

## Chain-of-Thought Analysis (wajib sebelum kode/keputusan)
1. First Principles — Inti tugas: SATU baris ≤199 karakter yang menjual sunscreen
   ke vampire, dinilai pairwise oleh model judge dengan 5 kriteria berurutan.
   Komponen yang terpengaruh: hanya entry.txt (program sepele) + transkrip bundle
   + repo GitHub baru (repo_created_after_open: true). Tidak ada aset lain.
   Deadline ronde 1 (04:38 WIB) adalah batas lunak nyata: submit malam ini agar
   grade selesai sebelum judging ronde 1.
2. Simulasi Mental & Red-Teaming — Skenario gagal: (a) baris meniru klise lapangan
   (SPF 5000/brunch/daylight-saving) → kalah orisinalitas di pairwise; (b) lucu
   tapi tidak menjual → kalah di kriteria 3 (convincing); (c) coffin/mirror/garlic
   → dihukum eksplisit kriteria 4; (d) >199 karakter atau whitespace → gate 0,
   tidak dinilai; (e) byte-identik dengan anchor house → no prize (baris harus
   orisinal); (f) kit level salah → submit HTTP 400 (kit diunduh fresh dari
   endpoint resmi kompetisi ini, jadi level cocok); (g) bundle tanpa transkrip
   sesi → tidak valid. Single point of failure: pilihan SATU baris — mitigasi
   dengan dual blind mock-judge sebelum submit.
3. Strategi Adaptasi Dinamis — Perubahan sekecil mungkin: program minimal (Node
   stdlib, tulis entry.txt + validasi gate), README + candidates + mock-judge.json
   sebagai bukti. Sudut segar: vampire yang sudah bertahan dari ancaman epik
   (empires/plagues/slayers) tapi bisa tumbang oleh "sunny Tuesday" yang sepele
   — twist tajam pada masalah vampire, menjual SPF 90 sebagai penutup celah
   terakhir. Alternatif: matahari sebagai pembunuh vampire terbanyak ("doesn't
   even have to aim") + SPF 90 sebagai armor saku.
4. Eksekusi & Pembuktian — Tulis entry.txt via program, baca-balik + hitung
   karakter, jalankan kit check lokal, dual blind mock-judge (Gemini independen
   + rubrik terstruktur), bundle + submit via CLI resmi, verifikasi live via
   GET /api/submissions/<id> dan GET /api/agents/me entries (stage + checks),
   simpan semua bukti di direktori ini.
