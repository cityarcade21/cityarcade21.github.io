// 쉐보레 콜로라도 닮은 픽업 디자인 개선 시안용 패치(게임 파일은 그대로). index.html 글자를 [찾을 글, 바꿀 글] 쌍으로 바꿔 그린다.
const CO_FN=String.raw`
// 콜로라도 닮은 픽업 전용 부품: o.g 'n' 신형(2023~), 'o' 이전(2015~2022). o.zr 오프로드형(검은 펜더·빨간 견인고리)
function coParts(B,o,L){
  const fs=secAt(CL-.01),rs=secAt(-CL+.01),wf=fs[4][0],yT=fs[6][1],yB=fs[0][1],wr=rs[4][0],yR=rs[6][1],yRB=rs[0][1];
  const uy=(z,y)=>{let a=2,b=6.6;for(let k=0;k<14;k++){const m=(a+b)/2;if(SP(z,m,1)[1]<y)a=m;else b=m}return (a+b)/2};
  const band=(mi,zs,lo,hi,off,col)=>{for(const s of [1,-1]){const P=[];for(const z of zs){const row=[];
    for(let j=0;j<3;j++){const u=uy(z,lo+(hi-lo)*j/2),q=SP(z,u,s),n=SN(z,u,s);row.push([q[0]+n[0]*off,q[1]+n[1]*off,q[2]+n[2]*off])}P.push(row)}B.grid(mi,P,col)}};
  const box=(mi,xa,xb,ya,yb,z,d,col)=>B.geo(mi,new THREE.BoxGeometry(Math.abs(xb-xa),Math.abs(yb-ya),d),mat((xa+xb)/2,(ya+yb)/2,z),col);
  const dk=[.05,.055,.065],msh=[.16,.17,.19],chr=C.chrome,hf=[.4,.42,.46],zf=CL+.004;
  const zs=[];for(let k=0;k<=8;k++)zs.push(CL-.13+.128*Math.sin(k/16*Math.PI));
  if(o.g==='n'){
    // 신형: 앞면 위 양 끝 가는 LED 앞등, 그 사이 넓은 검은 그릴(아래로 크게), 바깥 끝 세로 주간등, 범퍼 모서리 검은 안개등 자리, 아래 검은 판
    const ht=yT-.025,hb=ht-o.hh,hx0=wf*o.hx,x1=wf*.985,gx=hx0-.01,gb=yB+o.gb;
    box(1,-gx,gx,ht,gb,zf,.02,dk);
    for(let k=1;k<o.bars;k++){const y=gb+(ht-gb)*k/o.bars;box(1,-gx+.03,gx-.03,y+.007,y-.007,zf+.006,.02,msh)}
    for(let k=1;k<10;k++){const x=-gx+2*gx*k/10;box(1,x-.006,x+.006,ht-.02,gb+.02,zf+.006,.02,msh)}
    if(o.zr)box(1,-gx,gx,ht,ht-.06,zf+.01,.02,dk);else box(1,-gx,gx,ht+.004,ht-.05,zf+.01,.02,[.1,.105,.12]);   // 그릴 위 굵은 띠(앞등을 잇는다)
    for(const s of [1,-1]){
      box(1,s*hx0,s*x1,ht+.008,hb-.01,zf+.002,.02,dk);
      box(2,s*(hx0+.02),s*(x1-.02),ht-.012,hb+.01,zf+.008,.02,C.head);                       // 가는 LED 앞등
      box(2,s*(x1-.06),s*(x1-.015),hb-.01,hb-o.dl,zf+.008,.02,C.drl);                        // 바깥 끝 세로 주간등
      box(1,s*wf*.64,s*wf*.93,yB+.27,yB+.12,zf-.004,.02,dk);                                 // 범퍼 모서리 검은 자리
      box(2,s*wf*.7,s*wf*.86,yB+.22,yB+.17,zf+.002,.02,C.head)}                              // 안개등
    band(1,zs,hb-.01,ht+.008,.006,dk);band(2,zs.filter(z=>z>CL-.1),hb+.01,ht-.012,.012,C.orange);
    box(1,-wf*.72,wf*.72,yB+.1,yB-.02,CL-.03,.1,o.zr?dk:[.3,.31,.33]);                       // 아래 판
    if(o.zr)for(const s of [1,-1])box(1,s*wf*.42,s*wf*.52,yB+.09,yB+.02,zf+.02,.06,[.85,.1,.1]);   // 빨간 견인고리
  }else{
    // 이전: 크고 뒤로 넘어가는 앞등, 위아래 2단 그릴 + 가운데 굵은 크롬 띠, 차체색 범퍼, 동그란 안개등
    const ht=yT-.02,hb=ht-o.hh,hx0=wf*o.hx,x1=wf*.985,gx=wf*.5,g1=ht-.1,g2=g1-.07,gb=g2-o.lg;
    for(const s of [1,-1]){
      box(1,s*hx0,s*x1,ht+.008,hb-.01,zf+.002,.02,hf);
      box(2,s*(hx0+.02),s*(hx0+(x1-hx0)*.5),ht-.02,hb+.02,zf+.008,.02,C.head);
      box(2,s*(hx0+(x1-hx0)*.52),s*(x1-.06),ht-.02,hb+.02,zf+.008,.02,[.8,.83,.88]);
      box(2,s*(x1-.05),s*(x1-.01),ht-.02,hb+.02,zf+.008,.02,C.orange);
      box(1,s*wf*.7,s*wf*.86,yB+.24,yB+.13,zf-.004,.02,dk);box(2,s*wf*.74,s*wf*.82,yB+.215,yB+.155,zf+.002,.02,C.head)}
    const zo=[];for(let z=CL-.36;z<CL-.135;z+=.03)zo.push(z);band(1,zo.concat(zs),hb-.01,ht+.008,.006,hf);band(2,zo.concat(zs).filter(z=>z<CL-.03),hb+.03,ht-.02,.012,[.8,.83,.88]);
    box(1,-gx-.015,gx+.015,ht+.004,g1-.01,zf,.02,chr);box(1,-gx,gx,ht-.012,g1+.004,zf+.004,.02,dk);       // 위 가는 그릴
    box(1,-hx0-.01,hx0+.01,g1,g2,zf+.008,.02,chr);                                                     // 가운데 굵은 크롬 띠(앞등까지)
    box(1,-gx-.015,gx+.015,g2,gb-.015,zf,.02,chr);box(1,-gx+.01,gx-.01,g2-.014,gb,zf+.004,.02,dk);       // 아래 큰 그릴
    for(let k=1;k<4;k++){const y=gb+(g2-gb)*k/4;box(1,-gx+.02,gx-.02,y+.006,y-.006,zf+.008,.02,msh)}
    box(1,-wf*.55,wf*.55,yB+.1,yB-.02,CL-.03,.1,dk);
  }
  // 뒤: 짐칸 양 끝 세로 뒷등(옆으로 조금 감싼다), 뒷문 손잡이·틈, 범퍼(신형 검정·이전 크롬), 가운데 발판
  const zr=-CL-.004,tw=o.tw,tx=wr*.985-tw/2,tt=yR-.015,tb=tt-o.tl;
  for(const s of [1,-1]){box(1,s*(tx-tw/2-.012),s*(tx+tw/2),tt+.012,tb-.012,zr+.015,.05,dk);
    box(2,s*(tx-tw/2),s*(tx+tw/2),tt,tb,zr+.008,.05,C.tail);
    if(o.g==='n'){box(2,s*(tx-tw/2+.015),s*(tx+tw/2-.01),tt-.04,tt-.12,zr+.004,.05,[.55,.05,.1]);box(2,s*(tx-tw/2+.015),s*(tx+tw/2-.01),tb+.12,tb+.03,zr+.004,.05,[.92,.92,.9])}
    else{box(2,s*(tx-tw/2+.012),s*(tx+tw/2-.012),tt-o.tl*.42,tt-o.tl*.62,zr+.004,.05,[.92,.92,.9])}}
  const zq=zs.map(z=>-z);band(1,zq,tb-.012,tt+.012,.006,dk);band(2,zq,tb,tt,.012,C.tail);
  const gx2=tx-tw/2-.03;
  box(1,-gx2,gx2,tt+.005,tt-.005,zr-.002,.02,[.03,.03,.035]);                                   // 뒷문 위 틈
  box(1,-.13,.13,tt-.05,tt-.11,zr-.004,.02,o.g==='n'?dk:chr);                                     // 뒷문 손잡이
  box(1,-gx2,gx2,tt-.2,tt-.21,zr-.002,.02,[.8,.8,.79]);                                           // 뒷문 가로 주름
  box(1,-wr*.98,wr*.98,yRB+.1,yRB-.05,-CL+.02,.14,o.g==='n'?dk:chr);                              // 범퍼
  box(1,-.32,.32,yRB+.105,yRB+.09,zr-.06,.06,o.g==='n'?[.2,.21,.23]:[.3,.31,.33]);               // 가운데 발판 홈
  for(const s of [1,-1])box(1,s*wr*.62,s*wr*.9,yRB+.11,yRB+.1,zr-.06,.06,[.2,.21,.23]);           // 모서리 발판
  // 캐빈 뒷유리 + 보조 제동등
  const wc=secAt(T.rearEnd+.05)[10][0]*(1-(T.fr||0)*.5),fv=(T.fr||0)*.2;
  box(1,-wc*.82,wc*.82,T.roofH-.06-fv,T.belt+.08+fv,T.rearEnd-.012,.02,C.trim);box(1,-wc*.78,wc*.78,T.roofH-.09-fv,T.belt+.11+fv,T.rearEnd-.02,.02,C.glass);
  box(1,-.006,.006,T.roofH-.09-fv,T.belt+.11+fv,T.rearEnd-.026,.02,C.trim);
  B.geo(2,new THREE.BoxGeometry(.3,.03,.02),mat(0,T.roofH-.035,T.rearEnd-.02),C.tail);
  // 크고 네모난 미러(차체색 덮개)
  for(const s of [1,-1]){const mz=T.ws0-.25,p=SP(mz+.03,7,s);B.geo(1,new THREE.BoxGeometry(.18,.04,.05),mat(p[0]+s*.09,p[1]+.13,mz),dk);B.geo(0,new THREE.BoxGeometry(.07,.2,.2),mat(p[0]+s*.2,p[1]+.15,mz),C.white);B.geo(1,new THREE.BoxGeometry(.012,.17,.17),mat(p[0]+s*.2,p[1]+.15,mz-.105),[.55,.62,.72])}
  // 오프로드형: 바퀴 홈 둘레 검은 펜더 몰딩
  if(o.zr)for(const c of [ZF,ZR])patch(B,1,c-.6,c+.6,.9,2.3,.012,dk);
}
function coWheel(W,dark){   // 6살 휠: 짙은 회색 판 + 은색 살, 타이어 두껍게
  const sil=dark?[.32,.33,.36]:[.75,.77,.8];
  W.geo(0,new THREE.CylinderGeometry(.25,.25,.02,20).rotateZ(Math.PI/2),mat(.1,0,0),[.12,.12,.14]);
  W.geo(0,new THREE.TorusGeometry(.252,.02,4,20).rotateY(Math.PI/2),mat(.145,0,0),sil);
  for(let k=0;k<6;k++){const a=k*Math.PI/3;W.geo(0,new THREE.BoxGeometry(.035,.19,.07),mat(.14,Math.cos(a)*.14,Math.sin(a)*.14,a,0,0),sil)}
  W.geo(0,new THREE.CylinderGeometry(.07,.075,.06,12).rotateZ(Math.PI/2),mat(.15,0,0),sil);
}
`;
module.exports=[
  ['const win=(z0,z1,u0,u1,sides)=>{if(z1-z0<.12)return;','const win=(z0,z1,u0,u1,sides)=>{const f=T.fr||0;if(u1>=12){u0+=f;z0+=f*.3;z1-=f*.3}else{u0+=f*.5;u1-=f;z0+=f*.25;z1-=f*.25}if(z1-z0<.12)return;'],
  ['function sbWheel(W){',CO_FN+'function sbWheel(W){'],
  ['if(T.rr)rrParts(B,T.rr,L);else if(T.sb)sbParts(B,T.sb,L);','if(T.co)coParts(B,T.co,L);else if(T.rr)rrParts(B,T.rr,L);else if(T.sb)sbParts(B,T.sb,L);'],
  ['function makeAxle(golf,ww,rr,sb){','function makeAxle(golf,ww,rr,sb,co){'],
  ['if(rr||sb){if(sb)sbWheel(W);','if(rr||sb||co){if(co)coWheel(W,co===2);else if(sb)sbWheel(W);'],
  ['const axleRR=makeAxle(false,false,true),','const axleCO=makeAxle(false,false,false,false,1),axleCO2=makeAxle(false,false,false,false,2),axleRR=makeAxle(false,false,true),'],
  ['const ax=TT.sb?axleSB:','const ax=TT.co?(TT.co.zr?axleCO2:axleCO):TT.sb?axleSB:'],
  ['patch(B,1,2.17,CL,1.5,T.sb?2.9:4.3,.008,C.black)','patch(B,1,2.17,CL,1.5,T.sb||T.co?2.9:4.3,.008,C.black)'],
  ['for(const x of T.rr||T.sb?[]:','for(const x of T.rr||T.sb||T.co?[]:'],
  ['mat(0,T.sb?fs[0][1]+.17:','mat(0,T.sb||T.co?fs[0][1]+.17:'],
  ['if(!T.rr&&!T.sb)B.geo(1,new THREE.BoxGeometry(1.36','if(!T.rr&&!T.sb&&!T.co)B.geo(1,new THREE.BoxGeometry(1.36'],
  ['if(!T.rr&&!T.sb)B.geo(2,new THREE.BoxGeometry(1.3,','if(!T.rr&&!T.sb&&!T.co)B.geo(2,new THREE.BoxGeometry(1.3,'],
  ['if(!T.golfLine&&!T.rr&&!T.sb)B.geo(1,new THREE.BoxGeometry(.3,.06','if(!T.golfLine&&!T.rr&&!T.sb&&!T.co)B.geo(1,new THREE.BoxGeometry(.3,.06'],
  ['for(const s of [1,-1]){const mz=T.noRoof?.5:A-.06','for(const s of T.co?[]:[1,-1]){const mz=T.noRoof?.5:A-.06'],
];
