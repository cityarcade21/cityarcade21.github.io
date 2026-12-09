// 서버번 닮은 큰 검정 SUV 디자인 개선 시안용 패치(게임 파일은 그대로). index.html 글자를 [찾을 글, 바꿀 글] 쌍으로 바꿔 그린다.
const SB_FN=String.raw`
// 서버번 닮은 큰 SUV 전용 부품: 넓고 높은 그릴, 가운데 굵은 살이 앞등 빛줄로 이어짐, 모서리 세로 뒷등, 발판, 지붕 레일
function sbParts(B,o,L){
  const fs=secAt(CL-.01),rs=secAt(-CL+.01),wf=fs[4][0],yT=fs[6][1],yB=fs[0][1],wr=rs[4][0],yR=rs[6][1],yRB=rs[0][1];
  const uy=(z,y)=>{let a=2,b=6.6;for(let k=0;k<14;k++){const m=(a+b)/2;if(SP(z,m,1)[1]<y)a=m;else b=m}return (a+b)/2};
  const band=(mi,zs,lo,hi,off,col)=>{for(const s of [1,-1]){const P=[];for(const z of zs){const row=[];
    for(let j=0;j<3;j++){const u=uy(z,lo+(hi-lo)*j/2),q=SP(z,u,s),n=SN(z,u,s);row.push([q[0]+n[0]*off,q[1]+n[1]*off,q[2]+n[2]*off])}P.push(row)}B.grid(mi,P,col)}};
  const box=(mi,xa,xb,ya,yb,z,d,col)=>B.geo(mi,new THREE.BoxGeometry(Math.abs(xb-xa),Math.abs(yb-ya),d),mat((xa+xb)/2,(ya+yb)/2,z),col);
  const dk=[.05,.055,.065],sil=[.78,.8,.83],bar=o.blk?[.17,.18,.2]:sil,frame=o.blk?[.1,.105,.12]:sil;
  // 그릴: 앞면을 거의 다 채우는 넓고 높은 검은 판 + 어두운 가로 살 + 가운데 은색 두 줄(앞등 속까지 이어짐)
  const gt=yT-.03,gb=gt-o.gh,gx=wf*o.gx,x1=wf*.985,zf=CL+.004,lh=o.hh,cy=gt-lh-.012;
  const zs=[];for(let z=CL-.3;z<CL-.135;z+=.03)zs.push(z);for(let k=0;k<=8;k++)zs.push(CL-.13+.128*Math.sin(k/16*Math.PI));
  if(!o.fbi){
  box(1,-gx,gx,gt,gb,zf+.002,.02,dk);
  for(let k=1;k<=o.bars;k++){const y=gb+(cy-.03-gb)*k/(o.bars+1);box(1,-gx+.02,gx-.02,y+o.bt/2,y-o.bt/2,zf+.008,.02,o.fine||[.2,.21,.235])}
  for(const y of [cy+.018,cy-.026])box(1,-gx+.01,gx-.01,y+.014,y-.014,zf+.012,.02,frame);
  // 앞등: 위쪽 가는 등(네모 칸) + 그릴 옆을 타고 내려와 안으로 꺾이는 ㄷ자 주간등
  const x0=gx-.2;
  for(const s of [1,-1]){
    box(1,s*x0,s*x1,gt+.01,gt-lh,zf+.004,.02,[.1,.11,.13]);
    box(2,s*(x0+.015),s*(x1-.004),gt-.012,gt-lh+.012,zf+.01,.02,[.86,.9,.96]);box(2,s*(x0+.05),s*(x0+.17),gt-.022,gt-lh+.022,zf+.014,.02,C.head);
    box(2,s*(gx+.012),s*(gx+.034),gt-lh,gb+.03,zf+.006,.02,C.drl);box(2,s*(gx-.1),s*(gx+.034),gb+.052,gb+.03,zf+.006,.02,C.drl);
    box(1,s*wf*.86,s*wf*.93,gb+.07,yB+.12,zf-.02,.02,dk)}                                         // 범퍼 양 끝 세로 통풍구
  band(1,zs,gt-lh,gt+.01,.006,[.1,.11,.13]);band(2,zs.filter(z=>z>CL-.2),gt-lh+.012,gt-.012,.012,[.86,.9,.96]);
  band(2,zs.filter(z=>z<CL-.2),gt-lh+.02,gt-.02,.012,C.orange);                              // 옆 방향지시등
  }else{   // FBI형(2007~2014년형 닮음): 그물 무늬 그릴 + 가운데 굵은 은색 줄, 크고 네모난 앞등, 안개등
    const hx0=gx+.025,ht=gt+.005,hbm=gt-lh,msh=[.2,.21,.235],hf=[.45,.47,.5],my=(gt+gb)/2;
    box(1,-gx-.012,gx+.012,gt+.012,gb-.012,zf,.02,sil);box(1,-gx,gx,gt,gb,zf+.004,.02,dk);
    for(let k=1;k<8;k++){const y=gb+(gt-gb)*k/8;box(1,-gx,gx,y+.004,y-.004,zf+.008,.02,msh)}
    for(let k=1;k<14;k++){const x=-gx+2*gx*k/14;box(1,x-.004,x+.004,gt,gb,zf+.008,.02,msh)}
    box(1,-gx-.012,gx+.012,my+.03,my-.03,zf+.014,.02,sil);
    for(const s of [1,-1]){
      box(1,s*hx0,s*x1,ht,hbm,zf+.002,.02,hf);
      box(2,s*(hx0+.012),s*(x1-.05),ht-.012,hbm+.012,zf+.008,.02,[.7,.74,.8]);
      const cw=(x1-.05-hx0-.03)/2;for(let k=0;k<2;k++)box(2,s*(hx0+.022+cw*k+.008),s*(hx0+.022+cw*(k+1)-.008),ht-.03,hbm+.07,zf+.012,.02,C.head);
      box(2,s*(x1-.05),s*(x1-.006),ht-.012,hbm+.012,zf+.008,.02,C.orange);
      box(2,s*wf*.68,s*wf*.82,yB+.14,yB+.08,zf-.008,.02,C.head)}
    band(1,zs.filter(z=>z>CL-.14),hbm,ht,.006,hf);band(2,zs.filter(z=>z>CL-.12),hbm+.03,ht-.03,.012,C.orange);
    // 지붕 장비: 흰 위성 돔, 안테나 / 크고 네모난 미러
    B.geo(1,new THREE.CylinderGeometry(.19,.19,.05,14),mat(0,T.roofH+.06,-.45),[.3,.31,.33]);
    B.geo(1,new THREE.SphereGeometry(.17,14,8,0,Math.PI*2,0,Math.PI/2).scale(1,1.15,1),mat(0,T.roofH+.07,-.45),[.92,.92,.9]);
    for(const a of [[.45,-1.35,.5],[-.45,-1.35,.5],[.3,-1.75,.3],[-.5,-.05,.24]])B.geo(1,new THREE.CylinderGeometry(.008,.014,a[2],5),mat(a[0],T.roofH+.03+a[2]/2,a[1]),dk);
    for(const s of [1,-1]){const mz=T.ws0-.25,p=SP(mz+.03,7,s);B.geo(1,new THREE.BoxGeometry(.22,.04,.05),mat(p[0]+s*.1,p[1]+.17,mz),dk);B.geo(1,new THREE.BoxGeometry(.07,.27,.17),mat(p[0]+s*.24,p[1]+.17,mz),dk)}
    // 빨강·파랑 경광등: 1 앞유리 안 위쪽 + 그릴 속, 2 지붕 위 바, 3 지붕 앞 끝 가는 줄
    const red=[1,.1,.12],blu=[.15,.4,1],sb2=(w,h,d,x,y,z,rx,c)=>B.geo(2,new THREE.BoxGeometry(w,h,d),mat(x,y,z,rx||0,0,0),c);
    if(o.sir===1){const u=.86,z=T.ws0-u*(T.ws0-T.ws1)+.035,y=T.belt+(T.roofH-T.belt)*(1-Math.pow(1-u,1.5))+.03;
      sb2(.4,.055,.03,-.25,y,z,-.75,red);sb2(.4,.055,.03,.25,y,z,-.75,blu);
      box(2,-gx+.03,-gx+.14,gt-.02,gt-.065,zf+.016,.02,red);box(2,gx-.14,gx-.03,gt-.02,gt-.065,zf+.016,.02,blu)}
    if(o.sir===2){const z=T.ws1-.32;B.geo(1,new THREE.BoxGeometry(1.24,.04,.24),mat(0,T.roofH+.07,z),dk);sb2(.52,.1,.2,-.33,T.roofH+.14,z,0,red);sb2(.52,.1,.2,.33,T.roofH+.14,z,0,blu)}
    if(o.sir===3){const z=T.ws1-.1;sb2(.6,.055,.09,-.32,T.roofH+.07,z,0,red);sb2(.6,.055,.09,.32,T.roofH+.07,z,0,blu)}
  }
  // 범퍼: 아래 넓은 흡기구 + 은색 아래 판
  box(1,-wf*.62,wf*.62,yB+.08,yB-.015,CL-.03,.1,dk);
  if(o.skid)box(1,-wf*.5,wf*.5,yB+.016,yB-.03,CL-.004,.06,sil);
  // 뒷등: 뒷면 양 모서리의 세로로 긴 등(창 아래 선보다 조금 위에서 시작, 옆으로 돌아 이어짐)
  const zr=-CL-.004,tw=o.tw,tx=wr*.985-tw/2,tt=yR+.07,tb=tt-o.tl,py=yR-.3;
  for(const s of [1,-1]){box(1,s*(tx-tw/2-.012),s*(tx+tw/2),tt+.012,tb-.012,zr+.015,.05,dk);
    box(2,s*(tx-tw/2),s*(tx+tw/2),tt,tb,zr+.008,.05,C.tail);
    box(2,s*(tx-tw/2+.022),s*(tx+tw/2-.022),tt-.03,tb+.03,zr+.004,.05,[.82,.74,.76]);box(2,s*(tx-tw/2),s*(tx+tw/2),tt-.2,tb+.2,zr+.002,.05,C.tail);             // 속이 어두운 테두리 등
        box(2,s*wr*.5,s*wr*.76,yRB+.06,yRB+.03,zr-.03,.02,C.tailDim)}                              // 범퍼 반사판
  const zq=zs.filter(z=>z>CL-.15).map(z=>-z);band(1,zq,tb-.012,yR-.01,.006,dk);band(2,zq,tb,yR-.02,.012,C.tail);
  box(1,-tx+tw/2+.03,tx-tw/2-.03,yR-.05,yR-.1,zr-.004,.02,o.blk?[.12,.125,.14]:C.chrome);     // 뒷유리 아래 가로 줄
  box(1,-.3,.3,py+.085,py-.085,zr+.004,.02,[.03,.03,.035]);                                   // 번호판 자리
  box(1,-.2,.2,yRB+.2,yRB+.17,zr-.002,.02,[.03,.03,.035]);                                    // 뒷문 손잡이 홈
  box(1,-wr*.93,wr*.93,yRB+.09,yRB-.03,-CL+.02,.1,dk);                                        // 검은 아래 범퍼
  if(!o.blk)box(1,-wr*.8,wr*.8,yRB+.105,yRB+.085,zr-.03,.02,C.chrome);
  // 지붕 끝 덮개 + 보조 제동등
  B.geo(0,new THREE.BoxGeometry(1.44,.03,.22),mat(0,T.roofH+.005,T.roofEnd-.07,-.1,0,0),C.white);
  B.geo(2,new THREE.BoxGeometry(.4,.02,.02),mat(0,T.roofH-.02,T.roofEnd-.185),C.tail);
  // 옆: 창 아래 은색 줄, 발판, 지붕 레일
  if(o.belt)patch(B,1,T.dp-.03,T.ws0-.16,7.09,7.16,.014,sil);
  const wm=secAt(0)[3][0];
  for(const s of [1,-1]){B.geo(1,new THREE.BoxGeometry(.15,.03,1.5),mat(s*(wm+.02),.3+L+.1,.01),o.board);
    B.geo(1,new THREE.BoxGeometry(.03,.03,1.7),mat(s*.62,T.roofH+.04,-.9),o.rail)}
}
function sbWheel(W,o){
  if(o.wh===3){const st=[.7,.72,.75];W.geo(0,new THREE.CylinderGeometry(.25,.25,.03,20).rotateZ(Math.PI/2),mat(.12,0,0),st);W.geo(0,new THREE.TorusGeometry(.252,.02,4,20).rotateY(Math.PI/2),mat(.14,0,0),[.8,.82,.85]);
    for(let k=0;k<8;k++){const a=k*Math.PI/4;W.geo(0,new THREE.CylinderGeometry(.032,.032,.02,8).rotateZ(Math.PI/2),mat(.132,Math.cos(a)*.17,Math.sin(a)*.17),[.08,.08,.09])}
    W.geo(0,new THREE.CylinderGeometry(.08,.09,.06,12).rotateZ(Math.PI/2),mat(.15,0,0),[.8,.82,.85]);return}   // 큰 휠, 굵은 살 6개(0 은색, 1 검정) 또는 가는 살 6쌍(2)
  const sil=[.8,.82,.85],face=o.wh===1?[.09,.09,.105]:sil;
  W.geo(0,new THREE.CylinderGeometry(.285,.285,.02,24).rotateZ(Math.PI/2),mat(.1,0,0),C.trim);
  W.geo(0,new THREE.TorusGeometry(.287,.02,4,24).rotateY(Math.PI/2),mat(.148,0,0),o.wh===1?[.32,.33,.36]:sil);
  const sp=(a,w,col)=>W.geo(0,new THREE.BoxGeometry(.03,.25,w),mat(.142,Math.cos(a)*.16,Math.sin(a)*.16,a,0,0),col);
  for(let k=0;k<6;k++){const a=k*Math.PI/3;if(o.wh!==1){sp(a-.13,o.wh===2?.022:.034,sil);sp(a+.13,o.wh===2?.022:.034,sil);if(o.wh===2)sp(a+.52,.022,sil)}else sp(a,.06,[.17,.175,.19])}
  W.geo(0,new THREE.CylinderGeometry(.075,.075,.05,12).rotateZ(Math.PI/2),mat(.152,0,0),face);
  W.geo(0,new THREE.BoxGeometry(.07,.2,.13),mat(.07,.15,.1,.6,0,0),[.22,.22,.24]);
}
const axleSBs={},axleSB=o=>axleSBs[o.wh]||(axleSBs[o.wh]=makeAxle(false,false,false,o));
`;
module.exports=[
  ['function rrWheel(W){',SB_FN+'function rrWheel(W){'],
  ['if(T.rr)rrParts(B,T.rr,L);else{','if(T.rr)rrParts(B,T.rr,L);else if(T.sb)sbParts(B,T.sb,L);else{'],
  ['}else if(T.dp)win(T.dp,T.cp-.07,7.25,9.55);','}else if(T.dp){win(T.dp,T.cp-.07,7.25,9.55);if(T.sb){patch(B,1,T.rearEnd+.012,T.roofEnd-.02,9.67,12,.006,C.trim);patch(B,1,T.rearEnd+.03,T.roofEnd-.04,9.8,12,.012,C.glass)}}'],
  ['for(const x of T.rr?[]:T.sport','for(const x of T.rr||T.sb?[]:T.sport'],
  ['if(!T.rr)B.geo(1,new THREE.BoxGeometry(1.36','if(!T.rr&&!T.sb)B.geo(1,new THREE.BoxGeometry(1.36'],
  ['if(!T.rr)B.geo(2,new THREE.BoxGeometry(1.3,','if(!T.rr&&!T.sb)B.geo(2,new THREE.BoxGeometry(1.3,'],
  ['if(!T.golfLine&&!T.rr)B.geo(1,new THREE.BoxGeometry(.3,.06,.02)','if(!T.golfLine&&!T.rr&&!T.sb)B.geo(1,new THREE.BoxGeometry(.3,.06,.02)'],
  ['B.geo(1,new THREE.BoxGeometry(.52,.12,.02),mat(0,rs[0][1]+.1,-CL-.01),C.plate)','B.geo(1,new THREE.BoxGeometry(.52,.12,.02),mat(0,T.sb?rs[6][1]-.3:rs[0][1]+.1,-CL-.01),C.plate)'],
  ['mat(0,(fs[0][1]+fs[6][1])/2-.02,CL+.01),C.plate)','mat(0,T.sb?fs[0][1]+.17:(fs[0][1]+fs[6][1])/2-.02,CL+.01),C.plate)'],
  ['patch(B,1,T.bp+.23,T.bp+.41,6.0,6.3,.01,T.rr?','patch(B,1,T.bp+.23,T.bp+.41,6.0,6.3,.01,T.rr||(T.sb&&T.sb.blk)?'],
  ['patch(B,1,T.doorEnd+.12,T.doorEnd+.3,6.0,6.3,.01,T.rr?','patch(B,1,T.doorEnd+.12,T.doorEnd+.3,6.0,6.3,.01,T.rr||(T.sb&&T.sb.blk)?'],
  ['else patch(B,1,2.17,CL,1.5,4.3,.008,C.black);','else patch(B,1,2.17,CL,1.5,T.sb?2.9:4.3,.008,C.black);'],
  ['if(T.dp&&T.lift&&!T.rr){','if(T.dp&&T.lift&&!T.rr&&!T.sb){'],
  ['function makeAxle(golf,ww,rr){','function makeAxle(golf,ww,rr,sb){'],
  ['if(rr){prof[0].x=','if(rr||(sb&&sb.wh!==3)){prof[0].x='],
  ['if(rr){rrWheel(W);','if(rr||sb){if(sb)sbWheel(W,sb);else rrWheel(W);'],
  ['const ax=TT.rr?axleRR:','const ax=TT.sb?axleSB(TT.sb):TT.rr?axleRR:'],
];
