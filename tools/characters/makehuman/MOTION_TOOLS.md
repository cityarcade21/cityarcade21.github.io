# 케이 동작·모델 도구 정리 (영상 밖, 2026-12-05 케이 11)

영상(복싱·후드티 등)은 "케이릴스1" 세션이 맡는다. 영상 만드는 법은 `docs/HANDOFF_KAY.md` 맨 아래 "영상 만들기 정리"와 `ACTION_PATTERNS.md`(복싱)를 본다.
여기는 영상과 게임 양쪽에 쓸 수 있는 도구만 적는다. 모두 시안 단계이고 사용자 승인 전에는 게임·Room1009 모델 파일에 넣지 않는다.

## 사진 찍는 기본
- 모델: `NOBAKE=1 bash make_reel_hi.sh /tmp/khn`(손이 펴짐, 12초). 게임 모델은 `game/`.
- 찍기: `cd gallery && VW=400 VH=400 EXTRA=yoga.js,도구.js MHDIR=모델폴더 MODEL=hero_game.json python3 run.py 장면.json 출력접두어`
  장면은 `[{"P":자세,"mood":"day","o":{"d":거리,"ty":높이,"yaw":도,"post":"찍기 직전에 돌릴 코드"}}]`. 첫 장(_0000)은 준비용.

## 손 모양 2판 `gallery/hands.js`
- `hand2('r','point')` 등: relax·open·soft·point·v·thumb. 예전 `hand()`(enh.js)는 모든 마디를 손가락 마디선 둘레로 굽혀서 많이 굽히면 달팽이처럼 말렸다. 2판은 fist()와 같이 마디마다 "뼈 방향×손바닥 법선" 축으로 굽힌다.
- 비교 `preview_v3/k11_hands_before.jpg`(예전) · `k11_hands_v2.jpg`(2판). 남은 흠: 가리키기·브이에서 엄지가 손바닥에 묻혀 어두운 얼룩.

## 손목 피부색 `handtone.py`
- 원본 피부 그림에서 손이 아래팔보다 밝다(RGB 약 +13,+21,+26). `python3 handtone.py 모델폴더`가 손 쪽 그림 색을 손목에서부터 아래팔 색으로 옮긴다(손끝은 FT=0.55만큼). 전후 `k11_wrist_tone.jpg`. 아주 얇은 경계선은 남음.

## 앞머리 시안 `fringe.py`
- 앞쪽 머리카락을 머리 가운데 축으로 앞·아래로 돌려 이마를 덮는다. `ANG=18 python3 fringe.py 폴더/hero_game.json`(한 번만). 18도·30도 비교 `k11_fringe.jpg`(30도는 헬멧처럼 보임).

## 바닥 붙이기 `gallery/ground.js`
- 앉기처럼 무릎을 굽히면 발이 떠 있었다(`k11_ground_before.jpg`). post에 `standGround(1)`: 발바닥을 바닥과 평평하게(footFlat) + 가장 낮은 점을 바닥에. `k11_ground_flat.jpg`. 걷기처럼 뒤꿈치가 들려야 하는 동작에는 footFlat 강도를 낮춘다.

## 게임 모델 표정 `morphmap.py`
- `python3 morphmap.py preview_v2/hero_v2.json game/hero_game.json 출력.json`: 고해상도 표정 17개(눈 감기·가늘게·크게, 눈썹, 입꼬리 등, 입 벌리기 제외: 게임 모델엔 이가 없음)를 가까운 점으로 옮김. 0.96MB → 1.02MB. 비교 `k11_game_faces.jpg`. 게임 코드가 표정을 쓰려면 index.html에도 손이 필요(아직 안 함).

## 게임 거리에서 찍기 `gallery/ingame.js`
- `MHDIR=모델폴더 MODEL=hero_game.json node gallery/ingame.js . 출력 '[{"hour":14,"mh":true,"view":"close","w":390,"h":844}]'`. 2026-12-05 고침: 시작 버튼을 직접 누름(닉네임 창 때문에 클릭이 막힘), 화면 그리는 자리가 둘이 되어 마지막 자리에 끼움, 모델을 고를 수 있게. `k11_ingame_street.jpg`(밤엔 케이가 어두움).

