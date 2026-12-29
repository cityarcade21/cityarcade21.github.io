# 미도리의 귀 (TinyASR)

이 폴더는 [TinyASR](https://github.com/dkaraush/tinyasr) 음성 인식을 쓰며 **GPL-3.0-or-later**입니다. 전문은 `LICENSE`에 있습니다.

- `ear.wasm`, `ear-relaxed.wasm`: 2026-12-27에 https://dkaraush.github.io/tinyasr/web/ 에서 받은 `tinyasr.wasm`, `tinyasr-relaxed.wasm` 그대로(고치지 않음)
- `vad.gz`: 같은 곳의 `silero_vad.onnx.gz` ([Silero VAD](https://github.com/snakers4/silero-vad), MIT)
- `worker.js`: 위 데모 페이지의 부르는 방법을 바탕으로 이 저장소에서 쓴 코드
- **소스 코드**: https://github.com/dkaraush/tinyasr (만드는 방법은 그곳 README). `worker.js`는 이 파일이 곧 소스
- 한국어 모델은 이 저장소에 없고, 브라우저가 [Hugging Face](https://huggingface.co/TelegramMessenger/TinyASR)의 정해진 판에서 직접 받습니다(`../ear.js`의 `MODEL`)
