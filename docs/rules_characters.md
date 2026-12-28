# 인물 몸·옷 규칙

`CLAUDE.md`에서 옮긴 규칙이다. 문장은 그대로다.

- 여자 캐릭터 가슴은 작더라도 양옆으로 벌어지지 않게 하되, 무조건 가운데로 모으지 말고 아름다운 모양으로 맞춘다. 방법은 `docs/room1009_outfits.md` 'K 가슴 바꿈'(`tools/characters/makehuman/outfits/bust_shape.py`).
- 새 인물 얼굴은 스킬 face-new(얼굴새로만들기)로 만든다: 어느 인물 얼굴에도 기대지 않는 서로 완전히 다른 18가지 얼굴(face18.json)을 모두, 인물 머리색으로 찍어 바둑판으로 보인다.
- 새 인물의 뼈는 그 인물 몸 값으로 다시 계산한다. 체형이 다른 인물에 케이 뼈를 그대로 붙이거나 살 무게로 관절 자리를 어림하지 않는다. 방법은 `tools/midori_rig.py` 머리말. 모델·뼈를 만든 뒤 `python3 tools/bone_check.py <모델> [맞는 골격]`으로 확인하고, 두 팔 든 자세를 케이와 나란히 찍어 본 뒤에만 옷을 입힌다.
- 인물 몸은 촘촘한 면으로 만들고, 맨몸을 케이와 같은 자세로 나란히 찍어 본 뒤에 옷을 입힌다. ① `python3 tools/body_density_check.py <모델> [옷…]`이 '충분'인지(위팔·아래팔 한쪽 400면, 허벅지 500면) ② 옷 입히기 전 맨몸을 두 팔 위·머리 손·허리 손 자세, 정면·비스듬히·옆·뒤로 케이와 나란히 2배로 찍어 본다(스크래치에서만) ③ 옷이 깨지면 같은 자세 맨몸부터 본다 ④ 면 수처럼 화면 품질을 바꾸는 값을 줄일 때는 번호로 묻는다. 만드는 법은 `tools/midori_fit/hi_body.py` 머리말, 자료실 옷은 `tools/midori_fit/cover_hide.py`와 `cloth_lib/mh2outfit.py`의 WREF.
- 성인 여성 캐릭터의 몸 사진은 지시대로 만들고, 꼭지·아랫도리를 포함해 마음대로 지우거나 가리지 않는다. 맨몸 사진은 커밋하지 않고 스크래치에서 파일로만 보낸다. 어린 캐릭터(요정 등)는 마네킹·밀착 톱으로만 보여 준다.
- 인물 "알몸 보기": 서 있는 보통 자세로 옷·신발만 빼고 피부색 그대로 정면·비스듬히·옆·뒤 4장을 한 장에 찍어 스크래치에서 파일로만 보낸다. 커밋하지 않는다. 성적인 자세는 만들지 않고, 미성년으로 보이는 인물은 하지 않는다. 다시 묻거나 회색 마네킹으로 바꾸지 않는다. 만드는 법은 `tools/characters/makehuman/princess/README.md` "회색 마네킹" 줄(회색 칠만 빼면 됨).
- 신체 둘레(가슴·밑가슴·허리·엉덩이)는 인치로 말한다(예: 31.5-23.6-36.2인치). 키·몸무게는 cm·kg. 재는 도구는 `python3 tools/body_size.py <인물id>` 하나만 쓰고 새로 만들지 않는다. 표준 치수표는 `docs/body_sizes.md`, 표준 맨몸 사진은 `tools/body_shot/prep.py` 머리말.
- 메이(mayparker) 머리·옷·얼굴 변경은 Room1009·댄스뿐 아니라 카지노(casino/kay.js → chars/mayparker/uni.js MayUni)에도 반영한다.
- 유진의 영어 이름·파일·코드·주소는 모두 `eugene`이다(`chars/eugene/`, `sfx/eugene/`, `?char=eugene`, 화면 이름 Eugene). `yujin`으로 새로 만들지 않는다.
- 올드킹의 파일·코드·주소 이름은 `oldking`, 메이는 `mayparker`다(`chars/oldking/`, `chars/mayparker/`). `odin`·`maypark`로 새로 만들지 않는다.
- '블랙레드'는 이제 '블랙레이'라고 부르고 쓴다. 파일·코드 이름(`blackred`, `chars/blackred/`, `sfx/blackred/`, `docs/BLACKRED_LINES.md`)은 그대로 둔다.
