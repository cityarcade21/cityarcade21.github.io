
import sys,glob,os
from multiprocessing import Pool
from PIL import Image, ImageFilter, ImageChops
src,dst=sys.argv[1],sys.argv[2];os.makedirs(dst,exist_ok=True)
def one(f):
    im=Image.open(f).convert('RGB');w,h=im.size
    sm=im.resize((w//4,h//4),Image.BILINEAR).point(lambda v:0 if v<170 else min(255,int((v-170)*2.5)))
    glow=sm.filter(ImageFilter.GaussianBlur(8)).resize((w,h),Image.BILINEAR)
    wide=sm.filter(ImageFilter.GaussianBlur(26)).resize((w,h),Image.BILINEAR).point(lambda v:int(v*.5))
    ImageChops.screen(ImageChops.screen(im,glow),wide).save(os.path.join(dst,os.path.basename(f)),quality=94)
if __name__=='__main__':
    fs=sorted(glob.glob(src+'/f*.jpg'))
    with Pool(4) as p:p.map(one,fs,chunksize=8)
    print('post',len(fs))
