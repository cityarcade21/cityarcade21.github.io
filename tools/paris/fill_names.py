"""이름 빈 차도 채우기 (파리 지도 cities/paris/map.js).

BD TOPO에는 원형 교차로의 일부 조각처럼 이름 칸이 빈 도로가 있다(예: 개선문을 도는 Place Charles de Gaulle 12조각 중 7조각).
그러면 게임 위치 표시가 " & Av. de Wagram"처럼 앞이 빈다.
규칙: 이름 빈 차도의 양 끝에서 '거의 곧게 이어지는'(꺾임 35도 이하) 차도를 따라가 처음 만나는 이름이 양쪽 다 같으면 그 이름을 붙인다.
옆에서 들어오는 길(개선문에 모이는 애비뉴들)은 꺾임이 커서 고르지 않는다.

쓰는 법
  python3 tools/paris/fill_names.py cities/paris/map.js        # map.js를 고쳐 쓴다
  build_game_map.py도 map.js를 쓰기 전에 fill(D)를 부른다
"""
import json, math, sys

MAX_TURN = 35      # 도
MAX_WALK = 12      # 이름 빈 조각을 몇 개까지 따라갈지


def fill(D):
    N = D['nodes']; names = D['names']; E = D['edges']
    empty = names.index('') if '' in names else None
    if empty is None: return 0
    pt = lambda i: (N[2 * i], N[2 * i + 1])

    def poly(e):
        return [pt(e[0])] + [(e[k], e[k + 1]) for k in range(7, len(e), 2)] + [pt(e[1])]

    P = [poly(e) for e in E]
    at = {}
    for i, e in enumerate(E):
        if not e[6]: continue                     # 차도만
        at.setdefault(e[0], []).append(i); at.setdefault(e[1], []).append(i)

    def leave_dir(i, node):
        """node에서 edge i로 나가는 방향(단위벡터)"""
        p = P[i]
        a, b = (p[0], p[1]) if E[i][0] == node else (p[-1], p[-2])
        dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz) or 1
        return dx / L, dz / L

    def other(i, node): return E[i][1] if E[i][0] == node else E[i][0]

    def walk(i, node):
        """edge i의 끝 node에서 곧게 이어지는 길을 따라가 처음 만나는 이름 번호"""
        seen = {i}
        for _ in range(MAX_WALK):
            ix, iz = leave_dir(i, node)               # node에서 i 쪽으로 나가는 방향 → 들어오는 방향은 반대
            best, bc = None, math.cos(math.radians(MAX_TURN))
            for j in at.get(node, []):
                if j in seen: continue
                jx, jz = leave_dir(j, node)
                c = -(ix * jx + iz * jz)              # i에서 들어와 j로 나갈 때의 곧음
                if c > bc: best, bc = j, c
            if best is None: return None
            if E[best][4] != empty: return E[best][4]
            seen.add(best); node = other(best, node); i = best
        return None

    n = 0
    for i, e in enumerate(E):
        if not e[6] or e[4] != empty: continue
        a = walk(i, e[0]); b = walk(i, e[1])
        if a is not None and a == b:
            e[4] = a; n += 1
    return n


if __name__ == '__main__':
    fn = sys.argv[1]
    s = open(fn, encoding='utf-8').read()
    head = s[:s.index('window.CITY_MAP=') + len('window.CITY_MAP=')]
    D = json.loads(s[len(head):].rstrip().rstrip(';'))
    n = fill(D)
    open(fn, 'w', encoding='utf-8').write(head + json.dumps(D, separators=(',', ':'), ensure_ascii=False) + ';\n')
    print('이름 채운 차도', n)
