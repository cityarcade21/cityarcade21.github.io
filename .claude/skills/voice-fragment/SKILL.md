---
name: voice-fragment
description: 자음 조각 발음 고치기. 인물 대사·카지노 손님 목소리를 Kokoro로 만들 때 "Sh", "Shh", "Psst", "Hmm", "W...wait", "W-wait", "I-I" 같은 자음만 있는 조각·더듬는 말이 철자 이름(에스에이치, 더블유)으로 읽히는 문제가 있거나, 새 목소리 대본에 그런 말을 넣을 때 쓴다. "발음이 이상하다", "자음만", "더듬기", "sh 발음", "w 발음" 같은 요청에도 쓴다.
---

# 자음 조각 바로 읽기 (2026-12-15 사용자 선택 1)

Kokoro(목소리 엔진)는 모음 없는 조각을 낱말로 읽지 못해 철자 이름으로 읽는다(`Sh`→ˌɛsˈeɪtʃ, `W...wait`→dˈʌbəljuː wˈeɪt).
고치는 방법은 `tools/voice/frag.py`의 `speak(k,글,voice=,speed=,lang=)` 하나다. 대사 글자(자막)는 그대로 두고 목소리만 바뀐다.

1. **소리 조각** — Sh·Shh·Psst·Hmm·Mm·Tsk·Pfft·Brr·Grr·Zzz·Ugh·Hmph: `FRAG` 표의 발음 기호로 바꿔 넣고 `is_phonemes=True`로 읽힌다. 새 조각은 `FRAG`에 한 줄 더한다(예 `'eep':'iːp'`).
2. **더듬는 말** — `W...wait`, `W-wait`, `S-sorry`, `I-I`: 뒤 낱말(wait)을 따로 만들어 앞소리 0.1~0.18초만 잘라(끝 30ms 줄임) 앞에 붙이고, `...`는 0.28초, `-`는 0.06초 쉰다. 사람이 더듬는 소리가 난다.

## 쓰는 법

- 목소리 스크립트(`tools/voice/*_lines.py`, `casino_*.py`)는 이미 모두 `k.create(` 대신 `speak(k,`를 쓴다. 새 스크립트도 같게: `from frag import speak` 후 `a,sr=speak(k,t,voice=..,speed=..,lang=..)`
- 시험(바뀌기 전·후 wav): `python tools/voice/frag.py <모델폴더> <출력폴더> "W...wait." "Sh... quiet."` (환경 변수 VOICE=af_bella 등). 출력에 `old_N.wav`·`fix_N.wav`
- 모델: kokoro-onnx(`pip install kokoro-onnx soundfile`), `kokoro-v1.0.onnx`·`voices-v1.0.bin`은 github.com/thewh1teagle/kokoro-onnx 릴리스 model-files-v1.0

## 주의

- 대본을 쓸 때 조각을 소리 나는 대로 바꿔 적지 않는다(자막은 `Sh...` 그대로 두는 게 자연스럽다). 목소리만 이 도구가 고친다
- 더듬기는 앞 조각이 뒤 낱말의 첫 글자들과 같을 때만(`W...wait` O, `W...okay` X). 다르면 그냥 읽힌다
- 이미 만든 mp3를 고치려면 그 대사만 다시 만든다(각 스크립트의 이름 인자, 예 `late_2`)
