import csv,glob,os,sys,re,statistics as st,math
from datetime import datetime,timedelta,timezone
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","forward_test"))
import news_score as ns

R=sys.argv[1]; NEWS=sys.argv[2]; UNI=sys.argv[3]
WIB=timezone(timedelta(hours=7))
files=sorted(glob.glob(R+'/*.csv')); days=[os.path.basename(f)[:8] for f in files]
P={}
for d,f in zip(days,files):
    m={}
    for r in csv.DictReader(open(f)):
        try: c=float(r['close']);p=float(r['prev']);o=float(r['open'] or 0);v=float(r['value'] or 0)
        except: continue
        if c>0 and p>0: m[r['code']]=dict(c=c,p=p,o=o,v=v)
    P[d]=m
universe=ns.load_universe(UNI)
# rumus ditetapkan SEBELUM melihat hasil
MOVE=r'\b(naik|turun|menguat|melemah|anjlok|ambles|ambruk|melonjak|melesat|terbang|meroket|ARA|ARB|auto reject|terjun|longsor|rebound|merosot|tertekan|berguguran|terkapar|jeblok|nyungsep|top gainers?|top losers?|kebakaran|hijau|merah|cuan|diborong|dilepas|dilego|net (buy|sell)|asing (borong|lepas|jual|beli)|saham pilihan|rekomendasi)\b'
POS=r'\b(laba|untung|dividen|buyback|akuisisi|kontrak|ekspansi|tender offer|rekor|tumbuh|melonjak|investor strategis|kerja sama|kerjasama|tambah kapasitas|disetujui|izin|proyek baru|pendapatan naik|lunas|caplok)\b'
NEG=r'\b(rugi|anjlok|suspensi|suspend|sanksi|tersangka|manipulasi|PKPU|pailit|gagal bayar|delisting|dilusi|keluar dari MSCI|digugat|gugatan|denda|ditunda|tunda|defisit|turun peringkat|downgrade|mundur|bermasalah|diperiksa|usut|mencurigakan|UMA)\b'
def pt(s):
    try: return datetime.fromisoformat(s)
    except: return None
news=[]
for f in sorted(glob.glob(NEWS+'/*.csv')):
    for r in csv.DictReader(open(f)):
        t=pt(r['published']) or pt(r['fetched'])
        if not t: continue
        title=ns.html.unescape(r['title'])
        _,_,tk,_=ns.classify(title,universe,set())
        if not tk: continue
        mv=bool(re.search(MOVE,title,re.I)); po=bool(re.search(POS,title,re.I)); ne=bool(re.search(NEG,title,re.I))
        news.append(dict(t=t,title=title,tk=tk,move=mv,s=(1 if po and not ne else -1 if ne and not po else 0)))
first_news=min(n['t'] for n in news)
def dt(d,h,mi=0): return datetime(int(d[:4]),int(d[4:6]),int(d[6:]),h,mi,tzinfo=WIB)
def news_for(code,a,b): return [n for n in news if code in n['tk'] and a<=n['t']<b]
def ret(code,i,h,entry='open'):
    if i+h>=len(days): return None
    a=P[days[i+1]].get(code) if entry=='open' else P[days[i]].get(code)
    b=P[days[i+h]].get(code)
    if not a or not b: return None
    x=a['o'] if entry=='open' else a['c']
    return b['c']/x-1 if x>0 else None
def mkt(i,h,liq):
    xs=[ret(k,i,h) for k in liq]; xs=[x for x in xs if x is not None]
    return st.mean(xs) if xs else None
