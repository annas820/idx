# STATUS — kondisi terakhir (Rabu 2026-12-09, ~09:40 WIB) (DRAF)
Baca setelah START.md. Perbarui tiap ada perubahan besar. `latest/health.md` memperingatkan bila file ini lebih tua dari 3 hari.

## Yang berjalan
- Arsip berita per jam (`news/`, `news/digest.md`) jalan, dengan saringan deterministik (`forward_test/news_score.py`, ada tes). 6 dari 7 sumber hidup (`bisnis_market` mati). Job tetap melapor sukses walau sumber mati; jumlahnya tampil di `latest/health.md`.
- Robot harian (`daily.yml`, jadwal 17:30 WIB hari kerja): harga, kalender, berita jalan, tetapi sering telat sampai dini hari. Arus asing resmi dan daftar indeks tidak ada (idx.co.id memblokir jaringan cloud).
- Bila robot jalan lewat tengah malam WIB, `health.md` menulis "data harga basi" walau itu penutupan terakhir. Belum diperbaiki.
- Data broker IPOT mati: data terakhir 9 Nov (sebelumnya putus-sambung, HTTP 502 dari server GitHub). Pesan "no session with trades" menyesatkan, dugaan 502 yang tertelan. Lihat `diag/`.
- Forward Test v1.0 (BEKU): 6 hari sinyal (2–9 Nov), 0 sinyal karena breadth MA50 di bawah 40%. Sejak itu tidak ada hari sinyal baru karena data broker mati.
- Jalur manual: Bos mengunggah `Ringkasan Saham-YYYYMMDD.xlsx` ke `manual/` tiap sore. `ringkasan_ingest.py` -> `data/ringkasan/`, `ft11_signal.py` -> `signals_v11/`. v1.1 masih DRAF (`FT11_SPEC.md`) sampai Bos menulis "kunci v1.1"; hasilnya hanya latihan.
- Penilai hasil (baru, 12 Nov): `forward_test/ft_eval.py` memutar ulang rencana v1.1 dan kontrolnya, tulis `latest/eval_v11.md`. Stop/target dari harga isi. Hanya melaporkan, di bawah 20 hari sinyal tanpa klaim.
- Gerbang kesehatan (`forward_test/health.py`): `latest/health.md|json`, termasuk sumber berita hidup dan umur STATUS.md.
- Hari susulan v1.1 (8 Des, hanya penilaian): `latest/eval_v11_susulan.md`.
- Buku mekanis Rp1 juta: `latest/ledger_1jt.md`. Buku "pilihan Clo" (8 Des, DRAF): `latest/ledger_clo.md`.
- Pengerasan: installer terkunci v0.8.1, checkout dikunci ke SHA, batas waktu tiap job, push diulang bila bentrok.

## Tidak mengganggu briefing
- Workflow `ownership data`: sempat gagal sejak 2 Nov, run terakhir sukses. Rancangannya: cermin daftar KSEI >1% butuh runner sendiri (idx.co.id memblokir cloud) dan sengaja gagal bila data >45 hari.
- `ft_signal.py` ditulis ulang tiap hari dari teks di dalam `daily.yml` (isi identik). Mengedit file di repo tidak ada gunanya; sumber aslinya di `daily.yml`.

## Jalur yang sudah dicoba dan DITUTUP
- Kurir skrip dari komputer lokal ke idx.co.id: 403 (Cloudflare).
- Sectors.app API: berbayar.
- daily v4 (retry + cron cadangan): ditarik atas permintaan Bos.

## Keputusan yang menunggu Bos
1. "Kunci v1.1" (saran Clo: tunggu penilai punya beberapa hari sinyal yang bisa dinilai).
2. Batas rugi harian dan mingguan belum ditetapkan (usulan awal: risiko 0,5% per transaksi, ~1,5% harian, ~3% mingguan). Kerangka risiko belum lengkap.
3. `forward_test/watchlist.txt` (AADI, INCO, INDF, ASII) hanya memberi bonus skor pada berita; bukan daftar kandidat harian. Ganti dengan saham yang Bos pegang atau pantau.
4. Bot Telegram: belum diputuskan.
5. Buku simulasi tetap di repo publik ini atau dipindah ke repo privat (ditanyakan 18 Nov, belum diputuskan).

## Belum terpecahkan
- IPOT 502 dan blokir idx.co.id dari server GitHub. `bisnis_market` belum ada perbaikan yang teruji.

## Catatan
- Backtest lama: tidak ada strategi stabil positif; sinyal broker tidak bisa diuji ke belakang. Katakan ini bila relevan.
