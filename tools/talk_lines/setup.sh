#!/bin/bash
# 작업 폴더 준비(새 컴퓨터에서 한 번): bash tools/talk_lines/setup.sh <작업 폴더>  → build.cjs·eval.cjs·ask.cjs·phone.cjs를 돌릴 수 있게 된다(뜻 모델을 다시 가르치는 것은 finetune.py 첫머리)
set -e; W=$(realpath -m "$1"); R=$(cd "$(dirname "$0")/../.." && pwd); L=$R/talk/lines
mkdir -p "$W/ogg" "$W/n/package/dist"
cp $L/vocab.json "$W/"; cp $L/model.bin "$W/mult.onnx"
cp $L/ort.js "$W/n/package/dist/ort.wasm.min.mjs"; cp $L/ort.mjs "$W/n/package/dist/ort-wasm-simd-threaded.mjs"; cp $L/ort.wasm "$W/n/package/dist/ort-wasm-simd-threaded.wasm"
node "$R/tools/talk_lines/restore.cjs" "$W"
[ -x "$W/v/bin/python" ] || { (cd "$W" && uv venv -q v && uv pip install -q --python v/bin/python scikit-learn numpy); }
echo 준비 끝
