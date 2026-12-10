import sys,os,statistics as st,math
sys.argv=[sys.argv[0]]+sys.argv[1:4]
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import uji_berita as u
days=u.days;P=u.P
def collect(h,minv=5e9,thr=0.05,lo=None,hi=None,pmin=0,pmax=1e9,newsfilter=True):
    rows=[]
    for i in range(u.start,len(days)-1):
        d=days[i];m=P[d];prevd=days[i-1]
        if lo and d<lo: continue
        if hi and d>hi: continue
        liq=[k for k in m if m[k]['v']>=minv]
        mk=u.mkt(i,h,liq)
        if mk is None: continue
        for k in liq:
            r0=m[k]['c']/m[k]['p']-1
            if r0<thr or not(pmin<=m[k]['c']<pmax): continue
            if newsfilter and u.news_for(k,u.dt(prevd,16),u.dt(d,16)): continue
            x=u.ret(k,i,h)
            if x is None: continue
            rows.append((d,x,x-mk,r0))
    return rows
def rep(lab,rows):
    if not rows: print(lab,'0');return
    by={}
    for d,x,e,_ in rows: by.setdefault(d,[]).append(e)
    dm=[st.mean(v) for v in by.values()]
    t=st.mean(dm)/(st.stdev(dm)/math.sqrt(len(dm))) if len(dm)>2 else float('nan')
    neg_days=sum(1 for v in dm if v<0)
    print(f"{lab:42s} n={len(rows):3d} hari={len(dm):2d} mentah={st.mean(r[1] for r in rows)*100:+.2f}% median={st.median(r[1] for r in rows)*100:+.2f}% vs pasar={st.mean(dm)*100:+.2f}% t={t:+.2f} hari-negatif={neg_days}/{len(dm)} menang(mentah)={sum(1 for r in rows if r[1]>0)/len(rows):.0%}")
mid=days[u.start+(len(days)-u.start)//2]
for h in (1,3):
    print(f"--- naik>=5% tanpa berita, tahan {h} hari (beli open besok)")
    rep('semua',collect(h))
    rep(f'paruh 1 (<{mid})',collect(h,hi=mid)); rep('paruh 2',collect(h,lo=mid))
    rep('harga < Rp200',collect(h,pmax=200)); rep('harga Rp200-1000',collect(h,pmin=200,pmax=1000)); rep('harga >= Rp1000',collect(h,pmin=1000))
    rep('nilai >= Rp20 miliar',collect(h,minv=20e9))
    rep('naik >=10%',collect(h,thr=0.10)); rep('naik 5-10%',[r for r in collect(h) if r[3]<0.10])
    rep('naik>=5% DENGAN atau tanpa berita',collect(h,newsfilter=False))
