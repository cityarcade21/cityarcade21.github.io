# 날씬한 체형 cfg 만들기: python3 -I slim.py <cfg_face1.json> <결과 cfg> <단계 1~4>
# 1 날씬 2 아주 날씬 3 가녀린 요정 4 가녀리고 다리 긴 요정. 얼굴 조절값은 그대로 둔다.
import sys,json
src,dst,lv=sys.argv[1],sys.argv[2],int(sys.argv[3])
c=json.load(open(src)); t=c["targets"]
U="macrodetails/universal-female-young-"
for k in [k for k in t if k.startswith(U)]: del t[k]
# (평균체중, 저체중, 저근육저체중, 가슴 배율, 팔다리 둘레 줄임, 팔다리 굵기 줄임, 엉덩이, 어깨 좁힘, 다리 길이)
L={1:(0.4,0.6,0.0,0.75,0.35,0.0,0.12,0.0,0.0),
   2:(0.0,1.0,0.0,0.55,0.6,0.12,0.0,0.15,0.0),
   3:(0.0,0.5,0.5,0.45,0.75,0.22,0.0,0.22,0.0),
   4:(0.0,0.5,0.5,0.45,0.75,0.22,0.0,0.22,0.45)}[lv]
aw,mw,mm,br,circ,thin,butt,sh,leg=L
if aw: t[U+"averagemuscle-averageweight"]=aw
if mw: t[U+"averagemuscle-minweight"]=mw
if mm: t[U+"minmuscle-minweight"]=mm
for k in list(t):
    if k.startswith("breast/"): t[k]=round(t[k]*br,3)
t["torso/measure-hips-circ-incr"]=0.0; t["buttocks/buttocks-volume-incr"]=butt
if lv>=2: t["torso/measure-hips-circ-decr"]=0.15*lv; t["torso/measure-waist-circ-decr"]=0.65
t["arms/measure-upperarm-circ-decr"]=circ; t["legs/measure-thigh-circ-decr"]=circ; t["legs/measure-calf-circ-decr"]=circ*0.8; t["legs/measure-knee-circ-decr"]=circ*0.5
for s in "lr":
    for part in ["arms/%s-upperarm","arms/%s-lowerarm","legs/%s-upperleg","legs/%s-lowerleg"]:
        p=part%s
        t[p+"-fat-decr"]=min(0.6,circ)
        if thin: t[p+"-scale-horiz-decr"]=thin; t[p+"-scale-depth-decr"]=thin
if sh: t["torso/measure-shoulder-dist-decr"]=sh
if lv>=3: t["torso/measure-bust-circ-decr"]=0.25
if leg: t["legs/lowerlegs-height-incr"]=leg; t["legs/upperlegs-height-incr"]=leg*0.6
json.dump(c,open(dst,"w")); print("slim",lv)
