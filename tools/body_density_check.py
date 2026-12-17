# 몸 면 수 점검(2026-12-17 어려운 일 28, 사용자 "원인분석 재발방지"): 화면에 그려지는 살이 팔을 들 만큼 촘촘한지 본다.
# 미도리는 온몸 5,600면(위팔 한쪽 146면)이라 팔을 들면 위팔이 꺼지고 어깨가 각졌고, 그 위 옷도 깨졌다. 케이가 옷 입을 때 그려지는 살은 위팔 한쪽 568면.
# python3 tools/body_density_check.py <모델.json> [옷.json …]   모델의 body + 옷 파일의 skin(살 채움) 면을 합쳐 부위별로 센다. 위팔·아래팔 한쪽 400면, 허벅지 한쪽 500면보다 적으면 '부족'
import json,sys,numpy as np
M=json.load(open(sys.argv[1]));bn=[x['name'] for x in M['bones']];tot={}
def add(m):
    P=np.array(m['pos'],float).reshape(-1,3);F=np.array(m['idx']).reshape(-1,3);I=np.array(m['skinIndex']).reshape(-1,4);W=np.array(m['skinWeight'],float).reshape(-1,4)
    for k,names in dict(위팔=['upperarm_l'],아래팔=['lowerarm_l'],허벅지=['thigh_l'],종아리=['calf_l'],몸통=['pelvis','spine_01','spine_02','spine_03']).items():
        w=sum((W*(I==bn.index(a))).sum(1) for a in names if a in bn);tot[k]=tot.get(k,0)+int((w[F].mean(1)>.5).sum())
    tot['전체']=tot.get('전체',0)+len(F)
add(next(m for m in M['meshes'] if m['name']=='body'))
for f in sys.argv[2:]:
    for m in json.load(open(f))['meshes']:
        if m['name']=='skin':add(m)
NEED=dict(위팔=400,아래팔=400,허벅지=500);bad=[k for k,v in NEED.items() if tot[k]<v]
print(sys.argv[1].split('/')[-1],' '.join(f'{k} {v}' for k,v in tot.items()),'→','부족: '+', '.join(bad) if bad else '충분')
