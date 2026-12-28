# 뜻 모델을 이 대화의 말(A~I의 q)로 다시 가르치기: python finetune.py 5 ft1 → ft1_q.onnx(이것을 mult.onnx로 복사한 뒤 build.cjs). CPU 4개로 약 17분
# 작업 폴더에 e5/fp/(intfloat/multilingual-e5-small의 config.json·model.safetensors), prune.py의 vocab.json, ids.json(node ids.cjs <작업 폴더>). 파이썬에 torch·transformers·onnx·onnxruntime
# 시험 문장(test.jsonl)은 점수 보기에만 쓰고 가르치지 않는다. 2026-12-27: 합친 점수 89.6% → 91.6%
import json,sys,time,random,torch,torch.nn as nn,torch.nn.functional as F
from transformers import AutoModel
T_=json.load(open('e5/paraphrase-multilingual-MiniLM-L12-v2/tokenizer.json'));V=T_['model']['vocab'];L_=[t for t,_ in json.load(open('vocab.json'))];X_={t:i for i,(t,_) in enumerate(V)};keep=[X_[t] for t in L_]   # prune.py가 남긴 낱말만
torch.manual_seed(1);random.seed(1);torch.set_num_threads(4)
J=json.load(open('ids.json'));K=len(J['ids']);EP=int(sys.argv[1]);OUT=sys.argv[2]
m=AutoModel.from_pretrained('e5/fp',torch_dtype=torch.float32);E=m.embeddings.word_embeddings.weight.data[keep];m.embeddings.word_embeddings=nn.Embedding.from_pretrained(E,freeze=False,padding_idx=1);m.config.vocab_size=len(keep)
def pad(b):
    L=max(map(len,b));x=torch.full((len(b),L),1);
    for i,s in enumerate(b):x[i,:len(s)]=torch.tensor(s)
    return x,(x!=1).long()
def enc(b):
    x,a=pad(b);h=m(input_ids=x,attention_mask=a,token_type_ids=torch.zeros_like(x)).last_hidden_state;a=a[...,None].float();return F.normalize((h*a).sum(1)/a.sum(1),dim=-1)
def allenc(S,n=128):
    m.eval();o=sorted(range(len(S)),key=lambda i:len(S[i]));R=torch.zeros(len(S),384)
    with torch.no_grad():
        for i in range(0,len(o),n):R[o[i:i+n]]=enc([S[j] for j in o[i:i+n]])
    m.train();return R
tr=J['train'];te=J['test'];t0=time.time()
X=allenc([s for _,s in tr]);y=torch.tensor([c for c,_ in tr]);mu=X.mean(0);W=torch.zeros(K,384).index_add_(0,y,X-mu);W=nn.Parameter(F.normalize(W,dim=-1));print('처음 뜻',round(time.time()-t0),'초',flush=True)
def test():
    Z=allenc([s for _,s in te]);p=(F.normalize(Z-mu,dim=-1)@F.normalize(W,dim=-1).T).argmax(1).tolist();I=[i for i,(g,_) in enumerate(te) if g];ac=lambda L:round(100*sum(p[i] in te[i][0] for i in L)/len(L),1);return '전체',ac(I),'기존',ac([i for i in I if i<722]),'새것',ac([i for i in I if i>=722]),'반A',ac(I[::2]),'반B',ac(I[1::2])
print(*test(),flush=True)
BS=48;steps=EP*(len(tr)//BS);nd=[p for n,p in m.named_parameters() if p.requires_grad and 'pooler' not in n]
opt=torch.optim.AdamW([{'params':nd,'lr':5e-5},{'params':[W],'lr':2e-3}],weight_decay=.01);sch=torch.optim.lr_scheduler.LambdaLR(opt,lambda s:min(1,(s+1)/200)*max(.02,1-s/steps))
m.train();s=0
for ep in range(EP):
    P=list(range(len(tr)));random.shuffle(P);B=[]
    for i in range(0,len(P),BS*16):  # 길이가 비슷한 것끼리
        c=sorted(P[i:i+BS*16],key=lambda j:len(tr[j][1]));B+=[c[k:k+BS] for k in range(0,len(c),BS)]
    random.shuffle(B);L=0
    for b in B:
        S=[]
        for j in b:
            z=tr[j][1];q=[t for k,t in enumerate(z) if k<3 or k==len(z)-1 or random.random()>.1];S.append(q)
        e=F.normalize(enc(S)-mu,dim=-1);loss=F.cross_entropy(e@F.normalize(W,dim=-1).T*25,y[b],label_smoothing=.05)
        opt.zero_grad();loss.backward();nn.utils.clip_grad_norm_(nd,1);opt.step();sch.step();s+=1;L+=loss.item()
        if s in(20,100):print(s,'/',steps,round(time.time()-t0),'초',flush=True)
    print('바퀴',ep+1,'손실',round(L/len(B),3),round(time.time()-t0),'초',*test(),flush=True);torch.save({'m':m.state_dict(),'W':W.data,'mu':mu},OUT+'.pt')
m.load_state_dict(torch.load(OUT+'.pt')['m']);m.eval()
class W_(nn.Module):
    def __init__(s):super().__init__();s.m=m
    def forward(s,input_ids,attention_mask,token_type_ids):return s.m(input_ids=input_ids,attention_mask=attention_mask,token_type_ids=token_type_ids).last_hidden_state
x=torch.tensor([[0,5,6,7,2],[0,8,9,2,1]]);a=(x!=1).long();ax={0:'b',1:'n'}
torch.onnx.export(W_(),(x,a,torch.zeros_like(x)),OUT+'.onnx',input_names=['input_ids','attention_mask','token_type_ids'],output_names=['last_hidden_state'],dynamic_axes={k:ax for k in['input_ids','attention_mask','token_type_ids','last_hidden_state']},opset_version=14,dynamo=False)
from onnxruntime.quantization import quantize_dynamic,QuantType
quantize_dynamic(OUT+'.onnx',OUT+'_q.onnx',per_channel=True,reduce_range=True,weight_type=QuantType.QInt8,extra_options={'EnableSubgraph':True})
