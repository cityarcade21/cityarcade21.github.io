# 새 로비 손님 만들기(2026-12-10 사용자 선택 1: 추천 10명, 시안 docs/mockups/casino_new_guests.png)
# 실행(저장소 맨 위): python3 tools/casino/new_guests.py <작업폴더>  → 작업폴더에 <이름>.fbx·_body.jpg·_head.jpg·_opacity.png, casino/models/nm/에 굴곡·광택 그림
# 그다음 작업폴더에서 tools/casino/conv2.html(three@0.128 node_modules 필요)·conv2.js로 GLB, gltf-transform meshopt → casino/models/<이름>.glb
# Rocketbox: /home/user/microsoft/microsoft-rocketbox (git clone --filter=blob:none --sparse --depth 1, 파일은 git show로 하나씩 꺼냄)
import sys,os,io,subprocess,numpy as np
from PIL import Image,ImageOps,ImageFilter
RB='/home/user/microsoft/microsoft-rocketbox';out=sys.argv[1];os.makedirs(out,exist_ok=True)
NEW=['Female_Adult_02','Female_Adult_05','Female_Adult_14','Female_Adult_15','Female_Adult_17','Male_Adult_03','Male_Adult_04','Male_Adult_08','Male_Adult_10','Male_Adult_14']
src=open(os.path.dirname(__file__)+'/face_fix.py').read();exec(src[:src.index('import io,os,sys,glob')])  # edit(): skin smoothing + make-up, same as the other people
def blob(p):return subprocess.check_output(['git','-C',RB,'show','HEAD:'+p])
for n in NEW:
  d='Assets/Avatars/Adults/'+n;fs=subprocess.check_output(['git','-C',RB,'ls-tree','-r','--name-only','HEAD',d]).decode().split()
  t=lambda k,m='RGB':Image.open(io.BytesIO(blob([f for f in fs if f.endswith('_%s.tga'%k)][0]))).convert(m).resize((512,512),Image.LANCZOS)
  open(out+'/'+n+'.fbx','wb').write(blob(d+'/Export/'+n+'.fbx'))
  t('body_color').save(out+'/'+n+'_body.jpg',quality=88)
  c,hn=edit(t('head_color'),t('head_normal'),2 if n.startswith('Male') else 3);c.save(out+'/'+n+'_head.jpg',quality=88)
  (t('opacity_color','RGBA') if any(f.endswith('_opacity_color.tga') for f in fs) else Image.new('RGBA',(4,4),(0,0,0,0))).save(out+'/'+n+'_opacity.png')
  rough=lambda k:Image.fromarray(np.clip(255-np.asarray(t(k+'_specular').convert('L')).astype(float)*5,100,255).astype('uint8'))
  N='casino/models/nm/'+n
  ImageOps.flip(t('body_normal')).save(N+'_body_n.jpg',quality=82);ImageOps.flip(hn).save(N+'_head_n.jpg',quality=82)
  ImageOps.flip(rough('body')).save(N+'_body_r.jpg',quality=82);ImageOps.flip(rough('head')).save(N+'_head_r.jpg',quality=82);print(n,'ok',flush=True)
