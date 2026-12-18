import sys,json,multiprocessing
W,FT,K=sys.argv[1:4];N=json.load(open(W+'/pickN.json'))
class P:
    def __init__(s,*a):pass
    def __enter__(s):return s
    def __exit__(s,*a):pass
    def map(s,f,r,chunksize=1):return [f(n) for n in N]
multiprocessing.Pool=P
sys.path.insert(0,K);import blackred;blackred.compose('B',W,FT)
