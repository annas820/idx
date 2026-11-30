# Buku simulasi Rp1 juta (LATIHAN, uang bayangan) — data sampai 20261127
- Modal awal Rp1.000.000; nilai sekarang **Rp992.236** (-0.78%); kas Rp992.236
- Posisi terbuka 0, order menunggu 4, transaksi selesai 3 (menang 1)
- Penurunan terdalam sejak mulai: 1.86%
- Aturan: `ledger/RULES.md` (ditulis sebelum pick pertama). Di bawah 20 hari sinyal tanpa klaim apa pun; ini bukan bukti strategi.
- Biaya: 0,7% pulang-pergi (asumsi spec, biaya IPOT sebenarnya belum diverifikasi). Tick harga dan pengisian sebagian diabaikan.
- PERHATIAN: pick dibuat setelah sesi pertama dibuka (nilai dengan catatan): PWON@20261127, AMRT@20261127, PGEO@20261127, KLBF@20261127

## Order dan transaksi
| Hari sinyal | Saham | Lot | Limit | Status | Masuk | Keluar | Bersih |
|---|---|---|---|---|---|---|---|
| 20261113 | EXCL | 1 | 1450.03 | tidak_terisi |  |  |  |
| 20261113 | MYOR | 1 | 1481.36 | tahan_habis | 1481.36 | 1520.0 | +1.91% |
| 20261113 | DKFT | 1 | 778.11 | kena_stop | 778.11 | 710.55 | -9.38% |
| 20261113 | ESSA | 2 | 532.82 | tahan_habis | 532.82 | 520.0 | -3.11% |
| 20261127 | PWON | 4 | 307.06 | belum_ada_data |  |  |  |
| 20261127 | AMRT | 1 | 1018.88 | belum_ada_data |  |  |  |
| 20261127 | PGEO | 1 | 858.07 | belum_ada_data |  |  |  |
| 20261127 | KLBF | 1 | 807.01 | belum_ada_data |  |  |  |

## Pick yang dilewati
- 20261113: ok; ASII (1 lot melebihi batas 15% modal), INKP (1 lot melebihi batas 15% modal), SMGR (1 lot melebihi batas 15% modal), BBCA (1 lot melebihi batas 15% modal), PGEO (slot penuh), PGAS (slot penuh), SGER (slot penuh), SSIA (slot penuh), CDIA (slot penuh), KLBF (slot penuh), LSIP (slot penuh)
- 20261116: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261117: ok; EXCL (slot penuh), SMGR (slot penuh), KLBF (slot penuh), BRIS (slot penuh), INKP (slot penuh), ASII (slot penuh), INDF (slot penuh), MYOR (slot penuh), LSIP (slot penuh), BBRI (slot penuh), MEDC (slot penuh), ESSA (slot penuh), BBNI (slot penuh), PGAS (slot penuh), BMRI (slot penuh)
- 20261118: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261127: ok; BBCA (1 lot melebihi batas 15% modal), INDY (rugi di stop 1 lot melebihi 2% modal), INTP (1 lot melebihi batas 15% modal), UNVR (slot penuh), PANI (slot penuh), ENRG (slot penuh)
