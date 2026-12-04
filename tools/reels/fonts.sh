#!/bin/sh
# 릴스 글꼴 받기(Google Fonts, OFL). 저장소에 올리지 않고 rv/fonts에 받는다. 사용: sh tools/reels/fonts.sh
set -e;D=${1:-rv/fonts};mkdir -p "$D";B=https://cdn.jsdelivr.net/gh/google/fonts@main/ofl
[ -s "$D/Bungee-Regular.ttf" ] || curl -sfL -o "$D/Bungee-Regular.ttf" $B/bungee/Bungee-Regular.ttf
[ -s "$D/ChakraPetch-Bold.ttf" ] || curl -sfL -o "$D/ChakraPetch-Bold.ttf" $B/chakrapetch/ChakraPetch-Bold.ttf
[ -s "$D/PlexIt.ttf" ] || curl -sfL -o "$D/PlexIt.ttf" "$B/ibmplexsans/IBMPlexSans-Italic%5Bwdth,wght%5D.ttf"
[ -s "$D/BlackHanSans-Regular.ttf" ] || curl -sfL -o "$D/BlackHanSans-Regular.ttf" $B/blackhansans/BlackHanSans-Regular.ttf   # 한국어 글자용
ls "$D"
