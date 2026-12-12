#!/bin/bash
# 쇼츠 자막용 한글 글꼴 받기(Black Han Sans = 제목, Noto Sans KR 900 = 자막, 둘 다 OFL). 실행: bash fetch_fonts.sh <글꼴폴더>
set -e;F=$1;mkdir -p $F;cd $F
npm pack -q @fontsource/black-han-sans @fontsource/noto-sans-kr >/dev/null
for f in *.tgz;do tar xzf $f --wildcards '*/files/*korean-*normal.woff2';done
python3 -c "import fontTools,brotli" 2>/dev/null || pip install -q fonttools brotli
python3 - <<'PY'
from fontTools.ttLib import TTFont
for s,d in [('package/files/black-han-sans-korean-400-normal.woff2','bh.ttf'),('package/files/noto-sans-kr-korean-900-normal.woff2','nk9.ttf')]:
    f=TTFont(s);f.flavor=None;f.save(d);print(d)
PY
rm -rf package *.tgz
