# Hipotesis yang dikunci (DRAF, cabang draf/penggerak)

Dikunci **10 Des 2026, sebelum bursa buka**, dengan ACC Bos. Aturan di bawah TIDAK BOLEH diubah setelah melihat data baru.
Perubahan hanya lewat hipotesis baru (H2, H3, ...) dengan tanggal kunci sendiri. Bukan sinyal, bukan bagian dari buku Rp1 juta.

## H1 — Jangan kejar saham yang sudah lari
- **Kejadian:** hari D, saham dengan nilai transaksi >= Rp5 miliar, penutupan naik >= 5% dari harga sebelumnya
  (data `data/ringkasan/`, unggahan Ringkasan Saham Bos).
- **Ukuran:** beli di harga pembukaan D+1, jual di penutupan D+1 dan D+3. Dibandingkan rata-rata semua saham
  dengan nilai >= Rp5 miliar pada hari D, diukur dengan cara yang sama.
- **Prediksi:** rata-rata per hari sinyal (hari = unit independen) NEGATIF dibanding pasar, pada D+1 dan D+3.
- **Ditemukan di:** 26 Okt – 9 Des 2026 (32 hari): D+1 −1,72% vs pasar per hari (t −5,5), D+3 −2,48% (t −5,3),
  menang mentah 26–29%. Varian tanpa berita (sebagian besar kejadian) konsisten di kedua paruh dan semua kelompok
  harga (`robust.py`). Pasar sedang lemah (breadth rendah) di seluruh periode.
- **Uji sebenarnya:** hanya data **mulai 10 Des 2026**. Dinilai setelah >= 20 hari sinyal baru.
  Lolos bila rata-rata per hari negatif pada D+1 dan D+3 DAN minimal 60% hari sinyal negatif. Kalau tidak, H1 gugur
  dan dilaporkan apa adanya.
- **Kegunaan bila lolos:** penyaring larangan (jangan beli), bukan sinyal beli. Pemakaian di buku mana pun butuh ACC Bos.

## Pengamatan yang BELUM jadi hipotesis (terlalu sedikit data)
- Naik >= 5% dengan berita peristiwa tampak tidak ambruk seperti yang tanpa berita (31 kejadian).
- Berita positif sebelum bursa buka: +1,38% vs pasar dalam 2 hari (open D → close D+2), t +1,85, 86 kejadian.
- Berita negatif sebelum bursa buka: 10 kejadian.
Akan diuji ulang sekitar 20 hari bursa lagi dengan `uji_berita.py`, dan baru dikunci sebagai hipotesis bila layak.

## Yang sudah gugur
- Arah aliran asing per saham (1 dan 5 hari) untuk return 1–10 hari: tidak beda dari acak di 16 variasi
  (`uji_asing.py`, data 14 Okt – 9 Des). Sejalan dengan Richards 2005 (JFQA) dan Agarwal dkk. 2009 (JFM).
