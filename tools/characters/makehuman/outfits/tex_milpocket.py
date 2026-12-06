# 밀리터리 야상 주머니 그리기(2026-12-06 K 의상 9): tex_shirt.py로 만든 그림 위에 가슴·아래 주머니 4개(뚜껑 포함). python3 tex_milpocket.py 그림.jpg
import sys
from PIL import Image, ImageDraw
f=sys.argv[1];im=Image.open(f).convert('RGB');W,H=im.size;d=ImageDraw.Draw(im)
P=lambda v:int((1-v)*H)
dk=(52,60,34);fl=(78,88,55)
for su in (1,-1):
    for (v0,v1,w0,w1) in ((0.21,0.12,0.12,0.2),(0.62,0.50,0.05,0.16)):
        x0=int((0.5+su*w0)*W);x1=int((0.5+su*w1)*W);xa,xb=min(x0,x1),max(x0,x1)
        d.rectangle([xa,P(v0),xb,P(v1)],outline=dk,width=5)
        d.rectangle([xa-4,P(v1)-int(0.025*H),xb+4,P(v1)],fill=fl,outline=dk,width=4)
im.save(f,quality=88)
