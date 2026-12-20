import os;p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../room1009/');s=open(p+'index.html').read()
def R(a,b):
    global s;assert s.count(a)==1,a[:50];s=s.replace(a,b)
i=s.index("return play100({k:[{t:900,ry:window.BSR??175");j=s.index("ow:v.bob?[1,1]:undefined},0)")+len("ow:v.bob?[1,1]:undefined},0)")
NEW=r"""const F=window.BSF||1.45,RY=window.BSR??175,PW=!SM&&window.PDA&&window.PDIK0,BE=window.BEND??.5,PO=Object.assign({},VP,{hipPitch:(VP.hipPitch||0)*BE,spineLow:(VP.spineLow||0)*BE,spine:[VP.spine[0]*BE,SPT,0],head:HD,handL:FI.soft,handR:FI.soft}),HM=window.SKIKD||{l:['thigh_l',[.1,-.26,-.08],[1,-.4,.5]],r:['thigh_r',[-.1,-.26,-.08],[-1,-.4,.5]]},G0=PW?window.PDIK0:SM?HM:null;
 const tB=(G0?1550:1050)*F,UPT=1200*F,DNT=1800*F,tC=tB+UPT+hold,ss=x=>x<=0?0:x>=1?1:x*x*(3-2*x);window.__SKT=[tB+120,UPT-120,tC+250,DNT-250];
 if(PW){const T0=performance.now();window.__PL=lay({w:1,post:()=>{const u=performance.now()-T0;window.PDA(ss((u-tB-120)/(UPT-120))*(1-ss((u-tC-250)/(DNT-250))))}})}
 return play100({k:[{t:900*F,ry:RY,p:{head:[0,0,0]},h:150*F},
  ...(G0?[{t:500*F,ry:RY,ik:G0,gz:window.BSZ??-.35,p:{head:HD,handL:FI.soft,handR:FI.soft},h:0}]:[]),
  {t:UPT,ry:RY,ik:window.NUDE?{}:((PW&&window.PDIK)||(SM?SIK:IK)),gz:window.BSZ??-.35,p:PO,h:hold},
  ...(G0?[{t:DNT,ry:RY,ik:G0,gz:window.BSZ??-.35,p:PO,h:150*F}]:[]),
  {t:650*F,ry:RY,ik:{},gz:0,p:{knee:0,hipPitch:0,spineLow:0,spine:[0,0,0],dz:0,head:[0,0,0]},h:100*F},
  {t:900*F,ry:0,h:0}],
  o:t=>{const a=window.BOB??4,f=window.BOBF??1.25,q=Math.sin(Math.PI*2*f*t),r={hipPitch:a*q*.6,knee:a*.8*(1+q),spineLow:-a*.2*q};if(window.NUDE){const h=Math.sin(Math.PI*2*(window.HSF??1.8)*t),b=Math.sign(h)*Math.pow(Math.abs(h),.65);r.hipRoll=(window.HSH??6)*b;r.hipTwist=(window.HSH??6)*.5*b}return r},ow:G0?[1,3]:[0,1]},0)"""
s=s[:i]+NEW+s[j:]
R("s((u-1300)/700)*(1-s((u-(1300+hold))/600))","s((u-window.__SKT[0])/window.__SKT[1])*(1-s((u-window.__SKT[2])/window.__SKT[3]))")
R(".finally(()=>{if(SL){LAY.delete(SL);ClothOpen.liftSet(SC,0)",".finally(()=>{if(window.__PL){LAY.delete(window.__PL);window.__PL=null;window.PDA(0)}if(SL){LAY.delete(SL);ClothOpen.liftSet(SC,0)")
R("if(!vDbg)LS.set('visitAt',Date.now());location.reload()};","if(!vDbg)LS.set('visitAt',Date.now());window.__DONE=1};")
R("midori_msuit:'suit_under.json'}","midori_msuit:'suit_under.json',midori_brasuit:'brasuit_under.json',midori_officer:'officer_under.json'}")
R("M.mayFit=='uni_nC'?Promise","/^uni_(nC|dA|dB|nB)$/.test(M.mayFit)?Promise")
R("MAY?MayUni.loadBare(BD)","MAY?(/mayfit=/.test(location.search)?MayUni.load(BD,'nurse'):MayUni.loadBare(BD))")
R("mayparker_uni_nC:{","mayparker_uni_dB:{part:'skirt',H:2.8,H2:3.08,XJ:{part:'vest',H:3.04,H2:3.45}},mayparker_uni_nC:{")
R("VP=(k,i)=>BESS?BV[k][i]:'voice/'+k+'_'+i+'.mp3'","VP=(k,i)=>(k=='word'&&window.__SV)?window.__SV:BESS?BV[k][i]:'voice/'+k+'_'+i+'.mp3'")
R("two=(kind=='fortune'||(kind=='word'&&fortuneOK()))&&","two=!window.__SV&&(kind=='fortune'||(kind=='word'&&fortuneOK()))&&")
R("let b=await bufP,text=LINES[kind][idx];","let b=await bufP,text=(kind=='word'&&window.__SAY)||LINES[kind][idx];")
R("MDR?/[?&]fit=(bare|kal|brasuit|turtleneck|msuit|officer)","MDR?/[?&]fit=(bare|kal|brasuit|turtleneck|msuit|officer|kbx)")
R("officer:'officer_game.json'}:{dress","officer:'officer_game.json',kbx:'kbx_game.json'}:{dress")
R("midori_officer:'officer_under.json'}","midori_officer:'officer_under.json',midori_kbx:'kbx_under.json'}")
R("midori_turtleneck:'turtleneck_under.json'","midori_turtleneck:'turtleneck_sk_under.json'")
R("/^uni_(nC|dA|dB|nB)$/.test(M.mayFit)","/^(uni_(nC|dA|dB|nB|nA)|kal|teeset)$/.test(M.mayFit)")
R("mayparker_uni_dB:{","mayparker_kal:{part:'skirt',H:2.5,H2:2.78,XJ:{H:2.74,H2:3.15}},midori_turtleneck:{part:'turtleneck',H:2.5,H2:2.8},mayparker_uni_dB:{")
R('<script src="../chars/mayparker/uni.js?v=3"></script>','<script src="_uni.js"></script>')
s=s.replace("</head>","<style>#sub{padding-bottom:18px!important}</style></head>",1)
R("GEST.bwave=()=>{","GEST.nboob=d=>{d=Math.max(d||4000,4500);const H=H100,FI=FI100,F=window.BSF||1.45,hold=Math.max(2600,d-1200);"+
 "return play100({k:[{t:700*F,ik:{},p:{spine:[0,0,0],spineLow:0,head:[0,0,0]},h:hold},{t:800*F,ik:{},p:{spine:[0,0,0],spineLow:0,head:[0,0,0]},h:0}],"+
 "o:t=>{const h=Math.sin(Math.PI*2*(window.BSF2??2.2)*t),b=Math.sign(h)*Math.pow(Math.abs(h),.65);return {spine:[0,(window.BSW??8)*b,(window.BSW??8)*.35*b],head:[0,-(window.BSW??8)*.6*b,0]}},ow:[0,0]},0)};\nGEST.bwave=()=>{")
R("const v=['01','02','03'][Math.random()*3|0]","const v=window.__KALV||['01','02','03'][Math.random()*3|0]")
open(p+'_pd.html','w').write(s)
u=open(p+'../chars/mayparker/uni.js').read();assert '(uni_\\w+)' in u;u=u.replace('(uni_\\w+)','(uni_\\w+|kal|teeset)');open(p+'_uni.js','w').write(u)
print('ok')
