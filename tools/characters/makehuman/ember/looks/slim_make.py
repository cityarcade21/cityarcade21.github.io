import json,sys,copy
src,out=sys.argv[1],sys.argv[2]
B=json.load(open(src))
def make(w,mm=0.0,extra={}):
    c=copy.deepcopy(B);t=c['targets']
    for k in list(t):
        if k.startswith('macrodetails/universal-') or k.startswith('macrodetails/height/') or k.startswith('macrodetails/proportions/') or k.startswith('breast/'): del t[k]
    am=1-mm
    for mus,mw in (('averagemuscle',am),('minmuscle',mm)):
        if mw<=0: continue
        for wt,ww in (('averageweight',1-w),('minweight',w)):
            if ww<=0: continue
            t[f'macrodetails/universal-female-young-{mus}-{wt}']=round(mw*ww,4)
            t[f'macrodetails/height/female-young-{mus}-{wt}-maxheight']=round(0.2*mw*ww,4)
            t[f'macrodetails/proportions/female-young-{mus}-{wt}-idealproportions']=round(mw*ww,4)
    for wt,ww in (('averageweight',1-w),('minweight',w)):   # 가슴 크기는 그대로(무게 비율만 나눔)
        if ww<=0: continue
        t[f'breast/female-young-averagemuscle-{wt}-maxcup-averagefirmness']=round(0.36*ww,4)
        t[f'breast/female-young-averagemuscle-{wt}-maxcup-maxfirmness']=round(0.135*ww,4)
    for k,v in extra.items():
        if v==0: t.pop(k,None)
        else: t[k]=v
    return c
LIMB={}
for s in 'lr':
    LIMB.update({f'arms/{s}-upperarm-fat-decr':1.0,f'arms/{s}-lowerarm-fat-decr':0.8,f'arms/{s}-upperarm-scale-horiz-decr':0.3,
                 f'legs/{s}-upperleg-fat-decr':0.8,f'legs/{s}-lowerleg-fat-decr':0.6,f'legs/{s}-upperleg-scale-horiz-decr':0.25})
THIN=dict(LIMB,**{'torso/torso-scale-horiz-decr':0.45,'torso/torso-scale-depth-decr':0.35,'torso/measure-waist-circ-decr':0.9,
      'torso/measure-hips-circ-incr':0,'torso/measure-hips-circ-decr':0.3,'stomach/stomach-tone-decr':0,'neck/neck-scale-horiz-decr':0.45})
THIN2=dict(THIN,**{'torso/torso-scale-horiz-decr':0.7,'torso/torso-scale-depth-decr':0.5,'torso/measure-hips-circ-decr':0.6,'hip/hip-scale-horiz-decr':0.3})
for s_ in 'lr': THIN2.update({f'arms/{s_}-upperarm-scale-horiz-decr':0.5,f'legs/{s_}-upperleg-scale-horiz-decr':0.45,f'legs/{s_}-lowerleg-scale-horiz-decr':0.3})
V={1:make(1.0),2:make(1.0,0,THIN),3:make(1.0,0.6,THIN),4:make(1.0,0.6,THIN),5:make(1.0,0.8,THIN2)}
for i,c in V.items(): json.dump(c,open(f'{out}/body{i}.json','w'),indent=1)
