import subprocess,sys
from PIL import Image
ids=sys.argv[2:];out=sys.argv[1];rows=[]
for i in ids:
  f=f's_{i}.mp4';d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
  ims=[]
  for k in range(16):
    t=5+k*(d-6)/15;subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',f'{t:.2f}','-i',f,'-frames:v','1','-vf','crop=390:620:0:200,scale=72:-1','q.png']);ims.append(Image.open('q.png').copy())
  rows.append(ims)
w,h=rows[0][0].size;W=Image.new('RGB',(w*16,h*len(rows)))
for r,ims in enumerate(rows):
  for c,x in enumerate(ims):W.paste(x,(c*w,r*h))
W.save(out)
