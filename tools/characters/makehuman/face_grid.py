# 얼굴 후보 바둑판(2026-12-19, 스킬 face-new): python3 face_grid.py <저장.jpg> <칸 수> <이름표:사진> ...
#   사진 = gallery/run.py 로 찍은 얼굴 정면(laura/shots.json 둘째 칸, 600×900). 칸마다 위에 번호·이름
import sys
from PIL import Image,ImageDraw,ImageFont
out,cols=sys.argv[1],int(sys.argv[2]);items=[a.split(':',1) for a in sys.argv[3:]]
fnt=ImageFont.truetype('/usr/share/fonts/opentype/unifont/unifont.otf',28)
cw,ch=300,360;rows=(len(items)+cols-1)//cols
c=Image.new('RGB',(cols*cw,rows*(ch+44)),'white');d=ImageDraw.Draw(c)
for i,(lab,p) in enumerate(items):
    x=(i%cols)*cw;y=(i//cols)*(ch+44)
    c.paste(Image.open(p).crop((160,280,440,616)).resize((cw,ch)),(x,y+44));d.text((x+8,y+6),lab,fill='black',font=fnt)
c.save(out,quality=90)
