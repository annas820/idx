# DRAF (cabang draf/penggerak, ACC Bos 10 Des 2026). Tidak dibaca sistem utama atau buku Rp1 juta.
# Penggerak harian: saham likuid yang naik/turun paling tajam pada hari D, dicocokkan dengan berita bertiket
# yang terbit antara D-1 16:00 dan D 16:00 WIB. Menulis laporan md dan menambah baris ke log CSV (bahan uji).
# Pakai: python3 -I draf/penggerak/penggerak.py data/ringkasan news data/universe.csv [YYYYMMDD]
import csv, glob, html, os, re, sys
from datetime import datetime, timedelta, timezone
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'forward_test'))
import news_score as ns

WIB = timezone(timedelta(hours=7))
MIN_VALUE = 5e9      # nilai transaksi hari D minimal Rp5 miliar
TOP = 10
# Berita yang hanya menggambarkan gerak harga (akibat, bukan sebab). Sama dengan uji_berita.py.
MOVE = (r'\b(naik|turun|menguat|melemah|anjlok|ambles|ambruk|melonjak|melesat|terbang|meroket|ARA|ARB|auto reject|terjun|'
        r'longsor|rebound|merosot|tertekan|berguguran|terkapar|jeblok|nyungsep|top gainers?|top losers?|kebakaran|hijau|merah|'
        r'cuan|diborong|dilepas|dilego|net (buy|sell)|asing (borong|lepas|jual|beli)|saham pilihan|rekomendasi)\b')

def load_day(path):
    m = {}
    for r in csv.DictReader(open(path)):
        try:
            c, p, v = float(r['close']), float(r['prev']), float(r['value'] or 0)
            fb, fs = float(r['foreign_buy'] or 0), float(r['foreign_sell'] or 0)
        except (ValueError, KeyError):
            continue
        if c > 0 and p > 0:
            m[r['code']] = dict(c=c, p=p, v=v, chg=c / p - 1, fnet=(fb - fs) * c)
    return m

def parse(s):
    try:
        return datetime.fromisoformat(s)
    except (TypeError, ValueError):
        return None

def main(argv):
    rdir, ndir, uni = argv[1], argv[2], argv[3]
    days = sorted(os.path.basename(f)[:8] for f in glob.glob(os.path.join(rdir, '*.csv')))
    d = argv[4] if len(argv) > 4 else days[-1]
    if d not in days or days.index(d) == 0:
        sys.exit(f'hari {d} tidak ada atau tidak punya hari sebelumnya')
    prev = days[days.index(d) - 1]
    t0 = datetime(int(prev[:4]), int(prev[4:6]), int(prev[6:]), 16, tzinfo=WIB)
    t1 = datetime(int(d[:4]), int(d[4:6]), int(d[6:]), 16, tzinfo=WIB)
    m = load_day(os.path.join(rdir, d + '.csv'))
    universe = ns.load_universe(uni)
    news = {}
    for f in sorted(glob.glob(os.path.join(ndir, '*.csv'))):
        for r in csv.DictReader(open(f)):
            t = parse(r['published']) or parse(r['fetched'])
            if not t or not (t0 <= t < t1):
                continue
            title = html.unescape(r['title'])
            _, _, tk, _ = ns.classify(title, universe, set())
            for k in tk:
                news.setdefault(k, []).append((t, r['source'], title, r['link'], bool(re.search(MOVE, title, re.I))))
    liq = [k for k in m if m[k]['v'] >= MIN_VALUE]
    srt = sorted(liq, key=lambda k: m[k]['chg'])
    picks = [('naik', k) for k in srt[::-1][:TOP]] + [('turun', k) for k in srt[:TOP]]
    out = [f'# Penggerak {d} (DRAF, latihan)', '',
           f'Saham dengan nilai transaksi >= Rp{MIN_VALUE/1e9:.0f} miliar ({len(liq)} saham). Berita bertiket terbit '
           f'{t0:%d/%m %H:%M}–{t1:%d/%m %H:%M} WIB. "peristiwa" = berita kejadian; "harga" = berita yang hanya '
           'menggambarkan gerak harga (akibat, bukan sebab). Penyebab di sini dicocokkan otomatis, belum diverifikasi; '
           'tanpa berita belum berarti tanpa sebab (arsip hanya 6 media lokal).', '']
    log_rows = []
    for side, k in picks:
        x = m[k]; nn = sorted(news.get(k, []))
        ev = [n for n in nn if not n[4]]
        tag = 'peristiwa' if ev else ('hanya berita harga' if nn else 'tanpa berita')
        out.append(f'- **{k}** {x["chg"]*100:+.1f}% (close {x["c"]:.0f}, nilai Rp{x["v"]/1e9:.0f} miliar, '
                   f'asing net ~Rp{x["fnet"]/1e9:+.1f} miliar): {tag}')
        for t, src, title, link, mv in nn[:3]:
            out.append(f'  - {t:%d/%m %H:%M} {src}{" [harga]" if mv else ""}: {title} <{link}>')
        log_rows.append(dict(date=d, side=side, code=k, chg=round(x['chg'], 4), value=round(x['v']), close=x['c'],
                             fnet=round(x['fnet']), n_event=len(ev), n_price=len(nn) - len(ev),
                             first_event=(ev[0][0].isoformat() if ev else ''), titles=' | '.join(n[2] for n in ev[:3])))
    os.makedirs(os.path.join(HERE, 'harian'), exist_ok=True)
    open(os.path.join(HERE, 'harian', f'{d}.md'), 'w').write('\n'.join(out) + '\n')
    logp = os.path.join(HERE, 'log.csv')
    old = [r for r in csv.DictReader(open(logp))] if os.path.exists(logp) else []
    old = [r for r in old if r['date'] != d]          # jalankan ulang hari yang sama = ganti, bukan dobel
    rows = sorted(old + log_rows, key=lambda r: (r['date'], r['side'], r['code']))
    with open(logp, 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(log_rows[0].keys()))
        w.writeheader(); w.writerows(rows)
    print('\n'.join(out))

if __name__ == '__main__':
    main(sys.argv)
