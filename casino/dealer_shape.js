/* 홀덤 딜러(Female_Adult_07_dealer) 몸 모양: 가슴 둥글게·허리 줄이기·흰 옷 목선과 가슴골 그림(2026-12-07 사용자 선택 3번, 시안 docs/mockups/casino_holdem_dealer_neck.png). figure()가 불러온 직후, 크기 줄이기 전에 한 번 부른다 */
function dealerShape(me,o){o=Object.assign({amt:5.5,rx:11,ry:10.5,cy:128,fwd:.35,gap:3.2,waist:.12,neckY:123,open:9.5},o);
 const g=me.geometry,P=g.attributes.position,N=g.attributes.normal,UV=g.attributes.uv,SI=g.attributes.skinIndex,SW=g.attributes.skinWeight,sk=me.skeleton,n=P.count;
 me.parent.updateMatrixWorld(true);const M=sk.bones.map((b,i)=>new THREE.Matrix4().multiplyMatrices(b.matrixWorld,sk.boneInverses[i]).multiply(me.bindMatrix));
 const limb=sk.bones.map(b=>/Arm|Hand|Finger|Thigh|Calf|Foot|Toe/.test(b.name));
 const sc=P.normalized?1/32767:1,A=new Float32Array(n*3),out=new Float32Array(n*3),on=new Float32Array(n*3),arm=new Uint8Array(n),Sm=[];
 const v=new THREE.Vector3(),a=new THREE.Vector3(),t=new THREE.Vector3(),d=new THREE.Vector3(),nv=new THREE.Vector3(),rad=new THREE.Vector3(),m3=new THREE.Matrix3(),nm=new THREE.Matrix3();
 for(let i=0;i<n;i++){v.set(P.getX(i)*sc,P.getY(i)*sc,P.getZ(i)*sc);out[i*3]=v.x;out[i*3+1]=v.y;out[i*3+2]=v.z;nv.set(N.getX(i),N.getY(i),N.getZ(i)).normalize();on[i*3]=nv.x;on[i*3+1]=nv.y;on[i*3+2]=nv.z;
  const S=new THREE.Matrix4().set(0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0);a.set(0,0,0);const si=[SI.getX(i),SI.getY(i),SI.getZ(i),SI.getW(i)],sw=[SW.getX(i),SW.getY(i),SW.getZ(i),SW.getW(i)];let lw=0;
  for(let k=0;k<4;k++){const w=sw[k]*(SW.normalized?1/255:1);if(!w)continue;if(limb[si[k]])lw+=w;const mm=M[si[k]];a.addScaledVector(t.copy(v).applyMatrix4(mm),w);for(let e=0;e<16;e++)S.elements[e]+=mm.elements[e]*w}
  A[i*3]=a.x;A[i*3+1]=a.y;A[i*3+2]=a.z;arm[i]=lw>.5;Sm[i]=S}
 const sstep=(e0,e1,x)=>{x=Math.min(1,Math.max(0,(x-e0)/(e1-e0)));return x*x*(3-2*x)};
 for(let i=0;i<n;i++){if(arm[i])continue;const x=A[i*3],y=A[i*3+1],z=A[i*3+2];d.set(0,0,0);rad.set(0,0,0);let F=0;
  // 가슴: 둥근 공 모양, 가운데(가슴골)는 덜 부풀림
  if(z>2&&Math.abs(x)<17)for(const sx of[-9,9]){const dx=(x-sx)/o.rx,dy=(y-o.cy)/o.ry,r2=dx*dx+dy*dy;if(r2>=1)continue;let f=Math.sqrt(1-r2)*(1-r2*r2*r2);f*=.25+.75*sstep(0,o.gap,Math.abs(x));
   t.set(x-sx,y-o.cy,z+4).normalize();rad.addScaledVector(t,f);t.x*=.6;t.z+=o.fwd;t.normalize();d.addScaledVector(t,f*o.amt);F=Math.max(F,f)}
  // 허리: 가운데 축(x 0, z 약 -1)으로 당김
  if(o.waist){const wf=o.waist*Math.exp(-Math.pow((y-106)/8,2));if(wf>.001){d.x+=-x*wf;d.z+=-(z+1)*wf*.8}}
  // 재킷을 벌린 자리: 원래 깃 턱의 옆면이 어둡게 선처럼 보이지 않게 빛 방향을 앞쪽(둥근 가슴 방향)으로 편다
  const jwv=o.open<=0?-9:y<o.cy?2+(o.open-2)*sstep(112,o.cy,y):o.open+(4.5-o.open)*sstep(o.cy,141,y),inOpen=y>110&&y<141&&z>0&&Math.abs(x)<jwv+1.2;
  if(inOpen){const S=Sm[i];m3.setFromMatrix4(S);nm.copy(m3).invert().transpose();nv.set(on[i*3],on[i*3+1],on[i*3+2]).applyMatrix3(nm).normalize();
   t.set(0,.15,1);if(rad.lengthSq())t.addScaledVector(rad.clone().normalize(),.8);t.normalize();const k=1-sstep(jwv,jwv+1.2,Math.abs(x));nv.lerp(t,.85*k).normalize();
   nv.applyMatrix3(m3.clone().transpose()).normalize();on[i*3]=nv.x;on[i*3+1]=nv.y;on[i*3+2]=nv.z;if(!d.lengthSq())continue;F=0}
  if(!d.lengthSq())continue;const S=Sm[i];m3.setFromMatrix4(S);
  if(F){nm.copy(m3).invert().transpose();nv.set(on[i*3],on[i*3+1],on[i*3+2]).applyMatrix3(nm).normalize();const bw=Math.min(1,F*1.6)*Math.min(1,o.amt/6);nv.lerp(rad.normalize(),bw*.6).normalize();nv.applyMatrix3(m3.clone().transpose()).normalize();on[i*3]=nv.x;on[i*3+1]=nv.y;on[i*3+2]=nv.z}
  m3.invert();d.applyMatrix3(m3);out[i*3]+=d.x;out[i*3+1]+=d.y;out[i*3+2]+=d.z}
 g.setAttribute('position',new THREE.BufferAttribute(out,3));g.setAttribute('normal',new THREE.BufferAttribute(on,3));
 // 옷 그림: 재킷 앞을 벌리고(깃 테두리), 흰 옷 목선을 낮춰 가슴 윗부분·가슴골을 피부로
 const mp=me.material.map,img=mp.image,W=img.width,H=img.height,cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d');cx.drawImage(img,0,0);const ID=cx.getImageData(0,0,W,H),D=ID.data,O=D.slice(),PM=new Uint8Array(W*H),CM=new Uint8Array(W*H);
 const us=UV.normalized?1/65535:1,ix=g.index.array;
 const skin=[206,150,121],shirt=[236,232,226],lap=[70,8,22];
 const jw=y=>y<o.cy?2+(o.open-2)*sstep(112,o.cy,y):o.open+(4.5-o.open)*sstep(o.cy,141,y), neck=x=>o.neckY+.035*x*x;
 const WINE=[92,14,32];
 // 재킷 V자 안 흰 옷: o.vneck(높이 cm)보다 위는 피부로 칠하고 가운데 가슴골 그늘(재킷은 닫은 채)
 function vskin(x,y,j){const lum=(O[j]+O[j+1]+O[j+2])/3,sat=Math.max(O[j],O[j+1],O[j+2])-Math.min(O[j],O[j+1],O[j+2]);if(lum<150||sat>60)return false;
  if(y<o.vneck-.3)return false;let c;
  if(y<o.vneck+.35){const e=(y-(o.vneck-.3))/.65;c=shirt.map(v=>v*(1-.22*(1-Math.abs(e*2-1)))*.96)}
  else{const cl=Math.exp(-Math.pow(x/.9,2))*(1-sstep(o.vneck,o.vneck+4.5,y))*.35,lo=Math.exp(-Math.pow((y-o.vneck)/1.4,2))*.12;c=skin.map(v=>v*(1-cl-lo))}
  for(let q=0;q<3;q++)D[j+q]=c[q];PM[j>>2]=1;return true}
 function taut(x,y,z,j){if(o.vneck&&Math.abs(x)<6&&y>o.vneck-1&&y<141&&vskin(x,y,j))return;if(O[j]<=O[j+1]*1.8)return;let best=0,by=0;for(const sx of[-9,9]){const dx=(x-sx)/(o.rx+1.5),dy=(y-o.cy)/(o.ry+1.5),r2=dx*dx+dy*dy;if(r2<1&&1-r2>best){best=1-r2;by=dy}}if(!best)return;
  const f=sstep(0,.35,best)*o.taut,L=(O[j]+O[j+1]+O[j+2])/3,Lm=(WINE[0]+WINE[1]+WINE[2])/3;// 주름 명암을 평균 쪽으로 눌러 펴고
  const hi=Math.max(0,best-.3)*Math.max(0,.2-by)*.55*o.taut,lo=sstep(.15,.55,-by)*sstep(0,.5,best)*.22*o.taut;// 윗부분 빛, 아랫부분 그늘
  for(let c=0;c<3;c++){const flat=O[j+c]*(1-f)+(O[j+c]*Lm/Math.max(L,1)*.5+WINE[c]*1.05*.5)*f;D[j+c]=Math.min(255,flat*(1+hi-lo)+hi*40)}PM[j>>2]=1}
 function col(x,y,z,j){if(o.open<=0){taut(x,y,z,j);return}if(y<108||y>141||Math.abs(x)>16||z<0)return;const w=jw(y);if(Math.abs(x)>w+1)return;
  if(Math.abs(x)>w){if(O[j]>O[j+1]*1.8)for(let c=0;c<3;c++)D[j+c]=lap[c];return}// 깃 테두리(원래 재킷 색 위에만)
  const ny=neck(x);let c;
  if(y>ny+.35){// 피부: 가슴골 그늘, 위로 갈수록 옅게, 깃 가까이 그늘
   const cl=Math.exp(-Math.pow(x/(.9+o.amt*.08),2))*(1-sstep(o.cy-3,o.cy+4,y))*.32,ed=Math.exp(-Math.pow((w-Math.abs(x))/1.5,2))*.18,lo=Math.exp(-Math.pow((y-ny)/1.6,2))*.12;
   const bx=(Math.abs(x)-9)/o.rx,by=(y-o.cy)/o.ry,br=Math.min(1,bx*bx+by*by),rim=sstep(.45,1,br)*.06*(by<0?1.6:1),hi=Math.max(0,1-br)*Math.max(0,by+.3)*.05;
   const k=1-cl-ed-lo-rim+hi;c=skin.map(v=>v*k)}
  else if(y>ny-.3){const e=(y-(ny-.3))/.65;c=shirt.map((v,q)=>v*(1-.22*(1-Math.abs(e*2-1)))*.96)}// 옷 테두리(부드러운 접힌 선)
  else{const k=1-Math.exp(-Math.pow(x/1.4,2))*.12-Math.exp(-Math.pow((w-Math.abs(x))/1.2,2))*.3;c=shirt.map(v=>v*k)}
  for(let q=0;q<3;q++)D[j+q]=c[q];PM[j>>2]=1}
 const tri=(U,cb)=>{const x0=Math.max(0,Math.floor(Math.min(U[0][0],U[1][0],U[2][0]))),x1=Math.min(W-1,Math.ceil(Math.max(U[0][0],U[1][0],U[2][0]))),y0=Math.max(0,Math.floor(Math.min(U[0][1],U[1][1],U[2][1]))),y1=Math.min(H-1,Math.ceil(Math.max(U[0][1],U[1][1],U[2][1])));
  const den=(U[1][1]-U[2][1])*(U[0][0]-U[2][0])+(U[2][0]-U[1][0])*(U[0][1]-U[2][1]);if(Math.abs(den)<1e-9)return;
  for(let py=y0;py<=y1;py++)for(let px=x0;px<=x1;px++){const X=px+.5,Y=py+.5;const l0=((U[1][1]-U[2][1])*(X-U[2][0])+(U[2][0]-U[1][0])*(Y-U[2][1]))/den,l1=((U[2][1]-U[0][1])*(X-U[2][0])+(U[0][0]-U[2][0])*(Y-U[2][1]))/den,l2=1-l0-l1;
   if(l0<-.02||l1<-.02||l2<-.02)continue;cb(px,py,l0,l1,l2)}};
 for(let f=0;f<ix.length;f+=3)tri([0,1,2].map(k=>[UV.getX(ix[f+k])*us*W,UV.getY(ix[f+k])*us*H]),(px,py)=>{CM[py*W+px]=1});
 for(let f=0;f<ix.length;f+=3){const I=[ix[f],ix[f+1],ix[f+2]];if(I.some(i=>arm[i]))continue;let inr=false;for(const i of I){const x=A[i*3],y=A[i*3+1],z=A[i*3+2];if(y>106&&y<144&&Math.abs(x)<18&&z>0)inr=true}if(!inr)continue;
  const U=I.map(i=>[UV.getX(i)*us*W,UV.getY(i)*us*H]);const x0=Math.max(0,Math.floor(Math.min(U[0][0],U[1][0],U[2][0]))),x1=Math.min(W-1,Math.ceil(Math.max(U[0][0],U[1][0],U[2][0]))),y0=Math.max(0,Math.floor(Math.min(U[0][1],U[1][1],U[2][1]))),y1=Math.min(H-1,Math.ceil(Math.max(U[0][1],U[1][1],U[2][1])));
  const den=(U[1][1]-U[2][1])*(U[0][0]-U[2][0])+(U[2][0]-U[1][0])*(U[0][1]-U[2][1]);if(Math.abs(den)<1e-9)continue;
  for(let py=y0;py<=y1;py++)for(let px=x0;px<=x1;px++){const X=px+.5,Y=py+.5;let l0=((U[1][1]-U[2][1])*(X-U[2][0])+(U[2][0]-U[1][0])*(Y-U[2][1]))/den,l1=((U[2][1]-U[0][1])*(X-U[2][0])+(U[0][0]-U[2][0])*(Y-U[2][1]))/den,l2=1-l0-l1;
   if(l0<-.02||l1<-.02||l2<-.02)continue;const L=[l0,l1,l2];let x=0,y=0,z=0;for(let k=0;k<3;k++){x+=A[I[k]*3]*L[k];y+=A[I[k]*3+1]*L[k];z+=A[I[k]*3+2]*L[k]}col(x,y,z,(py*W+px)*4)}}
 // 칠한 곳 둘레 8px(어느 조각에도 안 쓰이는 빈 곳만)를 이웃 색으로 메워 조각 경계(가운데 세로줄 등)에 원래 색이 새지 않게
 for(let it=0;it<8;it++){const add=[];for(let q=0;q<W*H;q++){if(PM[q]||CM[q])continue;const px=q%W,py=(q/W)|0;let r=0,gg=0,bb=0,k=0;
   for(const [ox,oy] of[[1,0],[-1,0],[0,1],[0,-1]]){const X=px+ox,Y=py+oy;if(X<0||Y<0||X>=W||Y>=H)continue;const e=Y*W+X;if(PM[e]){r+=D[e*4];gg+=D[e*4+1];bb+=D[e*4+2];k++}}
   if(k)add.push([q,r/k,gg/k,bb/k])}for(const [q,r,gg,bb] of add){D[q*4]=r;D[q*4+1]=gg;D[q*4+2]=bb;PM[q]=1}}
 cx.putImageData(ID,0,0);const tx=new THREE.CanvasTexture(cv);tx.flipY=mp.flipY;tx.encoding=THREE.sRGBEncoding;tx.wrapS=mp.wrapS;tx.wrapT=mp.wrapT;me.material.map=tx;me.material.needsUpdate=true}
