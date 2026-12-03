"""엔진(index.html)을 읽어 파리 시험판(paris/index.html)을 만든다.
사용: python3 tools/paris/make_paris_game.py   (저장소 맨 위에서)

2026-12-03(ENGINE_PLAN 5·6단계)부터 엔진이 파리를 직접 연다: https://cityarcade21.github.io/?city=paris
파리에서 달라지는 것은 모두 도시 파일에 있다. 이 스크립트는 파일 경로만 paris/ 폴더에 맞게 바꾼다.
- cities/paris/city.js : 글자, 시간대, 시작 자리, 명소, 모양(style: 상점 이름, 중앙선 색, 빛기둥 크기 등), 저장 키
- cities/paris/map.js  : 도로 그래프 전체, 센강, tile·tiles(칸 목록)
- cities/paris/tiles/  : 500m 칸마다 건물·녹지 (엔진이 차 주변 칸만 불러와 만들고 멀어지면 지운다)
- cities/paris/extras.js : 파리 전용 코드(개선문, 에펠탑, 오스만 벽·아연 지붕, 파리 거리 소품, 법랑 거리 이름판, 거리 이름 줄임)
"""
import re, sys, os

SRC = 'index.html'
OUT = os.environ.get('OUT', 'paris/index.html')
s = open(SRC, encoding='utf-8').read()


def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n < 1 or (count and n != count):
        sys.exit(f'바꿀 곳을 못 찾음({n}곳): {old[:90]!r}')
    s = s.replace(old, new)


def rx(pat, new, flags=0):
    """정규식으로 바꾼다(버전 숫자처럼 자주 바뀌는 곳)"""
    global s
    s2, n = re.subn(pat, new, s, count=1, flags=flags)
    if n != 1:
        sys.exit(f'바꿀 곳을 못 찾음(정규식): {pat[:90]!r}')
    s = s2


if 'function* buildCityTile(' not in s or 'window.CITY_X' not in s:
    sys.exit('엔진에 칸 불러오기(ENGINE_PLAN 5단계)가 없습니다. 최신 index.html로 돌리세요')

# ---------- 머리말, 글자 ----------
rx(r'content="An open world driving game[^"]*"', 'content="An open world driving game through real central Paris, from the Arc de Triomphe to Notre-Dame, in live Paris time and weather"')
rx(r'<title>[^<]*</title>', '<title>City Arcade: Paris</title>')
# 버전 번호는 배포 세션만 붙인다: 번호는 건드리지 않고 '시험판'이라고만 표시
rep("CITY.label+' · PROTOTYPE '+VERSION", "CITY.label+' · TEST BUILD · BASED ON '+VERSION")

# ---------- 파일 경로: paris/ 폴더에서 한 칸 위 ----------
rep('<script src="lib/three.min.js"></script>', '<script src="../lib/three.min.js"></script>')
rep('<script src="lib/GLTFLoader.js"></script>', '<script src="../lib/GLTFLoader.js"></script>')
rx(r'<!--CITY-LOAD-->.*?<!--/CITY-LOAD-->',
   '<script>window.CITY_ID=\'paris\';window.CITY_DIR=\'../cities/paris/\';</script>\n'
   '<script src="../cities/paris/city.js?v=2"></script>\n<script src="../cities/paris/map.js?v=2"></script>\n<script src="../cities/paris/extras.js?v=2"></script>', re.S)
rep("'sfx/", "'../sfx/", 0)
rep("'crew/'+", "'../crew/'+", 0)

# ---------- 시험용: 경위도로 길 찾기 (자동 테스트가 쓴다) ----------
rep("function navRoute(tx,tz){", "window.__nav=(lo,la)=>{const [x,z]=LL(lo,la);return navRoute(x,z)};\nfunction navRoute(tx,tz){")

os.makedirs(os.path.dirname(OUT) or '.', exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
print('만듦:', OUT, len(s)//1024, 'KB')
