import subprocess,json,numpy as np,sys
import os;L=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scenes.json')));NM={'kay':'K','midori':'Midori','mayparker':'May'}
TY={'skirt':'skirt','pants':'pants','nboob':'nude','nbutt':'nude'}
order=['k1','k2','k7','k3','k4','k8','k5','k6','m1','m2','m3','m4','m8','m5','m6','y1','y2','y3','y4','y9','y5','y6']
C={c['id']:c for c in L};outs=[]
for i in order:
  c=C[i];f=f's_{i}.mp4'
  subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f,'-vf','fps=10,crop=390:70:0:770','-f','rawvideo','-pix_fmt','gray','raw.bin'])
  a=np.fromfile('raw.bin',np.uint8).reshape(-1,70,390);cc=(a[:,:,60:330]>225).sum((1,2));ee=(a[:,:,0:30]>200).sum((1,2))
  on=np.where((cc>300)&(cc<3000)&(ee==0))[0];t0,t1=on[0]/10,on[-1]/10
  G={'nboob':5.6,'nbutt':8.0}.get(c['type'],11.6)
  d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
  s=max(0,t0-.3);e=min(d,max(t1,t0+G)+.4)
  lab=f"{NM[c['char']]} · {TY[c['type']]}"
  subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',f'{s:.2f}','-to',f'{e:.2f}','-i',f,'-vf',f"drawtext=fontfile=/usr/share/fonts/opentype/unifont/unifont.otf:text='{lab}':x=16:y=16:fontsize=26:fontcolor=white:box=1:boxcolor=black@0.5:boxborderw=8,fps=25",'-af','afade=t=in:d=0.1','-c:v','libx264','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','44100','-ac','2',f'tr_{i}.mp4'],check=True)
  outs.append(f'tr_{i}.mp4')
open('list.txt','w').write(''.join(f"file '{o}'\n" for o in outs))
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','list.txt','-c','copy',sys.argv[1]],check=True);print('ok',sys.argv[1])
