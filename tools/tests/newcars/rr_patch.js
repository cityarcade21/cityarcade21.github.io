// 레인지로버 닮은 큰 SUV 시안용 패치(게임 파일은 그대로). index.html 글자를 [찾을 글, 바꿀 글] 쌍으로 바꿔 그린다.
// 승인되면 이 쌍들을 index.html에 그대로 옮긴다. 쓰는 곳: rr_shot.js
const RR_FN=String.raw`
// 레인지로버 닮은 큰 SUV 전용 부품: 가늘고 긴 앞등 + 사이 그릴, 세로로 가는 뒷등
function rrParts(B,o,L){
  const fs=secAt(CL-.01),rs=secAt(-CL+.01),wf=fs[4][0],yT=fs[6][1],yB=fs[0][1],wr=rs[4][0],yR=rs[6][1],yRB=rs[0][1];
  const uy=(z,y)=>{let a=2,b=6.6;for(let k=0;k<14;k++){const m=(a+b)/2;if(SP(z,m,1)[1]<y)a=m;else b=m}return (a+b)/2};
  const band=(mi,zs,lo,hi,off,col)=>{for(const s of [1,-1]){const P=[];for(const z of zs){const row=[];
    for(let j=0;j<3;j++){const u=uy(z,lo+(hi-lo)*j/2),q=SP(z,u,s),n=SN(z,u,s);row.push([q[0]+n[0]*off,q[1]+n[1]*off,q[2]+n[2]*off])}P.push(row)}B.grid(mi,P,col)}};
  const box=(mi,xa,xb,ya,yb,z,d,col)=>B.geo(mi,new THREE.BoxGeometry(Math.abs(xb-xa),Math.abs(yb-ya),d),mat((xa+xb)/2,(ya+yb)/2,z),col);
  const dk=[.06,.065,.08],bar=[.3,.31,.34];
  // 앞등: 앞면 위쪽 양옆의 가늘고 긴 등. 모서리를 돌아 옆으로 조금 이어진다
  const h=o.hh,top=yT-o.hd,bot=top-h,x0=wf*o.hx,x1=wf*.99,zf=CL+.004;
  const zs=[];for(let z=CL-o.hw;z<CL-.135;z+=.03)zs.push(z);for(let k=0;k<=8;k++)zs.push(CL-.13+.128*Math.sin(k/16*Math.PI));
  for(const s of [1,-1]){
    box(1,s*x0,s*x1,top+.012,bot-.012,zf,.02,dk);
    box(2,s*(x0+.02),s*(x1-.01),top-.006,top-.022,zf+.006,.02,C.drl);                       // 위 가는 주간등
    const n=o.leds||3,w0=x0+.03,w1=x1-.02,cw=(w1-w0)/n;
    for(let k=0;k<n;k++)box(2,s*(w0+cw*k+.012),s*(w0+cw*(k+1)-.012),top-.034,bot+.008,zf+.006,.02,C.head)}   // 네모 전조등 칸
  band(1,zs,bot-.012,top+.012,.006,dk);band(2,zs,top-.022,top-.006,.012,C.drl);
  band(2,zs.filter(z=>z<CL-.1),bot+.008,top-.034,.012,C.orange);                              // 옆 방향지시등
  // 그릴: 두 앞등 사이 검은 띠와 가는 가로 살
  box(1,-x0+.03,x0-.03,top+.012,bot-.012,zf,.02,dk);
  for(let k=1;k<=o.bars;k++){const y=bot+(h)*k/(o.bars+1);box(1,-x0+.06,x0-.06,y+.006,y-.006,zf+.006,.02,bar)}
  // 아래 넓은 흡기구(범퍼 턱 위)
  box(1,-wf*.62,wf*.62,yB+.07,yB-.02,CL-.03,.1,dk);
  // 뒷등: 뒷면 양옆의 세로로 가는 등 + 위를 잇는 검은 가로 띠
  const zr=-CL-.004,tx=wr*o.tx,tt=yR-.05,tb=Math.max(yRB+.04,tt-o.tl);
  for(const s of [1,-1]){box(1,s*(tx-o.tw/2-.012),s*(tx+o.tw/2+.012),tt+.012,tb-.012,zr,.02,dk);
    box(2,s*(tx-o.tw/2),s*(tx+o.tw/2),tt,tb+.07,zr-.006,.02,C.tail);
    box(2,s*(tx-o.tw/2),s*(tx+o.tw/2),tb+.06,tb,zr-.006,.02,[.92,.92,.9])}                    // 아래 끝 후진등
  box(1,-tx,tx,tt+.012,tt-.07,zr,.02,dk);
  box(2,-.16,.16,tt-.02,tt-.038,zr-.006,.02,C.tailDim);                                       // 가운데 보조 제동등
  if(o.roof)patch(B,1,T.rearEnd+.02,T.ws1+.05,9.72,12,.005,C.black);                          // 검은 지붕(두 색)
}
function rrWheel(W,v){   // 큰 휠(림이 타이어 가까이까지), 살 많은 모양 3가지
  const sil=[.8,.82,.85],dg=[.2,.21,.24];
  W.geo(0,new THREE.CylinderGeometry(.285,.285,.02,24).rotateZ(Math.PI/2),mat(.1,0,0),C.trim);
  W.geo(0,new THREE.TorusGeometry(.287,.02,4,24).rotateY(Math.PI/2),mat(.148,0,0),sil);
  const sp=(a,tw,w,col,r=.155,len=.26)=>W.geo(0,new THREE.BoxGeometry(.03,len,w),mat(.142,Math.cos(a)*r,Math.sin(a)*r,a+tw,0,0),col);
  if(v===1)for(let k=0;k<10;k++)sp((k+(k%2?.2:-.2))*Math.PI*2/10,0,.032,sil);               // 은색 가는 살 10개(5쌍)
  if(v===2){for(let k=0;k<5;k++){const a=k*Math.PI*2/5;sp(a,0,.1,dg);sp(a-.13,.0,.022,sil);sp(a+.13,0,.022,sil)}}   // 어두운 굵은 살 5개에 은색 가장자리
  if(v===3)for(let k=0;k<14;k++)sp(k*Math.PI*2/14,.42,.026,sil,.16,.24);                      // 비스듬히 누운 가는 살 14개(터빈)
  W.geo(0,new THREE.CylinderGeometry(.06,.06,.05,12).rotateZ(Math.PI/2),mat(.152,0,0),v===2?dg:sil);
  W.geo(0,new THREE.BoxGeometry(.07,.2,.13),mat(.07,.15,.1,.6,0,0),[.22,.22,.24]);
}
`;
module.exports=[
 ['// 바퀴 두 개가 붙은 축 (회전용)',RR_FN+'// 바퀴 두 개가 붙은 축 (회전용)'],
 ['    if(T.dp)win(T.dp,T.cp-.07,7.25,9.55);','    if(T.rr){patch(B,1,T.rearEnd+.03,T.ws0-.21,7.13,9.67,.005,C.black);win(T.dp,T.cp-.1,7.25,9.55);patch(B,1,T.rearEnd+.012,T.roofEnd-.02,9.67,12,.006,C.trim);patch(B,1,T.rearEnd+.03,T.roofEnd-.04,9.8,12,.012,C.glass)}else if(T.dp)win(T.dp,T.cp-.07,7.25,9.55);'],
 ['  patch(B,1,1.93,2.21,4.6,6.75,.006,C.trim);','  if(T.rr)rrParts(B,T.rr,L);else{patch(B,1,1.93,2.21,4.6,6.75,.006,C.trim);'],
 ['  patch(B,2,-2.2,-2.02,4.15,4.45,.012,C.tailDim);','  patch(B,2,-2.2,-2.02,4.15,4.45,.012,C.tailDim);}'],
 ['  B.geo(1,new THREE.BoxGeometry(1.36,.16,.03),','  if(!T.rr)B.geo(1,new THREE.BoxGeometry(1.36,.16,.03),'],
 ['  B.geo(2,new THREE.BoxGeometry(1.3,.05,.04),','  if(!T.rr)B.geo(2,new THREE.BoxGeometry(1.3,.05,.04),'],
 ['  if(!T.golfLine)B.geo(1,new THREE.BoxGeometry(.3,.06,.02)','  if(!T.golfLine&&!T.rr)B.geo(1,new THREE.BoxGeometry(.3,.06,.02)'],
 ['else for(const x of T.sport?[-.55,.55]:[.6])','else for(const x of T.rr?[]:T.sport?[-.55,.55]:[.6])'],
 ['if(T.dp&&T.lift){','if(T.dp&&T.lift&&!T.rr){'],
 ['patch(B,1,T.bp+.23,T.bp+.41,6.0,6.3,.01,C.chrome);','patch(B,1,T.bp+.23,T.bp+.41,6.0,6.3,.01,T.rr?[.2,.21,.24]:C.chrome);'],
 ['patch(B,1,T.doorEnd+.12,T.doorEnd+.3,6.0,6.3,.01,C.chrome);','patch(B,1,T.doorEnd+.12,T.doorEnd+.3,6.0,6.3,.01,T.rr?[.2,.21,.24]:C.chrome);'],
 ['function makeAxle(golf,ww){','function makeAxle(golf,ww,rr){'],
 ['  W.geo(0,new THREE.LatheGeometry(prof,16)','  if(rr){prof[0].x=prof[7].x=.28;prof[1].x=prof[6].x=.36}\n  W.geo(0,new THREE.LatheGeometry(prof,rr?24:16)'],
 ['  W.geo(0,new THREE.CylinderGeometry(.255,.255,.02,20)','  if(rr){rrWheel(W,rr);const wheel=W.build();B.geo(0,wheel,mat(.84,0,0),C.white);B.geo(0,wheel,mat(-.84,0,0,0,Math.PI,0),C.white);\n    const g=B.build(),src=wheel.attributes.color.array,dst=g.attributes.color.array;dst.set(src,0);dst.set(src,src.length);return g}\n  W.geo(0,new THREE.CylinderGeometry(.255,.255,.02,20)'],
 ['const axleGeo=makeAxle(),','const axleRR={1:makeAxle(false,false,1),2:makeAxle(false,false,2),3:makeAxle(false,false,3)};\nconst axleGeo=makeAxle(),'],
 ['const ax=TT.golfLine?axleGolf:','const ax=TT.rr?axleRR[TT.rr.wheel]:TT.golfLine?axleGolf:'],
];
