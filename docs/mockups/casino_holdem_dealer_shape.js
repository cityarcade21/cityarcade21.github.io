// 홀덤 딜러 몸 모양 바꾸기(불러온 직후, 크기 줄이기 전에 한 번). 단위 cm, 쉬는 자세 기준.
// o: amt 가슴 부풀림, rx·ry·cy 가슴 반지름·중심 높이, fwd 앞쪽 치우침, gap 가슴골 폭, waist 허리 줄임(0~), neckY 흰 옷 목선 가운데 높이, open 재킷 앞 벌림
function dealerShape(me,o){o=Object.assign({amt:5.5,rx:11,ry:10.5,cy:128,fwd:.35,gap:3.2,waist:.12,neckY:123,open:9.5},o);
 const g=me.geometry,P=g.attributes.position,N=g.attributes.normal,UV=g.attributes.uv,SI=g.attributes.skinIndex,SW=g.attributes.skinWeight,sk=me.skeleton,n=P.count;
 me.parent.updateMatrixWorld(true);const M=sk.bones.map((b,i)=>new THREE.Matrix4().multiplyMatrices(b.matrixWorld,sk.boneInverses[i]).multiply(me.bindMatrix));
 const limb=sk.bones.map(b=>/Arm|Hand|Finger|Clavicle|Thigh|Calf|Foot|Toe/.test(b.name));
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
  if(!d.lengthSq())continue;const S=Sm[i];m3.setFromMatrix4(S);
  if(F){nm.copy(m3).invert().transpose();nv.set(on[i*3],on[i*3+1],on[i*3+2]).applyMatrix3(nm).normalize();const bw=Math.min(1,F*1.6)*Math.min(1,o.amt/6);nv.lerp(rad.normalize(),bw*.6).normalize();nv.applyMatrix3(m3.clone().transpose()).normalize();on[i*3]=nv.x;on[i*3+1]=nv.y;on[i*3+2]=nv.z}
  m3.invert();d.applyMatrix3(m3);out[i*3]+=d.x;out[i*3+1]+=d.y;out[i*3+2]+=d.z}
 g.setAttribute('position',new THREE.BufferAttribute(out,3));g.setAttribute('normal',new THREE.BufferAttribute(on,3));
 // 옷 그림: 재킷 앞을 벌리고(깃 테두리), 흰 옷 목선을 낮춰 가슴 윗부분·가슴골을 피부로
 const mp=me.material.map,img=mp.image,W=img.width,H=img.height,cv=document.createElement('canvas');cv.width=W;cv.height=H;const cx=cv.getContext('2d');cx.drawImage(img,0,0);const ID=cx.getImageData(0,0,W,H),D=ID.data;
 const us=UV.normalized?1/65535:1,ix=g.index.array;
 const skin=[206,150,121],shirt=[236,232,226],lap=[70,8,22];
 const jw=y=>y<o.cy?2+(o.open-2)*sstep(112,o.cy,y):o.open+(4.5-o.open)*sstep(o.cy,141,y), neck=x=>o.neckY+.035*x*x;
 function col(x,y,z,j){if(y<108||y>141||Math.abs(x)>16||z<0)return;const w=jw(y);if(Math.abs(x)>w+1)return;
  if(Math.abs(x)>w){for(let c=0;c<3;c++)D[j+c]=lap[c];return}// 깃 테두리
  const ny=neck(x);let c;
  if(y>ny+.35){// 피부: 가슴골 그늘, 위로 갈수록 옅게, 깃 가까이 그늘
   const cl=Math.exp(-Math.pow(x/(.9+o.amt*.08),2))*(1-sstep(o.cy-3,o.cy+4,y))*.32,ed=Math.exp(-Math.pow((w-Math.abs(x))/1.5,2))*.18,lo=Math.exp(-Math.pow((y-ny)/1.6,2))*.12;
   const bx=(Math.abs(x)-9)/o.rx,by=(y-o.cy)/o.ry,br=Math.min(1,bx*bx+by*by),rim=sstep(.45,1,br)*.06*(by<0?1.6:1),hi=Math.max(0,1-br)*Math.max(0,by+.3)*.05;
   const k=1-cl-ed-lo-rim+hi;c=skin.map(v=>v*k)}
  else if(y>ny-.3){const e=(y-(ny-.3))/.65;c=shirt.map((v,q)=>v*(1-.22*(1-Math.abs(e*2-1)))*.96)}// 옷 테두리(부드러운 접힌 선)
  else{const k=1-Math.exp(-Math.pow(x/1.4,2))*.12-Math.exp(-Math.pow((w-Math.abs(x))/1.2,2))*.3;c=shirt.map(v=>v*k)}
  for(let q=0;q<3;q++)D[j+q]=c[q]}
 for(let f=0;f<ix.length;f+=3){const I=[ix[f],ix[f+1],ix[f+2]];if(I.some(i=>arm[i]))continue;let inr=false;for(const i of I){const x=A[i*3],y=A[i*3+1],z=A[i*3+2];if(y>106&&y<144&&Math.abs(x)<18&&z>0)inr=true}if(!inr)continue;
  const U=I.map(i=>[UV.getX(i)*us*W,UV.getY(i)*us*H]);const x0=Math.max(0,Math.floor(Math.min(U[0][0],U[1][0],U[2][0]))),x1=Math.min(W-1,Math.ceil(Math.max(U[0][0],U[1][0],U[2][0]))),y0=Math.max(0,Math.floor(Math.min(U[0][1],U[1][1],U[2][1]))),y1=Math.min(H-1,Math.ceil(Math.max(U[0][1],U[1][1],U[2][1])));
  const den=(U[1][1]-U[2][1])*(U[0][0]-U[2][0])+(U[2][0]-U[1][0])*(U[0][1]-U[2][1]);if(Math.abs(den)<1e-9)continue;
  for(let py=y0;py<=y1;py++)for(let px=x0;px<=x1;px++){const X=px+.5,Y=py+.5;let l0=((U[1][1]-U[2][1])*(X-U[2][0])+(U[2][0]-U[1][0])*(Y-U[2][1]))/den,l1=((U[2][1]-U[0][1])*(X-U[2][0])+(U[0][0]-U[2][0])*(Y-U[2][1]))/den,l2=1-l0-l1;
   if(l0<-.02||l1<-.02||l2<-.02)continue;const L=[l0,l1,l2];let x=0,y=0,z=0;for(let k=0;k<3;k++){x+=A[I[k]*3]*L[k];y+=A[I[k]*3+1]*L[k];z+=A[I[k]*3+2]*L[k]}col(x,y,z,(py*W+px)*4)}}
 cx.putImageData(ID,0,0);const tx=new THREE.CanvasTexture(cv);tx.flipY=mp.flipY;tx.encoding=THREE.sRGBEncoding;tx.wrapS=mp.wrapS;tx.wrapT=mp.wrapT;me.material.map=tx;me.material.needsUpdate=true}
