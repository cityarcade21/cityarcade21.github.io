# Room1009 보여 주기 영상(시험용, 게임은 안 바꿈)

치마 올리기·바지 내리기·옷 없는 모드로 케이·미도리·메이가 엉덩이/가슴을 보여 주는 장면을 찍어 한 영상(22장면, 소리 포함)으로 합친다.
게임(room1009/index.html)은 고치지 않고, 복사본 `room1009/_pd.html`을 만들어 찍은 뒤 지운다. `_pd.html`·`_uni.js`·`_v/`·복사한 under 파일은 커밋하지 않는다.

## 순서 (작업 폴더 W에서, 예: 스크래치)
1. `cp under/*.json ../../../chars/midori/` (미도리 brasuit·officer·kbx·turtleneck_sk 옷 밑 몸; 끝나면 지움)
2. `python3 mk_pd2.py` → room1009/_pd.html, room1009/_uni.js 생성
3. 목소리: Kokoro 모델(kokoro-v1.0.onnx, voices-v1.0.bin)이 있는 폴더를 `KOKORO=<폴더>`로 주고 `python3 gen_v.py scenes.json` → W/v/<id>.mp3, 그걸 `room1009/_v/`로 복사. 보내기 전 voice-check 스킬(tools/voice/asr_check.py)
4. 저장소 루트에서 `setsid python3 -m http.server 8811 --bind 127.0.0.1 &`
5. W에서 `python3 <이 폴더>/run_scene.py k1 k2 ...` → W/s_<id>.mp4 (pda.js·scene.js·nude.js를 rv.js가 넣음)
6. 확인 `python3 sheet.py out.png <id…>` / 합치기 `python3 trim.py room1009_show3_<KST>.mp4` (W/s_*.mp4 → tr_*.mp4 → 이어 붙임)
7. 서버 끄고 _pd.html·_uni.js·_v·복사한 under 파일 지움

## 쿼리
- `kalv=01` 미도리 승무원복 색 고정(게임은 3색 무작위, 02가 검정)
- `nude` 옷 없는 모드, `nocov` 바지 장면에서 K.cover 끔(앞허벅지 구멍 방지), `pdpart=<메시>` 내릴 바지 지정
- 흔들기 없음(scene.js BOB·HSH·BSW=0) — 사용자 "흔드는거 빼고"
