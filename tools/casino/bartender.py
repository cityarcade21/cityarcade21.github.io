# 음료바 바텐더(2026-12-06 사용자 선택): 예전 Kay 파일 Female_Adult_01.glb의 옷 색만 바꿔 Female_Adult_01_bartender.glb로 저장
# 분홍 재킷→흰색, 가슴 안쪽(검붉은 V)→검정, 청바지→검정, 부츠→검정. GLB 안의 몸 그림(image 0)만 바꿔 끼우고 나머지 바이트는 그대로 둔다
# 실행: python3 tools/casino/bartender.py casino/models/Female_Adult_01.glb casino/models/Female_Adult_01_bartender.glb
import sys,json,struct,io,numpy as np
from PIL import Image
d=open(sys.argv[1],'rb').read()
L=struct.unpack('<I',d[12:16])[0];j=json.loads(d[20:20+L]);b0=20+L;BL=struct.unpack('<I',d[b0:b0+4])[0];binc=d[b0+8:b0+8+BL]
bv=j['bufferViews'][j['images'][0]['bufferView']];o=bv.get('byteOffset',0);n=bv['byteLength']
im=Image.open(io.BytesIO(binc[o:o+n])).convert('RGB');a=np.asarray(im).astype(float)
H,S,V=[c for c in np.moveaxis(np.asarray(im.convert('HSV')).astype(float)/255,-1,0)];H=H*360
yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]]
def tint(m,t,lo=.55,hi=1.25,k=1.):
  Lm=a.mean(-1);mu=Lm[m].mean();f=np.clip(1+(Lm/mu-1)*k,lo,hi)
  for c in range(3):a[...,c]=np.where(m,np.clip(t[c]*f,0,255),a[...,c])
pinkish=((H>300)|(H<25))&(S>.25)&(V>.3)
skin=(H>=12)&(H<=45)&(S>.15)&(S<.75)&(V>.45)&~(pinkish&(S>.35)&(H<12))
jacket=pinkish&~skin
inner=((H>300)|(H<25))&(S>.3)&(V<=.42)&(yy>240)&(yy<320)&(xx>190)&(xx<320)
jeans=(yy<205)&((xx<170)|(xx>340))&(V>.03)
boots=(yy>360)&(V<.35)&(S<.4)&~inner
tint(jacket&~inner,(236,232,226),.7,1.08,.5);tint(inner,(26,24,28));tint(jeans,(30,28,32));tint(boots,(22,20,22))
out=io.BytesIO();Image.fromarray(a.astype('uint8')).save(out,'JPEG',quality=88);nb=out.getvalue()
pad=lambda x:x+b'\0'*((-len(x))%4)
nb=pad(nb);delta=len(nb)-n
newbin=binc[:o]+nb+binc[o+n:]
for v in j['bufferViews']:
  if v.get('buffer',0)==0 and v.get('byteOffset',0)>o:v['byteOffset']+=delta
  e=v.get('extensions',{}).get('EXT_meshopt_compression')
  if e and e.get('buffer',0)==0 and e.get('byteOffset',0)>o:e['byteOffset']+=delta
bv['byteLength']=len(nb)
j['buffers'][0]['byteLength']=len(newbin)
newbin=pad(newbin);js=json.dumps(j,separators=(',',':')).encode();js+=b' '*((-len(js))%4)
glb=b'glTF'+struct.pack('<II',2,12+8+len(js)+8+len(newbin))+struct.pack('<I',len(js))+b'JSON'+js+struct.pack('<I',len(newbin))+b'BIN\0'+newbin
open(sys.argv[2],'wb').write(glb);Image.fromarray(a.astype('uint8')).save('/tmp/claude-0/s/335289650246/scratchpad/bar/bt.jpg')
print('ok',len(glb))
