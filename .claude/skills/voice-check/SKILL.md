---
name: voice-check
description: 목소리(TTS) 발음 확인. kokoro 등으로 인물 대사 목소리를 만들거나 고칠 때, 사용자에게 목소리·영상을 보내기 전에 반드시 쓴다. "발음이 이상하다", "더블유라고 읽었다", "글자로 읽었다", "더듬는 말", "W-wait", "Wh-", "말 더듬기", "감탄사", "약어", "Brrr", "비알알알", "늘여 쓴 감탄사" 같은 말이 나오면 쓴다. 발음 기호와 음성 인식으로 실제 소리를 확인한 뒤에만 보낸다.
---

# 목소리 발음 확인 (2026-12-15 세리나케이6, 사용자 "재발방지 스킬로 저장")

## 있었던 일
- 블랙레이 대사 "W-wait!"을 kokoro가 "더블유 웨잇"으로 읽었다. "Wh-wait!"으로 바꾸라고 권했는데 확인하지 않아 "더블유 에이치 웨잇"으로 또 틀렸다.
- 원인: 대문자 한 글자나 자음 묶음 뒤에 하이픈이 오면(W-, Wh-, B-, I-) 엔진이 알파벳 이름으로 읽는다.

## 규칙 (목소리를 보내기 전에 매번)
1. **발음 기호 확인**: `k.tokenizer.phonemize(문장,'en-us')`로 대사마다 발음 기호를 본다. `dˈʌbəljuː`(W), `ˈeɪtʃ`(H), `ˈɛs`(S), `bˌiː`(B), `ˌɑːɹ`(R), `ˌɛm`(M), `zˌiː`(Z)처럼 알파벳 이름이 보이면 고친다.
   ```
   ./venv/bin/python -c "from kokoro_onnx import Kokoro;k=Kokoro('모델/kokoro-v1.0.onnx','모델/voices-v1.0.bin');print(k.tokenizer.phonemize(\"W-wait!\",'en-us'))"
   ```
2. **음성 인식 확인**: 만든 wav를 `tools/voice/asr_check.py`로 받아 적는다. 받아 적은 글이 의도한 말과 다르면(예: "WH Wait") 보내지 않고 고친다.
   ```
   ./venv/bin/python tools/voice/asr_check.py 목소리.wav [더.wav]   # 0.6초 넘는 무음으로 나뉜 조각마다 한 줄(후보 A·B·C·D 파일도 가능)
   ```
   준비: 같은 venv에 `pip install faster-whisper`(small.en 모델은 처음 실행 때 받음).
3. 둘 다 통과한 것만 사용자에게 보낸다. 후보를 권할 때도 이 확인을 마친 뒤에 권한다. 확인 안 한 표기를 "이렇게 바꾸면 된다"고 말하지 않는다.

## 늘여 쓴 감탄사(2026-12-16)
- "Brrr", "Grrr", "Shhhh", "Hmmmm", "Zzzzz"는 엔진이 글자마다 읽는다("Brrr" → 비알알알). 목소리는 `tools/voice/frag.py`의 `speak()`로 만든다(voice-fragment 스킬). 글자 수와 관계없이 소리로 바꿔 준다.

## 더듬는 말 쓰는 법
- 화면 자막은 "W-wait!"처럼 써도 되지만, **목소리 대본은 소리 나는 대로** 쓴다: "Weh... wait!"(→ wait, wait), "Wuh-, wait!"(→ well wait), "Wait, wait!".
- 약어·이름 첫 글자도 같다: "I-I"는 "I... I", "N-no"는 "No... no"처럼 단어로 쓴다.
- 확인 예(2026-12-15): `W-wait` → dˈʌbəljˌuːwˈeɪt ✗ / `Wh-wait` → dˌʌbəljˌuːˈeɪtʃwˈeɪt ✗ / `Weh... wait` → wˈeɪ... wˈeɪt ✓(인식 "Wait, wait") / `Wuh-, wait` → wˈʌ, wˈeɪt ✓(인식 "Well wait")

## 자동 검사(2026-12-15)
- `tools/voice/vo_check.py <대본.py> <wav폴더>`: 대사마다 음성 인식으로 받아 적어, 알파벳으로 읽혔거나(W·WH 등) 대본과 낱말 일치가 0.6 미만이면 실패.
- 릴스 스크립트(`reel_serena_kay3.js`·`reel_serena_kay4.js`)는 `tools/characters/reel_checks.js`로 영상을 만들기 전에 이 검사를 돌리고, 실패하면 영상을 만들지 않는다. `VOPY=<faster-whisper가 깔린 파이썬>`을 줘야 한다.
