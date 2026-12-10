# draf/penggerak — belajar dari data harian + berita (DRAF)

ACC Bos 10 Des 2026. Cabang terpisah: tidak mengubah sistem utama, Forward Test, atau kedua buku Rp1 juta.

- `penggerak.py` — dijalankan tiap "pagi clo" setelah unggahan diproses: penggerak hari terakhir + berita yang cocok,
  tulis `harian/<tanggal>.md` dan tambah ke `log.csv` (bahan uji).
- `HIPOTESIS.md` — pola yang dikunci sebelum diuji di data baru. Baca dulu sebelum menilai apa pun.
- `uji_berita.py` (+ `robust.py`) — uji berita vs gerak harga. `uji_asing.py` — uji arah aliran asing.

Jalankan dari akar repo, contoh:
```
python3 -I draf/penggerak/penggerak.py data/ringkasan news data/universe.csv
python3 -I draf/penggerak/uji_berita.py data/ringkasan news data/universe.csv
```
Batas pencocokan otomatis (terlihat pada uji 9 Des): saham IPO baru belum ada di `data/universe.csv` (BUAT tidak
tercocok); berita yang terbit lebih dari sehari sebelumnya tidak terbaca (BRMS–MSCI 7 Des, PACK–RUPSLB 7 Des);
kecocokan nama induk bisa menyesatkan (ADRO ↔ berita dividen AADI). Karena itu Clo tetap memeriksa penyebab
dengan pencarian web dan memberi label keyakinan; kolom berita di `log.csv` hanya hasil mesin.

Semua hasil latihan. Di bawah 20 hari sinyal baru tidak ada klaim.
