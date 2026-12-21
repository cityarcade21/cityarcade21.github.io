#!/usr/bin/env python3
# 검사 장치(2026-12-22 사용자 "검사 장치 두 가지 넣어"): 배포 요청과 영상 만들기는 Claude 해석과 상관없이 사용자 승인 창을 띄운다.
# 1) 배포 세션(시티배포2)으로 가는 send_message  2) 영상 녹화·합치기 명령. 다른 일은 그대로 통과.
import json, re, sys
DEPLOY = {'session_01CejgdCCfKRfLMg5twmEDjC'}
VIDEO = re.compile(r'record_video|recordVideo|reel_video|reel_compose|showvid|group_reel|ffmpeg[^\n]*\.(mp4|webm|mov|mkv)\b|\.(mp4|webm|mov)\b[^\n]*ffmpeg', re.I)
try:
    d = json.load(sys.stdin)
except Exception:
    sys.exit(0)
t, i = d.get('tool_name', ''), d.get('tool_input') or {}
why = None
if t.endswith('send_message') and (i.get('session_id') in DEPLOY or '배포' in str(i.get('session_name', ''))):
    why = '배포 요청입니다. 사용자가 번호로 고른 때에만 승인하세요.'
elif t == 'Bash' and VIDEO.search(str(i.get('command', ''))):
    why = '영상 만들기 명령입니다. 사용자가 번호로 고른 때에만 승인하세요.'
if why:
    print(json.dumps({'hookSpecificOutput': {'hookEventName': 'PreToolUse', 'permissionDecision': 'ask', 'permissionDecisionReason': why}}, ensure_ascii=False))
