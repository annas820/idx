# Buku kedua "pilihan Clo" Rp1 juta — ATURAN (ditulis 2026-12-08, SEBELUM pick pertama; jangan diubah)

Uang bayangan. Ini buku DISKRESI: Clo memilih saham memakai penilaian. Terpisah total dari buku mekanis (`ledger/`), yang tidak
berubah. Disetujui Bos 8 Des. Pelaksana dan penjaga aturan: `forward_test/ledger_clo.py`.

## Yang diuji
Apakah pilihan Clo (berita + harga + arus asing) lebih baik daripada pilihan mekanis. Hanya PEMILIHAN SAHAM yang berbeda.

## Sama dengan buku mekanis (Clo tidak boleh mengubah per saham)
- Limit beli close − 0,5×ATR(14), berlaku 3 sesi; stop 2 ATR; target 4 ATR dari harga isi; maks tahan 10 sesi; biaya 0,7%.
- Maks 15% modal per saham, rugi di stop maks 2%, maks 4 slot. Tidak ada jual cepat karena firasat.
- Gerbang breadth sama (aturan keras START.md): bila tertutup, tidak ada order. Berita bagus tidak membukanya.

## Aturan pilih
- Hanya dari 100 saham teramai 5 sesi (universe v1.1). Boleh nol pick; tidak ada kewajiban membeli.
- Tiap order wajib: alasan tertulis dan minimal satu tautan sumber. Sumber grup/media sosial tidak boleh jadi dasar.
- Pick ditulis sekali, untuk hari data terakhir, SEBELUM bursa berikutnya buka. Terlambat = ditolak program.
- Hari yang terlewat tidak diisi mundur.

## Cara menilai
- Dibandingkan dengan buku mekanis memakai perubahan nilai sejak penutupan 8 Des 2026.
- Di bawah 20 hari bersinyal (hari ada order) tidak ada klaim apa pun. Pilihan Clo tidak bisa diulang persis oleh orang lain,
  jadi bukti dari buku ini lebih lemah daripada uji mekanis.
