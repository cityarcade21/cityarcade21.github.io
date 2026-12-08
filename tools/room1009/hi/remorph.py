# 옷이 가진 몸 변형(morph)만 새 몸에서 다시 만든 값으로 바꾼다(2026-12-06 어려운 일 6, 지퍼 니트 가슴골 피부 얼룩).
# 까닭: r9hi.py는 옛 몸(5,539점)용 morph를 가까운 점 4개 평균으로 새 몸(14,517점)에 옮겨서 가슴 살 표면이 울퉁불퉁해졌다(빛 방향도 그 면을 따라 얼룩짐).
#       옷을 새 몸에서 처음부터 다시 만들면 살은 매끈하지만 니트 목선·어깨가 깨진다. 그래서 옷 모양·hide는 그대로 두고 morph만 바꾼다.
# 쓰는 법: python3 <outfits>/knitwide.py room1009/outfits/base.json /tmp/new.json  →  python3 remorph.py /tmp/new.json room1009/outfits/knitwide.json
#         그 뒤 view.html(cam room·top·side, t 0.9·2·4.6)과 실제 페이지(pshot.js)로 살이 옷을 뚫지 않는지 볼 것. room1009/index.html getJ의 ?v= 도 올린다
import json,sys
N=json.load(open(sys.argv[1]));f=sys.argv[2];O=json.load(open(f));print('morph',len(O.get('morph',[]))//7,'→',len(N['morph'])//7)
O['morph']=N['morph'];json.dump(O,open(f,'w'),separators=(',',':'))
