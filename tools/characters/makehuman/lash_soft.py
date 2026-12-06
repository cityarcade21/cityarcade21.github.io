# Soft brown, 30% lighter eyelashes (lighter "eyeliner" look): lash02.png -> lash02s.png
import sys,numpy as np
from PIL import Image
im=np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(float)
im[...,:3]=im[...,:3]*0.3+np.array([95,70,55])*0.7; im[...,3]*=0.7
Image.fromarray(im.clip(0,255).astype(np.uint8),'RGBA').save(sys.argv[2])
