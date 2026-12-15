# 보내기 직전 자동 검사 훅(2026-12-15 재발 방지). .claude/settings.json의 PreToolUse(SendUserFile)에서 돈다.
# 보내려는 파일 중 .mp4가 있으면, 옆에 검사 표 <mp4>.check.json이 있고 자막 안전 영역·목소리 검사를 모두 통과했으며
# 파일 크기가 표와 같을 때만 보내게 한다. 아니면 보내기를 막는다(검사를 거친 릴스 스크립트만 표를 씀: tools/characters/reel_checks.js).
import sys,json,os
d=json.load(sys.stdin);ti=d.get('tool_input') or {};fs=ti.get('files') or ([ti['file']] if ti.get('file') else [])
cwd=d.get('cwd') or os.getcwd();bad=[]
for f in fs:
    if not isinstance(f,str) or not f.lower().endswith('.mp4'):continue
    p=f if os.path.isabs(f) else os.path.join(cwd,f);s=p+'.check.json'
    if not os.path.exists(p):continue
    if not os.path.exists(s):bad.append(f'{os.path.basename(p)}: 검사 표가 없음(자막·목소리 검사를 거치지 않은 영상)');continue
    try:c=json.load(open(s))
    except Exception:bad.append(f'{os.path.basename(p)}: 검사 표를 읽을 수 없음');continue
    if not c.get('subtitles_safe'):bad.append(f'{os.path.basename(p)}: 자막 안전 영역 검사를 통과하지 않음')
    if not c.get('voice_ok'):bad.append(f'{os.path.basename(p)}: 목소리 검사를 통과하지 않음')
    if c.get('size')!=os.path.getsize(p):bad.append(f'{os.path.basename(p)}: 검사 뒤에 파일이 바뀜')
if bad:
    print(json.dumps({'hookSpecificOutput':{'hookEventName':'PreToolUse','permissionDecision':'deny','permissionDecisionReason':'보내기 막음 — '+' / '.join(bad)+'. 검사를 거치는 스크립트로 다시 만들 것(tools/characters/reel_checks.js).'}},ensure_ascii=False))
sys.exit(0)
