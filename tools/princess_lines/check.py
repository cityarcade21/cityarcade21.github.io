# 베스 대답 검사: python3 tools/princess_lines/check.py <답 파일> <개수 기준 파일(id, n)>  또는 인자 없이 A~I.jsonl 전체의 겹침 검사
import sys,json,re,glob,os,collections
rd=lambda f:[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()]
bad=[];H=os.path.dirname(os.path.abspath(__file__))
if len(sys.argv)>2:
    A=rd(sys.argv[1]);N={d['id']:d['n'] for d in rd(sys.argv[2])};got={d['id']:len(d['a']) for d in A}
    if len(got)!=len(A):bad.append('같은 id가 두 번')
    for i in N:
        if got.get(i)!=N[i]:bad.append(f'{i}: {got.get(i)}개, 있어야 할 개수 {N[i]}')
    bad+=[f'{i}: 없는 id' for i in got if i not in N]
else:A=[d for f in sorted(glob.glob(H+'/[A-I].jsonl')) for d in rd(f)]
seen=collections.Counter()
for d in A:
    for x in d['a']:
        en,ko=x[0],x[1];seen[en.lower()]+=1;w=len(en.split())
        if not re.fullmatch(r"[A-Za-z0-9 ,.!?'\-:]+",en):bad.append(f"{d['id']}: 영어에 못 쓰는 글자 | {en}")
        if w>18:bad.append(f"{d['id']}: 너무 김 {w}단어 | {en}")
        if not re.search('[가-힣]',ko):bad.append(f"{d['id']}: 한국어 없음 | {ko}")
        if re.search(r'\b(Midori|sponsor|plug|Plaza)\b|미도리|스폰서',en+ko):bad.append(f"{d['id']}: 쓰지 않을 말 | {en}")
        if re.search(r"\b(sh+|psst|hm+|br+|gr+|zz+|ugh|pfft|tsk|\w-\w+)\b",en,re.I) and re.search(r"\b(sh+|psst|hm+|br+r|gr+r|zz+|ugh|pfft|tsk|[A-Za-z]-[A-Za-z]+)\b",en,re.I):bad.append(f"{d['id']}: 소리 조각·더듬기 | {en}")
bad+=[f'겹침 {n}번 | {e}' for e,n in seen.items() if n>1]
print('상황',len(A),'대답',sum(len(d['a']) for d in A),'걸린 것',len(bad));print('\n'.join(bad[:60]))
