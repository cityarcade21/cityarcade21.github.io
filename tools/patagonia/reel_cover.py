from PIL import Image,ImageEnhance,ImageDraw,ImageFilter
W,H=1080,1920
def grade(src,out,sat=1.15,con=1.08,bri=1.0,warm=0):
  im=Image.open(src).convert('RGB').resize((W,H))
  im=ImageEnhance.Color(im).enhance(sat);im=ImageEnhance.Contrast(im).enhance(con);im=ImageEnhance.Brightness(im).enhance(bri)
  if warm:
    r,g,b=im.split();r=r.point(lambda v:min(255,v+warm));b=b.point(lambda v:max(0,v-warm//2));im=Image.merge('RGB',(r,g,b))
  # 가장자리 살짝 어둡게(비네트)
  m=Image.new('L',(W,H),0);d=ImageDraw.Draw(m);d.ellipse([-240,-200,W+240,H+200],fill=255);m=m.filter(ImageFilter.GaussianBlur(220))
  dark=ImageEnhance.Brightness(im).enhance(.62);im=Image.composite(im,dark,m);im.save(out,quality=93)
grade('rv/village/0089.jpg','reel/coverP_1.jpg',sat=1.2,con=1.1,warm=8)
grade('rv/stars/0045.jpg','reel/coverP_2.jpg',sat=1.25,con=1.12,bri=1.08)
grade('rv/ripio/0055.jpg','reel/coverP_3.jpg',sat=1.12,con=1.1,warm=6)
grade('rv/guanaco/0070.jpg','reel/coverP_4.jpg',sat=1.15,con=1.08)
M=Image.new('RGB',(4*270,480))
for k in range(4):M.paste(Image.open(f'reel/coverP_{k+1}.jpg').resize((270,480)),(k*270,0))
M.save('reel/coversP.jpg')
