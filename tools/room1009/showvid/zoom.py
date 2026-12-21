import subprocess,sys
from PIL import Image
out=sys.argv[1];rows=[]
for spec in sys.argv[2:]:
  i,a,b=spec.split(':');a=float(a);b=float(b);ims=[]
  for k in range(12):
    t=a+k*(b-a)/11;subprocess.run(['ffmpeg','-loglevel','error','-y','-ss',f'{t:.2f}','-i',f's_{i}.mp4','-frames:v','1','-vf','crop=330:380:30:380,scale=110:-1','q.png']);ims.append(Image.open('q.png').copy())
  rows.append(ims)
w,h=rows[0][0].size;W=Image.new('RGB',(w*12,h*len(rows)))
for r,ims in enumerate(rows):
  for c,x in enumerate(ims):W.paste(x,(c*w,r*h))
W.save(out)
