#!/bin/bash
# shoot.sh <frames.json> <접두어> [VW VH]
G=$(cd "$(dirname "$0")/.." && pwd); S=${S:?스크래치 폴더}
HELPX="$(cat $G/fx_ep2.js $G/check.js $G/gest_hands.js)" python3 $G/mk_ep1.py $G/.. $1 $1.spec >/dev/null && GD=$G/../gallery MHDIRS=$S/m/kay,$S/m/bess,$S/m/se MODELS=nude.json,nude.json,nude.json VW=${3:-540} VH=${4:-700} node $G/group.js ${REPO:-$(cd $G/../../../.. && pwd)} $2 $1.spec 2>&1 | grep -v "^    at"
