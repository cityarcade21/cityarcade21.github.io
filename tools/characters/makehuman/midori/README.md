# 미도리 (새 인물, 2026-12-16 세션 "새인물 걸그룹카리나" 시작, 게임에는 아직 안 넣음)

## 사용자가 정한 설정
- 이름 **미도리**. 25세, 키 163cm, 49kg. 후쿠오카 출신, 어머니 일본인·아버지 이탈리아인 혼혈. 직업 패션 디자이너
- 처음 요청 "걸그룹 카리나"는 실제 인물을 닮게 하지 않고 새 인물로 만듦. 콘셉트는 C "레드 카리스마"(빨간 가죽 재킷·검정 가죽 바지·앵클부츠)를 골랐었음
- 얼굴: 고양이상인데 동그란 눈, 갸름하고 작은 얼굴, 색조 화장, 검정 긴 생머리. 케이 얼굴과 완전히 달라야 함(사용자: "이건 그냥 케이")
- 몸: 상체는 마르고 하체 근육형. 킥복싱 10년, 필라테스, 스쿼트로 다진 탄탄한 허벅지·엉덩이, 날씬한 허리, 팔다리 길게. 사용자: "키가 그렇게 크지 않고 그렇게 마른 몸이 아님"
- 가슴: 부피는 작지만 모으고 면적은 넓게(bust-shape 스킬의 '작은 가슴 모양', mound.py/dome.py). **아직 안 함**
- 옷: 케이 옷 전체를 같이 쓰고 어울리지 않는 것은 나중에 뺌(사용자 지시). 기본 옷은 사용자가 아직 안 고름(추천: turtleneck_01 블랙 크롭 니트+스키니진)

## 확정된 얼굴 (`bash make_face.sh <작업폴더>`, 약 2분 + 재료 370MB)
- 케이 얼굴에 차이를 얹는 방식(face_morph)은 "그냥 케이"라 버림. MakeHuman에서 처음부터 조립(make_base_p.sh 전체, ONLYF 없이)
- `settings/face_b_round.json` = 얼굴 A(혼혈 반반 asian .5 / caucasian .5) + "조금 둥글게"(B) 값. 사진 `docs/mockups/midori_face_round4.jpg`에서 B
- 그 위에 `face_narrow_dy.py … 0.55 0.7`(눈코입 그대로 옆선만 좁힘, D "아주 많이 갸름하게"). 사진 `docs/mockups/midori_face_slim4.jpg`에서 D
  - face_narrow_dy.py는 princess/face_narrow.py에 `DY`(높이 차) 하나 더한 것. 미도리 눈 높이가 케이보다 0.631 낮음
- 눈동자 진한 갈색, 눈썹 짙게, 머리 검정(make_face.sh 안에서 그림 칠함)
- `makeup_k.py`: 색조 화장(버건디 눈두덩·고양이 아이라인·볼 홍조·빨간 입술, 속눈썹 메시로 눈꺼풀 선을 찾음) + 머리카락 밑 두피를 머리색으로
- 가슴은 임시로 `pixie/gather.py … 0.2`만 함

## 머리 (진행 중)
- 44가지를 모두 찍어 보냄(사진은 맨몸이라 저장소에 안 넣음. 목록: 1 long01(지금), 2 MakeHuman 커뮤니티 482, 3 492 "Hairstyle Long2"(CC-BY punkduck), 4 2893 … 44 short04)
- **사용자 선택: 3번(492)으로, 얼굴을 가리지 않게 가운데 가르마로 양옆으로 내림.** `bash make_face.sh <작업> comm/h492`로 그 머리를 씌울 수 있음
- `part_hair.py`(앞머리를 얼굴 옆으로 밀고 얼굴 앞 삼각형 지우기)를 해 봤지만 **아직 앞머리가 눈을 가림**: 머리 z가 1.93까지(눈 1.19보다 훨씬 앞) 나와 있고, 앞머리 덩어리 점이 대부분 이마선 위(y > 눈+0.9)에 있어 지우기 조건에 안 걸림. 다음 할 일: 앞머리 점을 위쪽까지 포함해 머리 뼈 둘레로 뒤·옆으로 돌려 넘기기(가르마 x=0 기준 양쪽으로), 끝이 하얗게 보이는 것(그림 끝 투명 부분 색)은 make_face.sh 방식으로 고침
- 492는 CC-BY라 쓰면 출처(punkduck) 표기가 필요

## 몸 (보류, 사용자: "일단 얼굴부터")
- `settings/body_a~d.json`은 이전 몸 후보(하체 근육 A<B<C<D). 키 163은 `macrodetails/height/...-maxheight` 0.172로 맞음
- **체중 문제**: `universal-female-young-*-averageweight/maxweight` 값을 바꿔도 허리 둘레가 그대로였음(0.6→0.85, maxweight 0.5 모두 단면 폭 같음). 원인 못 찾음. make_base_p.sh 뒤 단계(size.py 등)나 macro 처리 확인 필요
- 사용자 지적: 너무 크고 너무 말라 보임 → 다리·팔 길이 값을 줄이고(이미 줄인 값이 settings에 있음) 살을 붙여야 함

## 기타
- Blender 4.2 LTS를 작업 환경에 설치함(`/opt/blender-4.2.23-linux-x64`, 사용자 요청). 새 세션에서는 다시 받아야 함: download.blender.org/release/Blender4.2/blender-4.2.23-linux-x64.tar.xz
- 시안 바둑판 만드는 법·사진 각도: ../gallery/run.py, 얼굴 `../princess/face_shot.json`, 전신 `../jack/stand_shots.json`
