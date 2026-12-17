# Room1009(room1009/index.html)의 옷 깨짐 처리 kayClothW·bessSmooth·bessArmFill을 dance/clothfix.js로 옮긴다(2026-12-13 사용자 "옷깨짐 패치 및 개선").
# 쓰는 법: 저장소 맨 위에서 python3 tools/dance_sync_clothfix.py
L=open('room1009/index.html').read().split('\n')
def fn(name):
    i=next(k for k,l in enumerate(L) if l.startswith('function '+name+'('))
    j=next(k for k in range(i+1,len(L)) if not L[k].startswith(' '))
    return L[i:j]
body=[]
for n in ['kayClothW','bessSmooth','bessArmFill']:body+=fn(n)
out='''/* 옷 깨짐 처리(2026-12-13 사용자 "옷깨짐 패치 및 개선"): Room1009에서 팔을 머리 뒤로 들 때 쓰는 것을 그대로 옮김(python3 tools/dance_sync_clothfix.py로 다시 옮김).
   bessSmooth(모델): 어깨·겨드랑이 둘레 몸 무게를 펴서 날카로운 주름·찢김을 줄임(베스는 옷도) / kayClothW(편 몸, 옷 메시): 옷 점이 가까운 몸 점 8개의 편 무게를 받음 / bessArmFill(모델): 드레스 소매 밑 위팔 구멍 메움 */
(function(){
'''+'\n'.join(body)+'''
window.ClothFix={kayClothW,bessSmooth,bessArmFill};
})();
'''
open('dance/clothfix.js','w').write(out);print(len(body),'lines')
