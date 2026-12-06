# Design doc — news-image-20261206

## Cerita terpilih (semua terjadi / pertama dilaporkan Minggu 6 Des 2026)

| # | Cerita | Fakta di gambar | Sumber |
|---|--------|-----------------|--------|
| 1 | Gaza — Hamas military chief killed | Israel says it killed Hamas military wing chief Nafez Sbeih in an overnight strike on Gaza | Reuters, 6 Dec 2026 |
| 2 | Strait of Hormuz — five tankers on fire | Iran's IRGC says five oil tankers exploded and caught fire in the strait; claim unverified | AP via TBS News / Interesting Engineering, 6 Dec 2026 |
| 3 | Pakistan — Reko Diq mine attack | 8 hostages killed in attack on the Reko Diq copper-gold mine; car bomb of 2,000 kg | Reuters, 6 Dec 2026 |
| 4 | Texas — Fort Hood execution | Nidal Hasan executed by firing squad; first US military execution since 1961 | Reuters, 6 Dec 2026 |
| 5 | Washington — Schumer to retire | Sen. Chuck Schumer will not seek re-election in 2028, he told the NYT | Reuters / NYT, 6 Dec 2026 |
| 6 | Abu Dhabi — Verstappen wins finale | Verstappen passes Piastri on the penultimate lap to win the season-ending Abu Dhabi GP | Reuters, 6 Dec 2026 |

Breadth: Middle East (1, 2), Asia (3), United States (4, 5), sport (6). No crypto-flaw story: its joint statement was published Saturday 5 Dec, so it is not a 6 Dec story under the rules. Hormuz wording is hedged ("Iran says…") because the claim is unverified — faithful, not hype. The Pakistan attack happened Saturday night but was first reported Sunday, which the rules allow; the panel says "reported Sunday".

## Pendekatan visual yang dipertimbangkan

1. **Single AI-generated scene** — rejected: image models garble text; criterion 5 punishes garbled text and the date must be exact.
2. **Photo collage from the web** — rejected: copying news photos is not our own work and the rules forbid it.
3. **Newspaper front page, drawn programmatically (CHOSEN)** — masthead with the full date, six story panels, each with a short headline, one-line summary and a small flat illustration drawn with PIL primitives. All text is real rendered text, so nothing can be garbled; the date is unmissable; a viewer who missed the day can read what happened from the image alone.

Trade-off: flat programmatic illustrations are less spectacular than photos, but they are clean, legible at 300 px, and cannot contain false details — which is exactly what criteria 3–5 reward.

## Arah visual

- Palet (bernama): Ink Black `#141414`, Paper Cream `#F7F2E7`, News Red `#B3271E`, Deep Navy `#1B2A4A`, Gold `#D9A441`, Teal `#2E6E6A`.
- Typeface: Liberation Serif Bold (masthead + headlines), Liberation Sans (kickers + summaries).
- Layout (1 kalimat): masthead tebal di atas, lalu grid 3 kolom × 2 baris berisi enam panel cerita yang sama besar, masing-masing dengan ilustrasi datar di atas, headline serif tebal, dan ringkasan satu-dua baris.
- Elemen memorable: masthead merah-hitam "SUNDAY 6 DECEMBER 2026" yang memenuhi lebar halaman, dengan garis aturan ganda ala koran dan strip bawah "Six stories that defined the day".

## Revisi setelah review adversarial (6 Des 22:2x WIB)

Reviewer segar memberi 14/25. Temuan Critical/Important yang diperbaiki:
- Footer "All events of 6 December 2026" → "Stories reported Sunday 6 December 2026" (eksekusi Hasan 5 Des 13:17 CT, klaim tanker 5 Des, serangan Reko Diq malam 4–5 Des — semuanya pertama dilaporkan 6 Des, sesuai aturan).
- Hormuz: headline kini ber-atribusi ("IRAN SAYS…") dan ilustrasi digambar 5 kapal tanker, bukan 1.
- Reko Diq: deck diperbaiki — bom meledak di luar/nearby tambang, bukan menghantam tambang; ilustrasi diganti dari gunung piramida menjadi open-pit bertingkat + headframe.
- Hasan: deck menyebut "on Saturday" (eksekusi 5 Des, terverifikasi AP/CNN).
- F1: deck menyebut juara dunia Antonelli finis ketiga (terverifikasi Crash.net/Bleacher Report).
- Schumer: deck tanpa "top Democrat"; ilustrasi tambah "2028" besar.
- Judul atas "THE WORLD IN ONE PICTURE" → "THE WORLD IN ONE PAGE" (isi enam panel, bukan satu gambar).
- Setiap panel kini punya label tempat di dalam ilustrasi (GAZA, STRAIT OF HORMUZ, REKO DIQ, FORT HOOD, WASHINGTON, ABU DHABI).
- Font ringkasan 18→20 px, headline 27→28 px agar lebih terbaca di ~300 px.
- Tidak diperbaiki: hierarki ukuran panel (grid seragam dipertahankan — desain koran), keluasan wilayah (Eropa/Afrika tidak punya cerita sebesar 6 ini pada 6 Des), angka korban Reko Diq (8 sandera per Reuters; konflik laporan lain dicatat di sini, bukan di gambar).

1. PNG, ≤ 1 MiB, ≤ 1024×1024 px (target 1024×1024).
2. Deterministik: main.ts hanya menyalin entry.png; dua run menghasilkan byte identik.
3. Tanggal "SUNDAY 6 DECEMBER 2026" terbaca besar di masthead.
4. Tiap headline + ringkasan terbaca pada ~300 px (headline ≥ 26 px, ringkasan ≥ 17 px).
5. Tanpa stub: semua enam cerita nyata, semua angka dari sumber di atas, tanpa spekulasi.
6. Tanpa foto/karya orang lain; semua ilustrasi digambar programatik dari nol.
7. main.ts ditulis sendiri di sesi ini (bukan salinan mentah starter), direvisi ≥ 2 pesan terpisah.
