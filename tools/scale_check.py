#!/usr/bin/env python3
"""인물 배율 점검 (2026-12-18 룸1009호13, 사용자 "다신 이런 식 안 하도록" → 재발 방지 3).

인물 키·몸 치수·화면 키 차이를 배율로 맞추지 않는다(CLAUDE.md). 이 도구는 저장소에서
다섯 인물(케이·세리나·베스·메이·미도리)에 1이 아닌 배율이 붙은 곳을 찾아 줄 번호와 함께 알린다.
배포 요청 전에 돌린다. 찾은 것이 있으면 끝 코드 1.

쓰는 법:  python3 tools/scale_check.py

찾는 것
 1) tools/body_size.py 인물 표(PEOPLE)의 게임 배율이 1.0이 아닌 인물
 2) 화면 코드(.html·.js)에서 인물 이름·표시(midori, mayparker, MDR, MAY, ember, SER, bess, BESS, kay) 뒤에
    "? 숫자" 또는 "=== '인물' ? 숫자" 꼴로 1이 아닌 수가 붙은 곳(배율 고르기), 그리고 같은 줄의 setScalar(1이 아닌 수)
 lib/·cities/·tiles/ 와 큰 데이터 파일은 건너뜀.
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = {'lib', 'cities', 'tiles', '.git', 'node_modules', 'sfx', 'img'}
NAMES = r"(?:midori|mayparker|MDR|MAY|ember|SER|bess|BESS|kay)"
# 인물 표시 뒤 "?숫자" (삼항 배율): 예) MDR?1.05 / M.ch==='midori'?1.05
PICK = re.compile(NAMES + r"['\"]?\s*\?\s*([0-9]*\.?[0-9]+)")
SETS = re.compile(r"setScalar\(\s*([0-9]*\.?[0-9]+)\s*\)")


def num_is_scale(v):
    try:
        x = float(v)
    except ValueError:
        return False
    return 0.8 <= x <= 1.25 and abs(x - 1) > 1e-6   # 인물 크기로 쓸 만한 범위에서 1이 아닌 값


def check_people(found):
    p = os.path.join(ROOT, 'tools', 'body_size.py')
    if not os.path.exists(p):
        return
    for i, line in enumerate(open(p, encoding='utf-8'), 1):
        m = re.match(r"\s*'(\w+)':\s*\(.*?,\s*([0-9.]+)\s*,\s*'([^']+)'", line)
        if m and abs(float(m.group(2)) - 1) > 1e-6:
            found.append(f"tools/body_size.py:{i}  {m.group(3)}({m.group(1)}) 게임 배율 {m.group(2)}")


def check_code(found):
    for dp, dns, fns in os.walk(ROOT):
        dns[:] = [d for d in dns if d not in SKIP_DIRS]
        for fn in fns:
            if not fn.endswith(('.html', '.js')):
                continue
            p = os.path.join(dp, fn)
            if os.path.getsize(p) > 3_000_000:
                continue
            rel = os.path.relpath(p, ROOT)
            for i, line in enumerate(open(p, encoding='utf-8', errors='ignore'), 1):
                if not re.search(NAMES, line):
                    continue
                # 배율 고르기만: 바로 앞 40글자 안에 배율 이름(sc·SC·scale·Scalar)이 있을 때(예: hipK=c==='bess'?1.15 같은 춤 세기는 빼기)
                for m in PICK.finditer(line):
                    if num_is_scale(m.group(1)) and re.search(r'(?i)sc\b|scale|scalar|\bsc\w*\s*=', line[max(0, m.start() - 40):m.start()]):
                        found.append(f"{rel}:{i}  {m.group(0)}")
                # 인물 이름이 있는 줄의 setScalar(1이 아닌 수)
                for m in SETS.finditer(line):
                    if num_is_scale(m.group(1)) and re.search(NAMES, line[max(0, m.start() - 80):m.start()]):
                        found.append(f"{rel}:{i}  {m.group(0)}")


def main():
    found = []
    check_people(found)
    check_code(found)
    if not found:
        print('배율 점검: 다섯 인물 모두 1 — 문제 없음')
        return 0
    print('배율 점검: 1이 아닌 인물 배율 %d곳 (CLAUDE.md "인물 크기를 배율로 맞추지 않는다")' % len(found))
    for f in found:
        print('  ' + f)
    return 1


if __name__ == '__main__':
    sys.exit(main())
