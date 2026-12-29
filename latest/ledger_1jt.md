# Buku simulasi Rp1 juta (LATIHAN, uang bayangan) — data sampai 20261228
- Modal awal Rp1.000.000; nilai sekarang **Rp981.520** (-1.85%); kas Rp870.520
- Posisi terbuka 1, order menunggu 0, transaksi selesai 6 (menang 2)
- Penurunan terdalam sejak mulai: 1.86%
- Aturan: `ledger/RULES.md` (ditulis sebelum pick pertama). Di bawah 20 hari sinyal tanpa klaim apa pun; ini bukan bukti strategi.
- Biaya: 0,7% pulang-pergi (asumsi spec, biaya IPOT sebenarnya belum diverifikasi). Tick harga dan pengisian sebagian diabaikan.
- PERHATIAN: pick dibuat setelah sesi pertama dibuka (nilai dengan catatan): PWON@20261127, AMRT@20261127, PGEO@20261127, KLBF@20261127, PWON@20261203, MAPA@20261203, PWON@20261221, ACES@20261221, INDY@20261221

## Order dan transaksi
| Hari sinyal | Saham | Lot | Limit | Status | Masuk | Keluar | Bersih |
|---|---|---|---|---|---|---|---|
| 20261113 | EXCL | 1 | 1450.03 | tidak_terisi |  |  |  |
| 20261113 | MYOR | 1 | 1481.36 | tahan_habis | 1481.36 | 1520.0 | +1.91% |
| 20261113 | DKFT | 1 | 778.11 | kena_stop | 778.11 | 710.55 | -9.38% |
| 20261113 | ESSA | 2 | 532.82 | tahan_habis | 532.82 | 520.0 | -3.11% |
| 20261127 | PWON | 4 | 307.06 | tidak_terisi |  |  |  |
| 20261127 | AMRT | 1 | 1018.88 | tidak_terisi |  |  |  |
| 20261127 | PGEO | 1 | 858.07 | tahan_habis | 835.0 | 860.0 | +2.29% |
| 20261127 | KLBF | 1 | 807.01 | tahan_habis | 805.0 | 800.0 | -1.32% |
| 20261203 | PWON | 4 | 318.56 | kena_stop | 318.56 | 296.78 | -7.54% |
| 20261203 | MAPA | 2 | 601.99 | tidak_terisi |  |  |  |
| 20261221 | PWON | 4 | 306.9 | tidak_terisi |  |  |  |
| 20261221 | ACES | 3 | 375.31 | terbuka | 375.31 | 370.0 | -2.11% |
| 20261221 | INDY | 1 | 1372.18 | tidak_terisi |  |  |  |

## Pick yang dilewati
- 20261113: ok; ASII (1 lot melebihi batas 15% modal), INKP (1 lot melebihi batas 15% modal), SMGR (1 lot melebihi batas 15% modal), BBCA (1 lot melebihi batas 15% modal), PGEO (slot penuh), PGAS (slot penuh), SGER (slot penuh), SSIA (slot penuh), CDIA (slot penuh), KLBF (slot penuh), LSIP (slot penuh)
- 20261116: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261117: ok; EXCL (slot penuh), SMGR (slot penuh), KLBF (slot penuh), BRIS (slot penuh), INKP (slot penuh), ASII (slot penuh), INDF (slot penuh), MYOR (slot penuh), LSIP (slot penuh), BBRI (slot penuh), MEDC (slot penuh), ESSA (slot penuh), BBNI (slot penuh), PGAS (slot penuh), BMRI (slot penuh)
- 20261118: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261127: ok; BBCA (1 lot melebihi batas 15% modal), INDY (rugi di stop 1 lot melebihi 2% modal), INTP (1 lot melebihi batas 15% modal), UNVR (slot penuh), PANI (slot penuh), ENRG (slot penuh)
- 20261201: ok; PWON (slot penuh), MAPA (slot penuh), AMRT (slot penuh), PGEO (slot penuh), TOWR (slot penuh), ASII (slot penuh), BBNI (slot penuh), BBCA (slot penuh), PTBA (slot penuh), PTRO (slot penuh), INTP (slot penuh), BMRI (slot penuh), INDY (slot penuh), ICBP (slot penuh), ANTM (slot penuh), PGAS (slot penuh), INDF (slot penuh)
- 20261202: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261203: ok; ICBP (slot penuh), AMRT (slot penuh), PGEO (slot penuh), ANTM (slot penuh), ASII (slot penuh), TOWR (slot penuh), TINS (slot penuh), INDF (slot penuh), PTBA (slot penuh), GGRM (slot penuh), BBNI (slot penuh), AALI (slot penuh), AYAM (slot penuh), ESSA (slot penuh), CMRY (slot penuh)
- 20261207: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261208: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261209: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261210: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261211: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261214: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261215: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261217: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261218: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261221: ok; ICBP (1 lot melebihi batas 15% modal), INKP (1 lot melebihi batas 15% modal), AADI (1 lot melebihi batas 15% modal), BBCA (1 lot melebihi batas 15% modal)
- 20261223: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
- 20261228: breadth di bawah 40% (5 sesi atau 1 hari): tidak ada sinyal; 
