---
name: bust-shape
description: 가슴 모양 만들기. MakeHuman 몸으로 만든 여자 캐릭터(K, 요정 등)의 가슴을 만들거나 고칠 때 사용. "가슴이 벌어져 있다", "가슴 모으기", "가슴 모양", "가슴 크기" 같은 요청이나 새 여자 캐릭터 몸을 만들 때 쓴다. 가슴은 작더라도 양옆으로 벌어져 있지 않게 한다.
---

# 가슴 모양 만들기

## 지킬 것 (사용자 규칙)

- 가슴은 작더라도 양옆으로 벌어져 있지 않게 만든다(2026-12-11, 모든 캐릭터). 새 몸을 만들거나 몸을 고친 뒤에는 정면에서 가슴 사이 간격을 꼭 확인한다.
- 사용자가 좋아한 모양(K 확정, 2026-12-06): 가운데로 모아 맞닿게, 둥글고 봉긋하게, 앞으로는 덜 나오게. K는 여기에 "크게"가 더해진 것이다. 크기는 캐릭터마다 따로 묻는다.
- 버린 것: 1.2배 더 키우기, 둘레 1.1/1.2배, 더 세게 모으기(사용자가 되돌림).
- 디자인 변경이므로 시안부터 보여 주고 고르게 한다. 후보는 3~4개를 한 장에, 전신 포함, 이름표 A·B·C와 보기 숫자 순서를 맞춘다.
- 맨몸(마네킹 포함) 사진·영상은 공개 저장소에 커밋하지 않고 스크래치 폴더에서 파일로만 보낸다. 세부 생김새가 있는 알몸은 만들지 않고 마네킹 처리(`tools/characters/makehuman/pixie/mannequin.py`)로 보여 준다. 성적인 자세 사진은 만들지 않는다.

## 만드는 법 (도구는 `tools/characters/makehuman/outfits/`)

입력은 몸이 든 모델 json(K는 `room1009/outfits/base.json`).

1. 가슴 둘레 삼각형을 잘게 나누기: `python3 bust_subdiv.py base.json base_sub.json sub_extra.json`
   - 점 번호는 그대로, 새 점은 뒤에 붙는다. `sub_extra.json`은 옷의 hide에 덧붙여야 한다.
2. 모양 바꾸기: `S=1.35 SZ=1.5 RCZ=-0.22 TX=0.14 ROUND=0.9 TY=0.12 LAPW=1 LAPN=10 python3 bust_shape.py base_sub.json base_new.json` (K 확정 값)
   - `S` 크기 배, `TX` 안쪽으로 모으기, `TY` 위(+)/아래(-), `ROUND` 둥글게. 나머지 값은 `bust_shape.py` 안의 설명을 본다.
   - 모으기만 할 때는 `S=1`부터 시작해 `TX`만 올려 본다(이 조합은 아직 시험하지 않았다. 처음 쓸 때 결과를 눈으로 확인할 것).
   - 가슴이 아닌 살은 원래 몸 표면 위에서만 미끄러져 몸통 윤곽이 안 변하고, 가운데 선은 넘지 않게 눌러 맞닿게 한다.
3. 출렁임 뼈(필요할 때): `python3 bust_jiggle_rig.py base_sub.json base_new.json base_jig.json`
   - breast_l·breast_r 뼈 추가. 화면 쪽 용수철 값(사용자 승인): 세기 170, 감쇠 9, 최대 벗어남 약 3cm.
4. 이미 만든 옷이 있으면 옮기기: `python3 bust_outfit_move.py 옛몸 나눈몸 새몸 sub_extra.json 옷.json 출력.json`
   - 몸과 옷은 한 커밋으로 같이 넣는다(몸만 먼저 들어가면 옷이 깨진다).

## 옷 위에서만 모으기 (몸은 그대로)

옷 하나에서만 모아 보이게 하려면 옷 json의 `morph`를 쓴다(`knitwide.py`의 `FIELD=1` 방식). 자세한 기록과 실패한 방식은 `docs/room1009_outfits.md`의 '⑨ knitwide 가슴 모으기' 항목.

## 몸에 붙는 옷을 만들 때

- 가로 단면을 볼록 껍질(팽팽한 천)로 잡으면 가슴 사이 골로 옷이 파고들지 않는다(`pixie/dress.py`의 `TIGHT`·`HULLK`).
- 가운데 줄은 수평으로 둔다. 줄 높이가 오르내리면 가슴~허리 비탈에서 세로 주름이 생긴다.

## 더 읽을 곳

- `docs/room1009_outfits.md` 'K 가슴 바꿈' 항목: 확정 과정, 옷 65벌 옮긴 방법, 확인용 보기 주소
- `tools/characters/makehuman/pixie/README.md` v38·v39 항목: 요정에서 한 일
