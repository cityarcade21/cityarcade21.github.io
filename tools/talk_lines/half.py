# 뜻 모델을 절반(12층 → 6층)으로: 작업 폴더에서 python half.py <바퀴> <이름> [이어서 할 .pt] → 이름.pt(바퀴마다), 이름_q.onnx(mult.onnx로 복사하고 emb.key를 지운 뒤 build.cjs → eval.cjs)
# talk/lines/model.bin에서 6층을 골라, 12층일 때의 뜻을 본떠 가르친다. 낱말표는 고정. 작업 폴더에 ids.json(node ids.cjs <작업 폴더>), e5/fp/config.json(intfloat/multilingual-e5-small). 파이썬에 torch·transformers·onnx·onnxruntime
# CPU 4개로 한 바퀴 약 2분 20초. 시험 문장은 점수 보기에만 쓴다. TRY=5를 주면 5걸음만(돌아가는지 보기)
import json,os,sys,time,random,torch,torch.nn as nn,torch.nn.functional as F,onnx,numpy as np
from onnx import numpy_helper as H
from transformers import AutoConfig,AutoModel
torch.manual_seed(1);random.seed(1);torch.set_num_threads(4);EP=int(sys.argv[1]);OUT=sys.argv[2]
G=onnx.load(os.path.dirname(os.path.abspath(__file__))+'/../../talk/lines/model.bin').graph;I={t.name:H.to_array(t) for t in G.initializer}
def dq(n):
    b=n[:-10];s=I[b+'_scale'].astype('f4');z=I[b+'_zero_point'].astype('f4');return (I[n].astype('f4')-z)*s
sd={k[2:]:torch.tensor(v) for k,v in I.items() if k.startswith('m.') and not k.endswith(('_scale','_point','_quantized'))}
for n in G.node:
    if n.op_type=='MatMulInteger':sd[n.name[3:].replace('/MatMul_quant','').replace('/','.')+'.weight']=torch.tensor(dq(n.input[1])).T.contiguous()
sd['embeddings.word_embeddings.weight']=torch.tensor(dq('m.embeddings.word_embeddings.weight_quantized'))
for n in ('token_type_embeddings','position_embeddings'):
    k=f'm.embeddings.{n}.weight_quantized'
    if k in I:sd[f'embeddings.{n}.weight']=torch.tensor(dq(k))
c=AutoConfig.from_pretrained('e5/fp');c.vocab_size=18358;m=AutoModel.from_config(c,attn_implementation='sdpa');print(m.load_state_dict(sd,strict=False),flush=True)
J=json.load(open('ids.json'));tr=[s for _,s in J['train']];te=[s for _,s in J['test']];y=torch.tensor([c for c,_ in J['train']]);K=int(y.max())+1
def enc(b):
    L=max(map(len,b));x=torch.full((len(b),L),1)
    for i,s in enumerate(b):x[i,:len(s)]=torch.tensor(s)
    a=(x!=1).long();h=m(input_ids=x,attention_mask=a,token_type_ids=torch.zeros_like(x)).last_hidden_state;a=a[...,None].float();return F.normalize((h*a).sum(1)/a.sum(1),dim=-1)
def allenc(S,n=128):
    m.eval();o=sorted(range(len(S)),key=lambda i:len(S[i]));R=torch.zeros(len(S),384)
    with torch.no_grad():
        for i in range(0,len(o),n):R[o[i:i+n]]=enc([S[j] for j in o[i:i+n]])
    m.train();return R
X=allenc(tr);mu=X.mean(0);T=F.normalize(X-mu,dim=-1);Tt=F.normalize(allenc(te)-mu,dim=-1);print('12층 뜻 만듦',flush=True)
def cos():return round(float((F.normalize(allenc(te)-mu,dim=-1)*Tt).sum(1).mean()),3)
m.encoder.layer=nn.ModuleList([m.encoder.layer[i] for i in (0,2,4,7,9,11)]);m.config.num_hidden_layers=6
if len(sys.argv)>3:m.load_state_dict(torch.load(sys.argv[3]))
print('6층 처음',cos(),flush=True)
W=torch.zeros(K,384).index_add_(0,y,T);W=nn.Parameter(F.normalize(W,dim=-1));BS=48;steps=EP*(len(tr)//BS);nd=[p for n,p in m.named_parameters() if 'pooler' not in n and 'word_emb' not in n]
m.embeddings.word_embeddings.weight.requires_grad_(False)
opt=torch.optim.AdamW([{'params':nd,'lr':2e-4},{'params':[W],'lr':1e-3}],weight_decay=.01);sch=torch.optim.lr_scheduler.LambdaLR(opt,lambda s:min(1,(s+1)/150)*max(.02,1-s/steps));t0=time.time();s=0
for ep in range(EP):
    P=list(range(len(tr)));random.shuffle(P);B=[]
    for i in range(0,len(P),BS*16):
        q=sorted(P[i:i+BS*16],key=lambda j:len(tr[j]));B+=[q[k:k+BS] for k in range(0,len(q),BS)]
    random.shuffle(B);B=B[:int(os.environ.get('TRY',len(B)))];L=0
    for b in B:
        S=[[t for k,t in enumerate(tr[j]) if k<3 or k==len(tr[j])-1 or random.random()>.05] for j in b];e=F.normalize(enc(S)-mu,dim=-1)
        loss=8*(1-(e*T[b]).sum(1)).mean()+.5*F.cross_entropy(e@F.normalize(W,dim=-1).T*25,y[b],label_smoothing=.05)
        opt.zero_grad();loss.backward();nn.utils.clip_grad_norm_(nd,1);opt.step();sch.step();s+=1;L+=loss.item()
        if s in(20,100):print(s,'/',steps,round(time.time()-t0),'초',flush=True)
    print('바퀴',ep+1,'손실',round(L/len(B),3),round(time.time()-t0),'초 닮음',cos(),flush=True);torch.save(m.state_dict(),OUT+'.pt')
m.eval()
class W_(nn.Module):
    def __init__(s):super().__init__();s.m=m
    def forward(s,input_ids,attention_mask,token_type_ids):return s.m(input_ids=input_ids,attention_mask=attention_mask,token_type_ids=token_type_ids).last_hidden_state
x=torch.tensor([[0,5,6,7,2],[0,8,9,2,1]]);a=(x!=1).long();ax={0:'b',1:'n'};N=['input_ids','attention_mask','token_type_ids','last_hidden_state']
torch.onnx.export(W_(),(x,a,torch.zeros_like(x)),OUT+'.onnx',input_names=N[:3],output_names=N[3:],dynamic_axes={k:ax for k in N},opset_version=14,dynamo=False)
from onnxruntime.quantization import quantize_dynamic,QuantType
quantize_dynamic(OUT+'.onnx',OUT+'_q.onnx',per_channel=True,reduce_range=True,weight_type=QuantType.QInt8,extra_options={'EnableSubgraph':True});print('끝',flush=True)
