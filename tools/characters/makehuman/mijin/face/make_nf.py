# 유진 몸용 얼굴 씌우기 도구 만들기(리아 세션 방식): python3 make_nf.py <저장 nf.py>
# tools/midori_newface.py를 유진 몸 값(eugene/body.json)·유진 키에 맞는 높이로 바꾼 복사본을 만든다.
# 쓰는 법: FACE18=1 python3 -I nf.py <mpfb/data> 40 <표정 뺀 유진 모델.json> <저장.json>
import sys,os
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../../..'))
s=open(R+'/tools/midori_newface.py').read()
def r(a,b):
    global s;assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
r("R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')","R=%r"%R)
r("R+'/tools/midori_fit/midori_targets.json'","R+'/tools/characters/makehuman/eugene/body.json'")
r("hm=GP[:,1]>6.3","hm=GP[:,1]>5.73")
r("np.arange(5.6,7.8,.05)","np.arange(4.91,7.1,.05)")
r("sm((y-5.8)/.4)","sm((y-5.10)/.5)")
r("hv=np.where(y>5.6)[0]","hv=np.where(y>4.91)[0]")
open(sys.argv[1],'w').write(s)
