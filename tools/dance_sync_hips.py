# 메인 게임(index.html)의 엉덩이 춤 kayShake·HIPS·aimBone·palmOn을 dance/hips.js에 다시 옮겨 넣는다(2026-12-13).
# 쓰는 법: 저장소 맨 위에서 python3 tools/dance_sync_hips.py  → dance/hips.js의 '/*SYNC*/' 사이를 새 코드로 바꿈
import re
L=open('index.html').read().split('\n')
def from_to(start,stop):
    i=next(k for k,l in enumerate(L) if l.startswith(start));j=next(k for k in range(i+1,len(L)) if L[k].startswith(stop));return L[i:j]
def one(start):return [next(l for l in L if l.startswith(start))]
body=one('function aimBone')+L[[k for k,l in enumerate(L) if l.startswith('function aimBone')][0]+1:[k for k,l in enumerate(L) if l.startswith('function aimBone')][0]+4]
body+=one('const _plm=')+from_to('function palmOn','function kayPunch')+one('const HIPS=')+one('const _kik=')+from_to('function kayShake','function animWalker')
s=open('dance/hips.js').read()
a=s.index('/*SYNC*/\n')+len('/*SYNC*/\n');b=s.index('/*SYNC-END*/')
open('dance/hips.js','w').write(s[:a]+'\n'.join(body)+'\n'+s[b:])
print('synced',len(body),'lines')
# 쇄골 자동 올림(AUTOCL, 2026-12-13 사용자 "옷깨짐 패치"): 손을 머리 뒤로 올릴 때 위팔이 든 만큼 쇄골을 올려 어깨·소매가 꼬집혀 찢어지지 않게.
# Room1009 영상용 tools/room1009/hipdance2_shake.js의 세 줄을 kayShake 팔 IK의 N.subVectors 앞에 넣는다
H=open('tools/room1009/hipdance2_shake.js').read().split('\n')
k=next(i for i,l in enumerate(H) if l.lstrip().startswith("if(H==='head'&&window.AUTOCL"))
s=open('dance/hips.js').read();anc='      N.subVectors(T,S);const D=Math.min(N.length(),(L1+L2)*.999);'
assert s.count(anc)==1,'anchor';s=s.replace(anc,'\n'.join(H[k:k+3])+'\n'+anc)
open('dance/hips.js','w').write(s);print('AUTOCL in')
# 손 자리 단위(2026-12-13 댄스게임2, 사용자 "뒤통수에 손바닥을 대는건데"): 메인 게임 모델은 0.1배(미터)인데 댄스 게임 인물은 1배(모델 단위)라
# 머리 뼈에서 hx·hy·hz(미터)만큼 떨어진 손 목표가 1/10로 줄어 손이 머리 옆에 멈춤 → K.U(댄스 index.html makeGirl에서 10)를 곱함
s=open('dance/hips.js').read();a='T.add(X.set(sg*ox,oy,oz).applyQuaternion';assert s.count(a)==1,'U anchor'
s=s.replace(a,'T.add(X.set(sg*ox,oy,oz).multiplyScalar(K.U||1).applyQuaternion');open('dance/hips.js','w').write(s);print('U in')
