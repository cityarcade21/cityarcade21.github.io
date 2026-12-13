# 게임 옷 조각에서 그림판 좌우 끝(u 0↔1)이 맞닿는 이음매를 가로지르는 면을 고침(2026-12-13 세리나비키니5: 오프숄더 니트 등 가운데 무늬 없는 얼룩)
#  원인: 면 수를 줄일 때 u≈0 점과 u≈1 점이 한 삼각형으로 묶여, 그 면에 그림 전체가 눌려 들어가 뭉개진 얼룩으로 보임
#  고침: 적은 쪽 점을 새로 만들어(자리·무게·법선 그대로) u를 ±1 옮김(1.016, -0.016처럼 그림판 밖 → 조각에 wrapU:1을 적어 그림을 가로로 되풀이하게 함. dance.js가 읽음. 되풀이 안 하는 화면에서는 끝 색으로 보임) → 무늬가 이음매를 넘어 이어짐. 그림이 0~1 전체를 쓰는 옷에만(칸 나눈 그림은 game_uv_wrap_fix.py)
# python3 game_uv_wrap_split.py <chars/kay/outfits/옷.json> <조각>
import json,sys,numpy as np
src,name=sys.argv[1:3];M=json.load(open(src));m=[x for x in M['meshes'] if x['name']==name][0]
U=np.array(m['uv'],float);I=np.array(m['idx']).reshape(-1,3);n=len(m['pos']);per=len(m['skinIndex'])//n;c=0;made={}
for f in range(len(I)):
  u,v=U[I[f],0],U[I[f],1];lo=u<.2;hi=u>.8
  if not((lo|hi).all() and lo.any() and hi.any() and np.ptp(v)<.2):continue
  e=1. if hi.sum()>=2 else 0.;mn=lo if e else hi
  for k in np.where(mn)[0]:
    i=int(I[f,k]);key=(i,e)
    if key not in made:
      made[key]=len(m['pos']);m['pos'].append(m['pos'][i]);m['uv'].append([float(U[i,0]+(1 if e else -1)),float(U[i,1])])
      if 'col' in m:m['col'].append(m['col'][i])
      if 'n' in m:m['n'].extend(m['n'][3*i:3*i+3])
      m['skinIndex'].extend(m['skinIndex'][per*i:per*i+per]);m['skinWeight'].extend(m['skinWeight'][per*i:per*i+per])
    I[f,k]=made[key]
  c+=1
m['wrapU']=1;m['idx']=I.reshape(-1).tolist();json.dump(M,open(src,'w'),separators=(',',':'));print(name,'고친 면',c,'새 점',len(made))
