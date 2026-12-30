# 베스 대답 녹음(작업 폴더에서 실행, km/에 Kokoro 모델, 대사는 이 폴더의 A~I.jsonl): 목소리 = bf_isabella 5 : af_nicole 5, 속도 0.88 (docs/BESS_LINES.md '목소리', 2026-12-11 사용자 확정)
# 줄마다 ogg 하나(Opus 24kbps, tools/talk_lines/rec.py와 같은 값), 있으면 건너뜀. python rec.py <몇번째> <모두몇> (SRC=<폴더>로 다른 대사 폴더)
import sys,os,json,glob,subprocess,re,hashlib
import onnxruntime as rt,numpy as np
from kokoro_onnx import Kokoro
H=os.path.dirname(os.path.abspath(__file__));k,n=int(sys.argv[1]),int(sys.argv[2])
o=rt.SessionOptions();o.intra_op_num_threads=1
K=Kokoro.from_session(rt.InferenceSession('km/kokoro-v1.0.onnx',o),'km/voices-v1.0.bin')
V=.5*K.get_voice_style('bf_isabella')+.5*K.get_voice_style('af_nicole')
sys.path.insert(0,H+'/../voice');import frag
SAY=[(r'\bMijin\b','Mee-jin'),(r'\bPilates\b','Pil-ah-tees'),(r'\bNavis\b','Nay-vis'),(r'(?i)\bkimchi\b','Kimchee'),(r'\bKyoto\b','Kee-oh-toe'),(r'\bFukuoka\b','Foo-koo-oh-kah'),(r'\bChopin\b','Show-pan'),(r'(?i)\bcroquet\b','crow-kay'),(r'\bLuxembourgish\b','Luxembourg-ish')]
os.makedirs('ogg',exist_ok=True)
L=sorted({a[0] for f in glob.glob(os.environ.get('SRC',H)+'/[A-I].jsonl') for l in open(f) if l.strip() for a in json.loads(l)['a']})
for i,t in enumerate(L):
    if i%n!=k:continue
    f='ogg/'+hashlib.md5(t.encode()).hexdigest()[:12]+'.ogg'
    if os.path.exists(f):continue
    s=t
    for a,b in SAY:s=re.sub(a,b,s)
    a,sr=(frag.speak if frag.FRG.search(s) else lambda K,s,**o:K.create(s,**o))(K,s,voice=V,speed=.88,lang='en-us')
    a=a/max(1e-3,np.abs(a).max())*.89
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-c:a','libopus','-b:a','24k','-vbr','on','-application','audio','-frame_duration','60','-compression_level','10','-fflags','+bitexact','-flags:a','+bitexact',f+'.t.ogg'],input=a.astype('float32').tobytes(),check=True);os.rename(f+'.t.ogg',f)
print('done',k)
