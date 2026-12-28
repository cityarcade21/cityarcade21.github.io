G='https://play.google.com/store/apps/details?id='
W=[('크로스레슨','앱','서로 가르쳐 주는 재능교환','cross.png',[('웹','https://crosslesson.com/'),('구글플레이',G+'com.crosslesson.app')]),
('레코디시','앱','나만 보거나 공개하는 메모','rec.png',[('웹','https://recordish.com/'),('구글플레이',G+'com.recordish.app')]),
('붉은 모래','게임','화성에 혼자 남은 20일','red.jpg',[('게임 시작','https://redsand.recordish.com/')]),
('사랑에 반칙이 있나요?','영상','36초 드라마','love.jpg',[('회차 보기','/love/')])]
B='''*{box-sizing:border-box;margin:0}body{min-height:100svh;word-break:keep-all;-webkit-font-smoothing:antialiased}a{color:inherit;text-decoration:none;display:inline-flex;align-items:center;min-height:44px;white-space:nowrap;position:relative}a::after{content:"";position:absolute;inset:0 -10px}a:focus-visible{outline:2px solid currentColor;outline-offset:3px}img{display:block}main{max-width:720px;margin:0 auto;padding:0 24px}'''
F={'a':('Gowun+Batang:wght@400;700','"Gowun Batang",serif'),'b':('IBM+Plex+Sans+KR:wght@400;500;600','"IBM Plex Sans KR",sans-serif'),'c':('Noto+Sans+KR:wght@300;400;500','"Noto Sans KR",sans-serif'),'d':('Nanum+Myeongjo:wght@400;700','"Nanum Myeongjo",serif')}
C={
# 글자만
'a':'''body{background:#fff;color:#111}h1{font-size:19px;font-weight:700;padding:56px 0 70px}section{padding:20px 0 10px;border-top:1px solid #ddd}h2{font-size:30px;font-weight:400;line-height:1.25;letter-spacing:-.02em}p{font-size:15px;color:#666;margin-top:5px}nav{display:flex;gap:26px;font-size:16px}nav a{text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:6px}''',
# 아이콘 목록
'b':'''body{background:#fff;color:#14181d}h1{font-size:25px;font-weight:600;letter-spacing:-.03em;padding:48px 0 4px}h1+small{display:block;font-size:16px;color:#5c6670;margin-bottom:34px}section{display:grid;grid-template-columns:76px 1fr;column-gap:18px;padding:15px 0}img{width:76px;height:76px;border-radius:17px;object-fit:cover;grid-row:1/3}h2{font-size:19px;font-weight:600;letter-spacing:-.02em;line-height:1.3}p{font-size:15px;color:#5c6670;margin-top:2px}nav{display:flex;gap:8px;margin-top:10px}nav a{flex:1;justify-content:center;background:#eef1f4;border-radius:8px;font-size:15px;font-weight:500}''',
# 두 칸 그림
'c':'''body{background:#eceff1;color:#1c2226}h1{font-size:22px;font-weight:300;letter-spacing:-.02em;padding:44px 0 30px}.w{display:grid;grid-template-columns:1fr 1fr;gap:28px 16px}img{width:100%;aspect-ratio:1;object-fit:cover}h2{font-size:17px;font-weight:500;letter-spacing:-.03em;margin-top:12px;line-height:1.3;white-space:nowrap}p{font-size:14px;color:#59646b;margin-top:2px}nav{display:flex;gap:16px;font-size:15px}nav a{text-decoration:underline;text-underline-offset:5px;text-decoration-color:#8b979e}@media(min-width:700px){.w{grid-template-columns:repeat(4,1fr)}main{max-width:1080px}h2{white-space:normal}}''',
# 어두운 바탕
'd':'''body{background:#101214;color:#f1f1ef}h1{font-size:21px;font-weight:400;padding:52px 0 40px}section{display:grid;grid-template-columns:1fr 104px;column-gap:18px;padding:18px 0;align-items:center}img{width:104px;height:104px;object-fit:cover;grid-column:2;grid-row:1/3}h2{font-size:25px;font-weight:400;line-height:1.3;letter-spacing:-.02em}p{font:400 14px/1.4 "Noto Sans KR",sans-serif;color:#a4a9ad;margin-top:5px}nav{display:flex;gap:22px;font:400 15px "Noto Sans KR",sans-serif}nav a{text-decoration:underline;text-underline-offset:6px;text-decoration-color:#777}'''}
for k in 'abcd':
    s=''
    for n,t,d,i,l in W:
        nav='<nav>'+''.join(f'<a href="{u}" aria-label="{n} {x}">{x}</a>' for x,u in l)+'</nav>'
        img='' if k=='a' else f'<img src="{i}" alt="">'
        desc=t if k=='c' else f'{t}, {d}'
        s+=f'<section>{img}<div><h2>{n}</h2><p>{desc}</p></div>{nav}</section>' if k in 'bd' else f'<section>{img}<h2>{n}</h2><p>{desc}</p>{nav}</section>'
    q,f=F[k]; ex='&family=Noto+Sans+KR:wght@400' if k=='d' else ''
    sub='<small>게임, 앱, 영상을 만듭니다</small>' if k=='b' else ''
    css=C[k]+('nav{grid-column:2}' if k=='b' else 'nav{grid-column:1}' if k=='d' else '')
    open(k+'.html','w').write(f'<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>스튜디오 세이프하우스</title><meta name="description" content="게임, 앱, 영상을 만드는 스튜디오 세이프하우스"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family={q}{ex}&display=swap"><style>{B}body{{font-family:{f}}}{css}</style></head><body><main><h1>스튜디오 세이프하우스</h1>{sub}<div class="w">{s}</div></main></body></html>')
