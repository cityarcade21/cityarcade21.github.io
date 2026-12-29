# 미도리 대답 녹음(작업 폴더에서 실행, km/에 Kokoro 모델, 대사는 이 폴더의 A~I.jsonl): midori_lines.py와 같은 목소리(af_jessica 0.9 en-us). 줄마다 ogg 하나(Opus 24kbps, 2026-12-29 사용자가 A~D 가운데 C를 고름), 있으면 건너뜀. python rec.py <몇번째> <모두몇>
import sys,os,json,glob,subprocess,re,hashlib
import onnxruntime as rt,numpy as np
from kokoro_onnx import Kokoro
H=os.path.dirname(os.path.abspath(__file__))
k,n=int(sys.argv[1]),int(sys.argv[2])
o=rt.SessionOptions();o.intra_op_num_threads=1
K=Kokoro.from_session(rt.InferenceSession('km/kokoro-v1.0.onnx',o),'km/voices-v1.0.bin')
import importlib.util
sp=importlib.util.spec_from_file_location('m',H+'/../voice/midori_lines.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
sys.path.insert(0,H+'/../voice');import frag   # Shh 같은 조각을 철자로 읽지 않게
os.makedirs('ogg',exist_ok=True)
L=sorted({a[0] for f in glob.glob(H+'/[A-I].jsonl') for l in open(f) if l.strip() for a in json.loads(l)['a']})
for i,t in enumerate(L):
    if i%n!=k:continue
    f='ogg/'+hashlib.md5(t.encode()).hexdigest()[:12]+'.ogg'
    if os.path.exists(f):continue
    s=m.SAYAS.get(t,t);s=re.sub(r'\bMijin\b','Mee-jin',s);s=re.sub(r'\bPilates\b','Pil-ah-tees',s);s=re.sub(r'\bNavis\b','Nay-vis',s)
    a,sr=(frag.speak if frag.FRG.search(s) else lambda K,s,**o:K.create(s,**o))(K,s,voice='af_jessica',speed=.9,lang='en-us')
    a=a/max(1e-3,np.abs(a).max())*.89
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-c:a','libopus','-b:a','24k','-vbr','on','-application','audio','-frame_duration','60','-compression_level','10','-fflags','+bitexact','-flags:a','+bitexact',f+'.t.ogg'],input=a.astype('float32').tobytes(),check=True);os.rename(f+'.t.ogg',f)
print('done',k)
