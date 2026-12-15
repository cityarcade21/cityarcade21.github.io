# 옆니 흰 줄 없애기(케이표정3의 Room1009 셰이더를 모델에 구워 넣음, 극장9): 이 점 |x| .08~.16을 좁히고(최대 18%) 뒤로(.10) 넣는다
# python3 teeth_in.py <in.json> <out.json>   (케이 고해상 모델 단위 기준)
import json,sys
d=json.load(open(sys.argv[1])); t=[m for m in d['meshes'] if m['name']=='teeth'][0]
def ss(a,b,x): x=min(max((x-a)/(b-a),0),1); return x*x*(3-2*x)
for p in t['pos']:
  q=ss(.08,.16,abs(p[0])); p[0]*=1-.18*q; p[2]-=.10*q
json.dump(d,open(sys.argv[2],'w'),separators=(',',':')); print('teeth pts',len(t['pos']))
