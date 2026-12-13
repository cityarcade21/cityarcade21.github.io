/* 눈썹·눈 표정(2026-12-13 사용자 요청 "세리나 얼굴에 눈썹·눈 표정을 바꾸는 기능"). 게임용 인물 모델(chars/<id>/*_game.json)에 쓴다.
   게임 모델에는 얼굴 뼈·표정이 없어서 점을 직접 옮긴다(mouth.js와 같은 방식). 눈알(eyes) 덩어리로 눈 가운데·크기를 재고,
   눈썹(brows)·속눈썹(lashes)·몸(body)의 눈썹 둘레 살·윗눈꺼풀 살을 함께 옮긴다.
   쓰는 법: const fc=Face.setup(M,{body:geo,brows:geo,lashes:geo},{skip:mo}); fc.set({sad,up,frown,lid})
     sad 0~1 : 눈썹 안쪽 끝을 올리고 바깥은 살짝 내림(애틋함·슬픔)
     up -1~1 : 눈썹 전체 올림(+ 놀람) / 내림(-)
     frown 0~1: 눈썹 안쪽을 내리고 가운데로 모음(화남·찡그림)
     lid -0.3~1: 윗눈꺼풀 내림(+ 지그시·졸림, 1이면 눈의 반쯤) / 크게 뜸(-)
   fc.smile(0~1): 입꼬리 미소. 입 모듈이 있을 때만, 매 프레임 mo.set 다음에 부른다
   skip: Mouth.setup 결과를 주면 입이 쓰는 점은 건드리지 않는다. */
