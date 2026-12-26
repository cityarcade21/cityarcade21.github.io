# 메이 레이스 속옷 색 바꾸기(2026-12-26 메이11, 사용자: 흰색·베이지·블랙·레드·파스텔 핑크·파스텔 블루)
# 저장소 뿌리에서: python3 tools/may_lace_color.py   (tools/may_lace_fit.sh 끝에서 부름)
#  회색 원본 chars/mayparker/uni/lace_top.png·lace_bot.png의 밝기를 색마다 '바탕 실 색 → 도드라진 실 색' 띠에 옮겨 lace_top_<이름>.png·lace_bot_<이름>.png로 저장. 비침(알파)은 그대로
#  옷 모양은 chars/mayparker/outfits/lace.json 하나를 같이 씀(그림만 바꿔 끼움)
import numpy as np
from PIL import Image
D='chars/mayparker/uni/';G0,G1,G2=113.,180.,230.   # 회색 원본의 바탕·도드라진 실·가장 밝은 곳(리본) 밝기
COL={'white':((208,206,204),(247,247,246)),'beige':((190,162,136),(234,214,192)),'black':((26,26,30),(84,84,92)),'red':((150,20,34),(216,62,72)),'pink':((230,164,182),(252,214,226)),'blue':((152,184,224),(212,229,248))}
if __name__=='__main__':
    for part in('top','bot'):
        a=np.array(Image.open(D+'lace_%s.png'%part).convert('RGBA')).astype(float);g=a[...,:3].mean(-1);t=(g-G0)/(G1-G0)
        for nm,(B,C) in COL.items():
            B=np.array(B,float);C=np.array(C,float);H=C+(255-C)*.45
            o=np.where((t<0)[...,None],B*(g/G0)[...,None],np.where((t>1)[...,None],C+(H-C)*np.clip((g-G1)/(G2-G1),0,1)[...,None],B+(C-B)*np.clip(t,0,1)[...,None]))
            Image.fromarray(np.dstack([np.clip(o,0,255),a[...,3]]).astype(np.uint8)).quantize(160,method=2,dither=Image.Dither.NONE).save(D+'lace_%s_%s.png'%(part,nm),optimize=True)
    print('색',list(COL))
