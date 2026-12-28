import os;R0=os.path.dirname(os.path.abspath(__file__))+'/';D=R0;R=R0+'../../mars/'  # 시안: mars/_mock.html?d=A~D 를 만든다(올리지 않음)
s=open(R+'index.html').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
i=s.index("box(2.2,.45,1,I(0x7b8fa6)");j=s.index("// 감자밭");s=s[:i]+s[j:]
r("box(1.6,.45,1.6,I(0x5b3520,{roughness:1,normalMap:tRockN}),x,.25,z);","")
r("g.visible=p>0","g.visible=false")
r("/* ---------- 할 수 있는 일","\n"+open(D+'deco_mock.js').read()+"\n/* ---------- 할 수 있는 일")
r("lamp.intensity=P.in?.8:.6","lamp.intensity=LI")
r("</style>",".hud,.mk,#joy,#act,#visor{display:none!important}</style>")
r("IN=.42","IN=({A:.2,B:.17,C:.16,D:.4})[new URLSearchParams(location.search).get('d')||'A']")
open(R+'_mock.html','w').write(s)
