
import json,sys
rows=json.load(open(sys.argv[1]));SH=[0,90,180,270,345,435,510,600,690,765,900];cuts=set(SH)|{s+1 for s in SH}
agg={}
for i,r in enumerate(rows):
    if i in cuts:continue
    for k,v in r.items():
        a=agg.setdefault(k,[0,0,0,[]]);a[0]=max(a[0],v);a[1]+=v;a[2]+=1
        if v>12:a[3].append((i,v))
for k in sorted(agg):
    a=agg[k];print(f'{k:16s} max {a[0]:6.1f}  mean {a[1]/a[2]:5.2f}  jumps>12deg: {len(a[3])}  {a[3][:6]}')