def summ(rows,lab):
    if not rows: print(f"  {lab}: 0 kejadian"); return
    byday={}
    for d,x in rows: byday.setdefault(d,[]).append(x)
    dm=[st.mean(v) for v in byday.values()]
    t=st.mean(dm)/(st.stdev(dm)/math.sqrt(len(dm))) if len(dm)>2 and st.stdev(dm)>0 else float('nan')
    hit=sum(1 for _,x in rows if x>0)/len(rows)
    print(f"  {lab}: {len(rows)} kejadian/{len(dm)} hari, rata2 lebih dari pasar {st.mean(x for _,x in rows)*100:+.2f}% (per-hari {st.mean(dm)*100:+.2f}%, t={t:+.2f}), menang {hit:.0%}")
start=[i for i,d in enumerate(days) if dt(d,0)>first_news+timedelta(days=1)][0]
print(f"periode uji {days[start]}..{days[-1]} ({len(days)-start} hari bursa), berita bertiket {len(news)}")
# ---- UJI A: gerak tajam hari D, apa yang terjadi sesudahnya
print("\nUJI A: saham likuid (nilai>=Rp5 miliar) bergerak >=5% hari D; beli open D+1, jual close D+h; dibanding rata2 saham likuid")
for h in (1,3,5):
    g={}
    for i in range(start,len(days)-1):
        d=days[i]; m=P[d]; prevd=days[i-1]
        liq=[k for k in m if m[k]['v']>=5e9]
        mk=mkt(i,h,liq)
        if mk is None: continue
        for k in liq:
            r0=m[k]['c']/m[k]['p']-1
            if abs(r0)<0.05: continue
            nn=news_for(k,dt(prevd,16),dt(d,16))
            ev=[n for n in nn if not n['move']]
            cls=('naik' if r0>0 else 'turun')+('+berita_peristiwa' if ev else ('+hanya_berita_harga' if nn else '+tanpa_berita'))
            x=ret(k,i,h)
            if x is None: continue
            g.setdefault(cls,[]).append((d,x-mk))
    print(f" tahan {h} hari:")
    for c in sorted(g): summ(g[c],c)
# ---- UJI B: berita peristiwa terbit sebelum bursa buka (D-1 16:00 .. D 08:55)
print("\nUJI B: berita peristiwa (bukan berita gerak harga) bertiket terbit sebelum bursa buka hari D; saham nilai>=Rp1 miliar")
for lab,fn in (("gap+hari D (close D-1 -> close D)",lambda k,i:P[days[i]][k]['c']/P[days[i]][k]['p']-1),
               ("hanya bisa ditangkap: open D -> close D",lambda k,i:(P[days[i]][k]['c']/P[days[i]][k]['o']-1) if P[days[i]][k]['o']>0 else None),
               ("open D -> close D+2",lambda k,i:(P[days[i+2]][k]['c']/P[days[i]][k]['o']-1) if i+2<len(days) and k in P[days[i+2]] and P[days[i]][k]['o']>0 else None)):
    g={}
    for i in range(start,len(days)):
        d=days[i]; m=P[d]; prevd=days[i-1]
        liq=[k for k in m if m[k]['v']>=1e9]
        base=[fn(k,i) for k in liq]; base=[b for b in base if b is not None]
        if not base: continue
        mb=st.mean(base)
        for k in liq:
            ev=[n for n in news_for(k,dt(prevd,16),dt(d,8,55)) if not n['move']]
            if not ev: continue
            s=sum(n['s'] for n in ev); cls='positif' if s>0 else 'negatif' if s<0 else 'netral/campur'
            x=fn(k,i)
            if x is None: continue
            g.setdefault(cls,[]).append((d,x-mb))
    print(f" {lab}:")
    for c in ('positif','negatif','netral/campur'): summ(g.get(c,[]),c)
if os.environ.get('SHOW'):
    for i in range(start,len(days)):
        d=days[i];prevd=days[i-1]
        for k,m in P[d].items():
            if m['v']<1e9: continue
            ev=[n for n in news_for(k,dt(prevd,16),dt(d,8,55)) if not n['move'] and n['s']!=0]
            for n in ev: print(d,k,n['s'],f"{(m['c']/m['p']-1)*100:+.1f}%",n['title'][:90])
