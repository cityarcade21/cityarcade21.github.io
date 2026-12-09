# 정장 치마 앞 아래 허벅지 살 비침 막기(2026-12-08 K 의상 18): Room1009 서 있는 자세에서 굽힌 무릎 쪽 허벅지가
# 밑단 10cm 위 치마 앞을 뚫었다. 치마 앞 아래(허벅지 앞) 점을 앞으로 A만큼 부드럽게 민다(좌우 같게).
# 사용: A=0.06 python3 skirt_front_ease.py suit.json 출력.json [조각이름 skirt]
import json,sys,os,numpy as np
src,out=sys.argv[1:3];nm=sys.argv[3] if len(sys.argv)>3 else 'skirt';A=float(os.environ.get('A','0.06'))
d=json.load(open(src));m=[x for x in d['meshes'] if x['name']==nm][0];P=np.array(m['pos'],float).reshape(-1,3)
ya,yb=float(os.environ.get('YA','-1.2')),float(os.environ.get('YB','-0.3'))
wy=np.clip(np.minimum((P[:,1]-ya)/0.1,(yb-P[:,1])/0.4),0,1)          # 밑단까지 다 밀고 위로 갈수록 줄임
wz=np.clip((P[:,2]-0.6)/0.4,0,1);wx=np.clip((1.5-abs(P[:,0]))/0.3,0,1)
w=wy*wz*wx;P[:,2]+=A*w;print('민 점',(w>0).sum())
m['pos']=[round(v,5) for v in P.ravel()];json.dump(d,open(out,'w'),separators=(',',':'))