## 모션캡처 `gallery/mocap.js` + `gallery/mocap_shots.py`
- CMU 자료(http://mocap.cs.cmu.edu, 무료, 자료 판매만 금지) `07.asf`·`07_01.amc`(걷기)를 받아 `python3 mocap_shots.py 07.asf 07_01.amc 장면.json 6 0.5 1.5 30` → run.py(EXTRA=yoga.js,ground.js,mocap.js). 골반은 엉덩이 좌우선·허리 방향으로, 나머지는 뼈 방향만 맞춘다(비틀림은 안 옮김). `k11_mocap_walk.jpg`. 받은 자료는 저장소에 넣지 않는다.

## 머리카락·옷 스프링 `springmorph.py` + `gallery/spring.js`
- `python3 springmorph.py 폴더/hero_game.json`: 머리끝(귀 아래)과 티셔츠 밑단에 x·y·z로 미는 모양 3개. post에 `springStep(0)`(정지: 기울기만큼 처짐) 또는 장마다 `springStep(1/30)`(관성·감쇠). 정수리까지 움직이면 두피가 보여서 머리끝만 움직인다. 정지 사진에서는 차이가 작다(`k11_spring_pose.jpg`, `k11_spring_turn.jpg`). 판단은 영상에서 해야 한다.

## 2026-12-06 사용자 승인으로 적용한 것(1·2·4·5번)
- 손 모양 2판 기본: `hands.js` 끝에서 `hand()`가 HANDS2에 있는 이름이면 `hand2`를 쓴다(fist 등은 예전 그대로). `run.py`가 yoga.js·hands.js·ground.js를 늘 함께 넣는다(함수 정의만).
- 손목 색: `make_reel_hi.sh`가 clothfit 뒤에 `handtone.py`를 돌린다. `game/body.jpg`에도 적용.
- 앉기: `shots.json` 13번(쪼그려 앉기)에 `standGround(1)`. 다른 자세는 post에 직접 넣는다(자동 아님: 복싱 장면의 발 고정과 겹치지 않게).
- 게임 모델 표정: `game/hero_game.json`에 17개(0.96→1.02MB). 실제 게임은 이 모델을 아직 쓰지 않아 배포 없음. 확인 `preview_v3/k11_applied.jpg`. 흠: 게임 모델은 면이 적어 가리키기처럼 손가락을 많이 굽히면 손가락이 찢어져 보인다.

## 서 있는 기본 자세 (2026-12-06 사용자 선택 "조금만", 어려운 일 3 세션)

- `gallery/shots.json` 0번: kneeL 6, hipRoll 2.5, dx 0.025, spine [0,0,-1.5], head [-2,0,1.5], 팔 l·r `{raise -31, fwd 4, elbow 6, twist 20}`, 손 `hl·hr "open"`, 다리 모으기 3도(`o.post`에서 허벅지를 안쪽으로 돌리고 발은 되돌린 뒤 standGround(1))
- elbow에 0을 주면 기본값 39(굽음)로 떨어지므로 6. twist 20은 손바닥이 허벅지를 보게. setPose에는 다리 모으는 값이 없어 post로 한다
- `gallery/ingame.js`(게임 거리 사진)도 같은 팔·손·다리 값. 골반 기울임은 넣지 않음(원래도 없었음)
- 시안·전후 그림 `docs/mockups/kay_stand.html`, `docs/mockups/kay_stand/`(after.jpg = 적용 뒤). 똑바로 선 값(2번)은 kneeL·hipRoll·dx·spine 0, 다리 6도
- 같은 날 사용자 "서 있는 장면만 모두 바꾸기": shots.json 1·2·3·14번(팔 내리고 서 있는 장면)도 기울임 절반 + 같은 팔·손·다리 값. 손짓·허리 손 장면(4~8·10·19)은 그대로. 전후 `docs/mockups/kay_stand/all_before_after.jpg`

## 엉덩이·허벅지·종아리(2026-12-06 사용자 승인: 엉덩이 1cm·허벅지 5mm·종아리 7mm)
- `glute.py 모델 0.1`(좌우 꼭대기를 평균으로 맞춤), `thigh.py 모델 0.05`, `calf.py 모델 0.07`. `make_reel_hi.sh`가 clothfit 뒤에 돌리고, `game/hero_game.json`에도 한 번 적용함. 확인 `preview_v3/k11_legs_applied.jpg`(위: 게임 전, 가운데: 게임 후, 아래: 영상용).
- 게임 모델 반바지 오른쪽 밑단의 찢어진 조각은 예전부터 있던 것(이번 변경과 무관).

## 서 있는 자세 2차(2026-12-06 사용자 승인, 케이 11)
- shots.json 0·1·2·3·14번과 ingame.js: 다리 모으기 6도, 발끝 바깥(허벅지 Y 4도·발 Y 6도), 손 relax, 팔 왼 {raise -29, fwd 6, elbow 14, twist 25}·오른 {-30, 5, 12, 22}, 고개 x +6(정면은 [4,-3,1]) + 목 X -1.4(턱 당김). 확인 `preview_v3/k11_stand_applied.jpg`.
