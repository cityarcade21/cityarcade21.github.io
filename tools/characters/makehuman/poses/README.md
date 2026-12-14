# MakeHuman 자료실 포즈 가져오기 (2026-12-14)

사용자 요청 "makehuman에서 괜찮은것들 가져오기" → 포즈. MakeHuman 사용자 자료실의 CC0 포즈 241개 가운데 105개를 골라
우리 인물 뼈대(game_engine 53개) 값으로 옮겼다. 결과는 `tools/characters/pose_mh.js`(이름 `mh_…`).

## 쓰는 법

- 한 인물로 보기: `node tools/characters/pose_shot.js <폴더> <인물> mh`(전부) 또는 `mh_lotus,mh_boxing`처럼 이름으로.
- 100장 도구: `MH=only node tools/characters/pose100.js <폴더> 7`(자료실 포즈만 105장), `MH=1`(기존 100가지와 함께). 기본(값 없음)은 예전 100장 그대로.
- 장면 json에 직접: 사람에 `mh:{q,a}`를 준다(`pose_mh.js`의 `MH.<이름>.p.mh`). 좌우 뒤집기는 `mirrorMH`.
- 게임 자세를 덮어쓰고, 그 위에 `head`·`spine`·`legs`·`flat`·`hand`를 더할 수 있다(`group_photo.html`의 `poseX` → `poseMH`).
- 표시: `seat:1` 의자, `solo:1` 혼자만, `skirt:0` 긴 치마 인물 제외, `coat:0` 딥다크 제외, `yaw` 옆에서 봐야 읽히는 것, `p.air` 띄우기, `p.prop` 소품.

## 다시 만들기

1. 목록 받기: `https://www.makehumancommunity.org/sites/default/files/assets.json`(type `pose`, license `CC0`).
2. `list.json`의 번호(nid)마다 `files.bvh` 주소(https로)를 `<폴더>/<번호>.bvh`로 받는다. 한꺼번에 많이 받으면 429가 나니 2개씩 천천히.
3. `python3 build_lib.py <폴더> assets.json > ../../pose_mh.js`

`list.json` 한 줄 = [이름, 번호, 한글 이름, 갈래, 카메라, 표시, 자세에 더할 값].

## 옮기는 방법 (`bvh2pose.py`)

- 자료실 포즈는 MakeHuman 기본 뼈대(163개, 팔·다리가 두 토막씩)다. 두 뼈대 모두 쉬는 자세의 뼈 돌림이 0이고 같은 기본 몸이라
  **세계 돌림을 그대로 옮긴다**(허벅지 ← upperleg02, 위팔 ← upperarm02, 아래팔·종아리는 두 토막의 중간, 골반 ← root, 가슴 ← spine01).
- 인물마다 쉬는 자세의 팔·다리 방향이 조금 달라, 뼈가 가리켜야 할 방향 `a`를 함께 적어 두고 적용할 때 그 방향으로 한 번 더 맞춘다(잭 몸에서도 맞음).
- Blender에서 뽑은 파일은 z가 위라 y 위로 바꾼다(자동). 프레임이 여럿이면 첫 프레임(첫 프레임이 쉬는 자세면 마지막).
- 몸 방향: 선·앉은 자세는 앞을 보게, 누운 자세는 몸이 옆으로 길게 놓이고 가슴이 카메라를 보게 돌린다(`KEEPYAW=1`이면 그대로).
- 뿌리 옮김은 버린다. 땅에 닿게 세우는 것은 사진 도구가 한다(가장 낮은 점).

## 고를 때 뺀 것

- 발만(굽 높이)·얼굴만·쉬는 자세(T·A)·걷기/숨쉬기 프레임 묶음의 비슷한 것들, 뼈대가 다른 5개(2266·2518·2519·2682·2885).
- 봉·자전거·말·상대가 있어야 하는 것, 정면에서 읽히지 않는 것(브리지·웅크려 뛰기 등).
