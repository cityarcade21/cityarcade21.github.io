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