(function(){
const sm=(a,b,x)=>{const t=Math.min(1,Math.max(0,(x-a)/(b-a)));return t*t*(3-2*t)};
function setup(M,geos,opt){opt=opt||{};const mesh=k=>M.meshes.find(q=>q.name===k);
  const ey=mesh('eyes'),bw=mesh('brows');if(!ey||!bw||!geos.body)return null;
  // 눈 가운데·반지름(오른쪽 눈 x>0 기준, 왼쪽은 거울)
  const E=ey.pos.filter(p=>p[0]>0),mn=[0,1,2].map(i=>Math.min(...E.map(p=>p[i]))),mx=[0,1,2].map(i=>Math.max(...E.map(p=>p[i])));
  const r=(mx[0]-mn[0])/2,cx=(mx[0]+mn[0])/2,cy=(mx[1]+mn[1])/2,cz=mx[2]-r;
  const B=bw.pos.filter(p=>p[0]>0),bx0=Math.min(...B.map(p=>p[0])),bx1=Math.max(...B.map(p=>p[0])),by=B.reduce((a,p)=>a+p[1],0)/B.length,bzMin=Math.min(...B.map(p=>p[2]))-r;
  const skip=new Set();if(opt.skip){const s=opt.skip;for(let j=0;j<s.D.length;j+=4)skip.add(s.D[j]);for(let j=0;j<s.R.length;j+=3)skip.add(s.R[j])}
  // 눈썹 모양 함수: 가로 자리 s(0 안쪽 ~ 1 바깥)에서 [dx(안쪽+), dy]
  const H=bx1-bx0;
  const field=(ax,k)=>{const s=Math.min(1,Math.max(0,(ax-bx0)/H));
    const dy=k.sad*(.1*H*(1-s)-.025*H*s)+k.up*.1*H-k.frown*.09*H*(1-s);
    const dx=k.sad*.03*H*(1-s)+k.frown*.06*H*(1-s);return [dx,dy]};
  const parts=[];
  const add=(name,wfn)=>{const g=geos[name],m=mesh(name);if(!g||!m||(opt.only&&!opt.only.includes(name)))return;const A=g.attributes.position,o0=Float32Array.from(A.array),ids=[],w=[],lw=[];
    m.pos.forEach((p,i)=>{if(name==='body'&&skip.has(i))return;const q=wfn(p);if(q[0]>1e-3||q[1]>1e-3){ids.push(i);w.push(q[0]);lw.push(q[1])}});parts.push({A,o0,ids,w,lw,P:m.pos})};
  // 눈썹 덩어리는 통째로(1), 몸 살은 눈썹 줄에서 멀어질수록 줄임. 윗눈꺼풀: 눈 위쪽 앞 살
  const lidW=p=>{const ax=Math.abs(p[0]),dx=Math.abs(ax-cx)/(1.35*r),y=(p[1]-cy)/r;if(dx>1||y<-.05||y>1.5||p[2]<cz)return 0;return (1-sm(.55,1,dx))*(1-sm(.75,1.5,y))};
  add('brows',p=>[1,0]);
  add('lashes',p=>[0,p[1]>cy?Math.max(lidW(p),.9*(1-sm(1.1,1.5,Math.abs(Math.abs(p[0])-cx)/r))):0]);
  add('body',p=>{const ax=Math.abs(p[0]);if(p[2]<bzMin||ax>bx1+.6*r||p[1]<cy)return [0,0];return [sm(cy+.15*r,by-.3*r,p[1])*(1-sm(by+.5*r,by+1.6*r,p[1]))*(1-sm(bx1,bx1+.6*r,ax)),lidW(p)]   /* 피부에 그려진 눈썹 그늘도 같이 옮김(안 옮기면 눈썹 아래 회색이 드러남). 속눈썹 줄은 그대로 */});
  const f={r,cx,cy,cz,parts,k:{sad:0,up:0,frown:0,lid:0}};
  f.set=k=>{k=Object.assign({sad:0,up:0,frown:0,lid:0},k||{});f.k=k;
    for(const t of parts){const a=t.A.array;t.ids.forEach((i,j)=>{const q=i*3,p=t.P[i],sg=Math.sign(p[0])||1;let x=t.o0[q],y=t.o0[q+1],z=t.o0[q+2];
      if(t.w[j]>0){const [dx,dy]=field(Math.abs(p[0]),k);x-=sg*dx*t.w[j];y+=dy*t.w[j]}
      if(t.lw[j]>0&&k.lid){const top=cy+r;let dy=-k.lid*.55*r*t.lw[j]*Math.max(.25,1-Math.max(0,(p[1]-top))/(.6*r));y+=dy;
        const ex=sg*cx,vx=x-ex,vy=y-cy,vz=z-cz,dd=Math.hypot(vx,vy,vz),R=r*1.06;if(dd<R&&vz>0){const s=R/dd;x=ex+vx*s;y=cy+vy*s;z=cz+vz*s}}   // 눈알을 뚫지 않게 눈알 겉으로 밀어냄
      a[q]=x;a[q+1]=y;a[q+2]=z});t.A.needsUpdate=true}};
  // 입꼬리 미소(2026-12-13 "슬픈 게 아니고 애틋한 표정"): 입을 다문 채 입꼬리만 살짝 올림. 입 모듈(skip)이 매 프레임 입 점을 되돌린 뒤에 f.smile(s)를 부른다
  const mo=opt.skip;if(mo){const bm=mesh('body'),A=geos.body.attributes.position,o0=Float32Array.from(A.array),mi=new Set(skip),hw=mo.hw,yL=mo.yL,zF=mo.zF,ids=[],dv=[];
    bm.pos.forEach((p,i)=>{const ax=Math.abs(p[0]);if(p[2]<zF-1.2*hw)return;const u=(ax-hw)/(.85*hw),v=(p[1]-yL)/(.95*hw),w=Math.exp(-u*u-v*v)*sm(.3*hw,.95*hw,ax)*(v<0?.4+.6*Math.exp(-v*v*4):1);const cu=(ax-1.35*hw)/(.8*hw),cv=(p[1]-yL-1.5*hw)/(1.1*hw),ck=Math.exp(-cu*cu-cv*cv);if(w<.01&&ck<.02)return;   /* 아랫입술은 덜 올려 V자가 안 되게. ck=볼(미소 지으면 볼이 살짝 올라가고 앞으로 나옴) */
      ids.push(i);dv.push(Math.sign(p[0])*.12*hw*w,.36*hw*w+.16*hw*ck,-.06*hw*w+.08*hw*ck)});
    f.smile=k=>{const a=A.array;ids.forEach((i,j)=>{const q=i*3,m=mi.has(i);for(let c=0;c<3;c++)a[q+c]=(m?a[q+c]:o0[q+c])+dv[j*3+c]*(k||0)});A.needsUpdate=true}}
  return f}
window.Face={setup};
})();
