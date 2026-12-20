# 옛 미도리 얼굴 후보 18가지(A~R) 값 꺼내기 — 새 인물에는 face18.json(서로 완전히 다른 18가지)을 씀(스킬 face-new)(2026-12-19 사용자 "18가지 방법을 얼굴새로만들기 스킬로 저장", 스킬 face-new)
# 값 원본은 tools/midori_newface.py 의 C 한 곳뿐(여기에 옮겨 적지 않음). 이름은 그 파일의 '# <문자> <이름>:' 주석에서 읽음
# python3 face_presets.py [저장.json]   → {"names":{A:이름…}, "C":{A:{조절값:값…}…}} (eyes/cheek 좌우는 l-·r-로 풀어 둠)
import re,json,os,sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../..')
s=open(R+'/tools/midori_newface.py').read()
a=s.index('\nC={')+1;b=s.index('\n}',a)+2;src=s[a:b]
names=dict(re.findall(r"#\s*([A-Z])\s+([^:：\n]+)[:：]",src))
def lr(d):
    o={}
    for k,v in d.items():
        x,y=k.split('/')
        if x in('eyes','cheek') and not y.startswith(('l-','r-')):o[x+'/l-'+y]=v;o[x+'/r-'+y]=v
        else:o[k]=v
    return o
ns={};exec(src,{'lr':lr},ns)
out=dict(names=names,C=ns['C'])
if len(sys.argv)>1:json.dump(out,open(sys.argv[1],'w'),indent=1,ensure_ascii=False)
for k in sorted(out['C']):print(k,names.get(k,''))
