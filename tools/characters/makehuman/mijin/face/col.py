import sys,numpy as np;from PIL import Image
e=np.asarray(Image.open('/home/user/cityarcade21.github.io/chars/eugene/hair.png').convert('RGBA')).astype(float);E=e[e[...,3]>128][:,:3];lo,hi=np.percentile(E,[5,95],axis=0)
for f in sys.argv[1:]:
    m=np.asarray(Image.open(f).convert('RGBA')).astype(float);l=m[...,:3].mean(2);a,b=np.percentile(l[m[...,3]>128],[5,95])
    m[...,:3]=lo+(hi-lo)*np.clip((l-a)/(b-a+1e-6),0,1)[...,None];Image.fromarray(m.astype('uint8')).save(f)
