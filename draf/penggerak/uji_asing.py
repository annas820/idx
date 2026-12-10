import csv,glob,os,sys,math,random,statistics as st
from collections import defaultdict
D=sys.argv[1]
files=sorted(glob.glob(os.path.join(D,'*.csv')))
days=[os.path.basename(f)[:8] for f in files]
data={}
for d,f in zip(days,files):
    m={}
    for r in csv.DictReader(open(f)):
        try:
            c=float(r['close']);o=float(r['open'] or 0);v=float(r['value'] or 0)
            fb=float(r['foreign_buy'] or 0);fs=float(r['foreign_sell'] or 0);p=float(r['prev'] or 0)
        except: continue
        if c<=0 or p<=0: continue
        m[r['code']]=dict(c=c,o=o if o>0 else p,v=v,net=(fb-fs)*c,p=p)
    data[d]=m
def spearman(x,y):
    n=len(x)
    if n<10: return None
    rx={i:r for r,i in enumerate(sorted(range(n),key=lambda i:x[i]))}
    ry={i:r for r,i in enumerate(sorted(range(n),key=lambda i:y[i]))}
    mx=(n-1)/2
    num=sum((rx[i]-mx)*(ry[i]-mx) for i in range(n)); den=sum((rx[i]-mx)**2 for i in range(n))
    return num/den
def tstat(a):
    if len(a)<3: return float('nan')
    return st.mean(a)/(st.stdev(a)/math.sqrt(len(a))) if st.stdev(a)>0 else float('nan')
TOPN=int(os.environ.get('TOPN',100)); LB=int(os.environ.get('LB',1))
def run(H, lo=0, hi=None):
    hi=hi or len(days)
    ics=[];spread=[];topx=[];botx=[];same=[];follow=[]
    for i in range(max(lo,LB-1),hi):
        if i+H>=len(days): break
        d=days[i]; m=data[d]
        uni=sorted(m,key=lambda k:-m[k]['v'])[:TOPN]
        # signal: foreign net over last LB days / value over LB days
        sig={}
        for k in uni:
            n=0;v=0;ok=True
            for j in range(i-LB+1,i+1):
                x=data[days[j]].get(k)
                if not x: ok=False;break
                n+=x['net'];v+=x['v']
            if ok and v>0: sig[k]=n/v
        # forward: enter open t+1, exit close t+H
        fwd={}
        for k in sig:
            a=data[days[i+1]].get(k); b=data[days[i+H]].get(k)
            if a and b and a['o']>0: fwd[k]=b['c']/a['o']-1
        ks=[k for k in sig if k in fwd]
        if len(ks)<30: continue
        x=[sig[k] for k in ks]; y=[fwd[k] for k in ks]
        ics.append(spearman(x,y))
        q=len(ks)//5; srt=sorted(ks,key=lambda k:sig[k])
        mean_all=st.mean(y)
        t=st.mean(fwd[k] for k in srt[-q:])-mean_all; b=st.mean(fwd[k] for k in srt[:q])-mean_all
        topx.append(t);botx.append(b);spread.append(t-b)
        # same day: signal vs return same day (prev->close)
        sd=[m[k]['c']/m[k]['p']-1 for k in ks]; same.append(spearman(x,sd))
        # follow: today's flow vs yesterday's return
        if i>0:
            pr=[];xx=[]
            for k in ks:
                z=data[days[i-1]].get(k)
                if z: pr.append(z['c']/z['p']-1); xx.append(sig[k])
            if len(pr)>=30: follow.append(spearman(xx,pr))
    return dict(n=len(ics),ic=st.mean(ics),ic_t=tstat(ics),top=st.mean(topx)*100,top_t=tstat(topx),bot=st.mean(botx)*100,spread=st.mean(spread)*100,sp_t=tstat(spread),hit=sum(1 for s in spread if s>0)/len(spread),same=st.mean(same),follow=st.mean(follow) if follow else float('nan'))
print(f"hari data {days[0]}..{days[-1]} ({len(days)}), universe top{TOPN} nilai, lookback {LB} hari")
for H in (1,3,5,10):
    r=run(H)
    print(f"H={H:2d} n={r['n']:2d} IC={r['ic']:+.3f}(t={r['ic_t']:+.2f}) top-kuintil vs rata2={r['top']:+.2f}%(t={r['top_t']:+.2f}) bawah={r['bot']:+.2f}% spread={r['spread']:+.2f}%(t={r['sp_t']:+.2f}) hit={r['hit']:.0%} | hari-sama IC={r['same']:+.3f} ikuti-return-kemarin IC={r['follow']:+.3f}")
half=len(days)//2
for nm,lo,hi in (('paruh1',0,half),('paruh2',half,len(days))):
    r=run(3,lo,hi); print(f"{nm} H=3 n={r['n']} IC={r['ic']:+.3f}(t={r['ic_t']:+.2f}) spread={r['spread']:+.2f}% top={r['top']:+.2f}%")
