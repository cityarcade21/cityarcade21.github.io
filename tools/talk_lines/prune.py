# 뜻 모델 줄이기: Xenova/multilingual-e5-small의 model_quantized.onnx에서 한국어·짧은 영어 낱말만 남긴다 → mult.onnx, vocab.json. 낱말표는 같은 XLM-R을 쓰는 paraphrase-multilingual-MiniLM-L12-v2 것
import sys,json,onnx,numpy as np,unicodedata
from onnx import numpy_helper as H
T=json.load(open('e5/paraphrase-multilingual-MiniLM-L12-v2/tokenizer.json'));V=T['model']['vocab']
print(T['model']['type'],T['normalizer'] and T['normalizer'].get('type'),T['pre_tokenizer'],T['post_processor']['type'],len(V),V[:6])
def ok(t):
    return all(c=='▁' or ord(c)<128 or 0xAC00<=ord(c)<=0xD7A3 or 0x3131<=ord(c)<=0x3163 for c in t)
keep=[0,1,2,3]+[i for i,(t,_) in enumerate(V) if i>3 and ok(t) and (any(ord(c)>=0x3131 for c in t) or i<30000 and len(t)<=9 or len(t.strip('▁'))<=1)]
print('keep',len(keep))
json.dump([[V[i][0],round(V[i][1],3)] for i in keep],open('vocab.json','w'),ensure_ascii=False,separators=(',',':'))
for n in ['multilingual-e5-small']:
    m=onnx.load(f'e5/{n}/model_quantized.onnx');c=0
    for t in m.graph.initializer:
        if len(t.dims)==2 and t.dims[0]>200000:
            a=H.to_array(t);print(n,t.name,a.shape,a.dtype);t.CopyFrom(H.from_array(a[keep],t.name));c+=1
    assert c==1
    onnx.save(m,f'{n[:4]}.onnx');print([i.name for i in m.graph.input],[o.name for o in m.graph.output])
