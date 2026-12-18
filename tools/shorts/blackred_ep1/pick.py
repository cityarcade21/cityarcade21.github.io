import json,sys
W=sys.argv[1];T=json.load(open(W+'/tl.json'));A=json.load(open(W+'/anim.json'))
N=[round((s+min(D-0.25,0.15+V*0.8))*24) for s,D,V in zip(T['st'],T['D'],T['V'])]
json.dump([A[n] for n in N],open(W+'/pick.json','w'));json.dump(N,open(W+'/pickN.json','w'));print(N)
