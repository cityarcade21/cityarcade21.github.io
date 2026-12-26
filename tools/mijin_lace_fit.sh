#!/bin/bash
# 미진 레이스 속옷 다시 만들기(2026-12-26 미진5). 저장소 뿌리에서: bash tools/mijin_lace_fit.sh
#  ① tools/mijin_lace.py: 메이 옷 모양(chars/mayparker/outfits/lace.json)을 미진 몸에 옮김 → chars/mijin/outfits/lace.json
#  ② tools/may_lace.py에 WIRE3D: 메이 그림과 같되 컵 아래 와이어 선만 미진 가슴 아래 윤곽으로 매끈하게 다시 그음(WIREFIT 5차 곡선, WIREEND 305도 = 옆으로 올라가는 끝은 안 그림) → 회색 윗옷 그림(임시, 저장 안 함)
#  ③ 색 입히기: 윗옷은 ②의 그림에서, 아랫옷은 메이 회색 그림에서. 흰색 아랫옷은 메이 것(chars/mayparker/uni/lace_bot_white.png)을 같이 쓰므로 만들지 않음
#  색을 더하려면 아래 C에 '이름':((바탕 실 색),(도드라진 실 색))을 더함 → chars/mijin/lace_top_<이름>.png·lace_bot_<이름>.png
set -e
python3 tools/mijin_lace.py
T=$(mktemp -d); WIRE3D=chars/mijin/outfits/lace.json WIREFIT=5 WIREEND=305 python3 tools/may_lace.py chars/mayparker/outfits/lace.json $T | tail -2
python3 - $T <<'P'
import sys;sys.path.insert(0,'tools')
from may_lace_color import recolor,COL
T=sys.argv[1];C=dict(white=COL['white'],lightpink=((240,176,190),(254,218,226)),black=COL['black'],gray=((166,166,172),(198,198,204),0))   # 그레이는 테두리·끈도 그레이(셋째 값 0 = 흰색 쪽으로 안 밝힘, 사용자 "란제리테두리도 흰색아니고 그레이로")   # 라이트핑크(2026-12-26 사용자 "끝나면 라이트핑크색상 추가"), 검정(2026-12-27 사용자 "란제리는검정으로"), 그레이(같은 날 "란제리는 그레이컬러로")
for nm,(B,H,*K) in C.items():
    recolor(T+'/lace_lacetop.png','chars/mijin/lace_top_%s.png'%nm,B,H,*K)
    if nm!='white':recolor('chars/mayparker/uni/lace_bot.png','chars/mijin/lace_bot_%s.png'%nm,B,H,*K)
print('색',list(C))
P
rm -r $T
