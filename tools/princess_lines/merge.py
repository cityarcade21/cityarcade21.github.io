# 처음 한 번: 미도리의 질문(tools/talk_lines)과 새로 쓴 베스의 대답을 합쳐 A~I.jsonl, test.jsonl을 만든다. python3 merge.py <글 폴더>(<글자>.out.jsonl, .q.jsonl, .test.jsonl)
import sys,json,os,re
H=os.path.dirname(os.path.abspath(__file__));T=H+'/../talk_lines/';W=sys.argv[1]+'/'
rd=lambda f:[json.loads(l) for l in open(f,encoding='utf-8') if l.strip()] if os.path.exists(f) else []
me=lambda t:t.replace('미도리','베스')   # 둘 다 받침이 없어 조사가 그대로다
# B·F에서 그대로 둔 상황에 남은 미도리만의 질문은 뺀다
ONLY=re.compile('일본|후쿠오카|딜러|카지노|호텔|플라자|킥복싱|발차기|바느질|바늘|가위|디자인|디자이너|패션|검은|까만|초록|스폰서|투잡|필라테스|이탈리아|블랙잭')
seen={};test={}
for f in 'ABCDEFGHI':
    A={d['id']:d['a'] for d in rd(W+f+'.out.jsonl')};Q={d['id']:d['q'] for d in rd(W+f+'.q.jsonl')}
    for d in rd(W+f+'.test.jsonl'):test.setdefault(d['id'],[]).append(d['t'])
    out=[]
    for d in rd(T+f+'.jsonl'):
        d['a']=A[d['id']];q=[]
        for x in Q.get(d['id']) or [me(x) for x in d['q'] if f not in 'BF' or d['id'] in ('b_casino','b_bess') or not ONLY.search(x)]:
            k=re.sub(r'\s','',x)
            if k in seen and seen[k]!=d['id']:print('두 상황에 같은 질문',seen[k],d['id'],x);continue
            if k not in seen:seen[k]=d['id'];q.append(x)
        if d['q']:d['q']=q
        out.append(d)
    open(H+f'/{f}.jsonl','w',encoding='utf-8').write(''.join(json.dumps(d,ensure_ascii=False)+'\n' for d in out))
new=set(test);out=[]
for d in rd(T+'test.jsonl'):
    ids=[] if not d.get('id') else [d['id']] if isinstance(d['id'],str) else d['id'];hit=[i for i in ids if i in new]
    if hit:
        rest=[i for i in ids if i not in new]
        if test[hit[0]]:out.append({**d,'id':hit[0],'t':test[hit[0]].pop(0)})
        continue
    d['t']=me(d['t']);out.append(d)
open(H+'/test.jsonl','w',encoding='utf-8').write(''.join(json.dumps(d,ensure_ascii=False)+'\n' for d in out));print('시험',len(out),'새 문장',sum(map(len,test.values())),'개 남음')
