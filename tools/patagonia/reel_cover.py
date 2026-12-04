from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;B='fonts/Bungee-Regular.ttf';C='fonts/ChakraPetch-Bold.ttf'
HOT=(255,79,163);INK=(14,8,34);AMB=(255,207,110);CY=(54,226,255)
def cover(src,out,lines,sub,tag,y0=380):
  im=Image.open(src).convert('RGB').resize((W,H));L=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(L)
  for y in range(y0-140,y0+520):d.line([(0,y),(W,y)],fill=(10,6,24,int(150*max(0,1-abs(y-y0-180)/340))))   # 제목 뒤 살짝 어둡게
  y=y0
  for t,size,col in lines:
    f=ImageFont.truetype(B,size);w=d.textlength(t,font=f);x=(W-w)/2
    d.text((x+10,y+10),t,font=f,fill=HOT);d.text((x,y),t,font=f,fill=col,stroke_width=9,stroke_fill=INK);y+=size+12
  f=ImageFont.truetype(C,50);w=d.textlength(sub,font=f);d.text(((W-w)/2,y+18),sub,font=f,fill=AMB,stroke_width=5,stroke_fill=INK)
  f=ImageFont.truetype(C,40);w=d.textlength(tag,font=f);d.rounded_rectangle([(W-w)/2-24,y+98,(W+w)/2+24,y+160],radius=30,fill=(10,6,24,200));d.text(((W-w)/2,y+106),tag,font=f,fill=CY)
  im=im.convert('RGBA');im.alpha_composite(L);im.convert('RGB').save(out,quality=92)
cover('rv/village/0060.jpg','reel/cover_A.jpg',[('PATAGONIA',150,(255,255,255))],'Drive under Fitz Roy','REAL WIND · REAL ROADS',y0=640)
cover('rv/wind/0060.jpg','reel/cover_B.jpg',[('THE WIND',140,(255,255,255)),('IS LIVE',140,(255,207,110))],'Patagonia · 55 km/h right now','CITY ARCADE')
# 3:4 프로필 잘림 확인용
for n in 'AB':
  im=Image.open(f'reel/cover_{n}.jpg');d=ImageDraw.Draw(im);d.rectangle([0,240,W,1680],outline=(60,140,255),width=8);d.rectangle([60,250,890,1500],outline=(0,230,120),width=6);im.save(f'reel/cover_{n}_guide.jpg')
M=Image.new('RGB',(4*270,480))
for k,f in enumerate(['cover_A','cover_A_guide','cover_B','cover_B_guide']):M.paste(Image.open(f'reel/{f}.jpg').resize((270,480)),(k*270,0))
M.save('reel/covers.jpg')
