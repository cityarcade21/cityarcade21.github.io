# 눈썹 안쪽 올리기(2026-12-15 댄스게임8 "세리나 다 화난 표정으로 보임"): 게임 모델 brows 면의 안쪽 끝(코 쪽)을 올려 눈썹 기울기를 누그러뜨림.
# 바깥 끝(|x|>=X1)은 그대로, 안쪽(|x|<=X0)은 K만큼, 사이는 부드럽게.  python3 -I brow_lift.py <in.json> <out.json> K [X0=.12] [X1=.36]
import json,sys
fi,fo,K=sys.argv[1],sys.argv[2],float(sys.argv[3]);X0=float(sys.argv[4]) if len(sys.argv)>4 else .12;X1=float(sys.argv[5]) if len(sys.argv)>5 else .36
d=json.load(open(fi))
for m in d['meshes']:
  if m['name']!='brows':continue
  for p in m['pos']:
    t=min(1,max(0,(X1-abs(p[0]))/(X1-X0)));t=t*t*(3-2*t);p[1]+=K*t
json.dump(d,open(fo,'w'),separators=(',',':'))
