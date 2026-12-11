/* 촬영용 채움 건물: 맨해튼 지도 남쪽 끝(38번가, z≈1004) 밖, 엠파이어 스테이트 둘레의 빈 땅에 상자 건물을 깐다(게임 파일은 그대로).
   애비뉴가 z 방향, 거리는 z 79m 간격(34번가 북쪽 가 z≈1326). x=+동쪽. 실행: page.evaluate(이 파일 내용) */
(()=>{const T=window.THREE,S=window.__scene;if(window.__fillDone)return;window.__fillDone=1;
let seed=7;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
const AV=[-1350,-1150,-890,-630,-370,-110,151,431,556,681,806,931,1131,1331,1480];
const lots=[];
for(let s=1326-79*4;s<2500;s+=79){const z0=s+9,z1=s+70;if(z1<1012)continue;
 for(let a=0;a<AV.length-1;a++){const xa=AV[a]+(a<3||AV[a]===151||AV[a]===431?15:11),xb=AV[a+1]-(AV[a+1]===151||AV[a+1]===431?15:11);
  let x=xa;while(x<xb-8){let w=16+R()*30;if(xb-x-w<14)w=xb-x;const full=R()<.25;
   const zs=full?[[Math.max(z0,1012),z1]]:[[Math.max(z0,1012),(z0+z1)/2],[(z0+z1)/2,z1]];
   for(const [za,zb] of zs){if(zb-za<8)continue;const cx=x+w/2,cz=(za+zb)/2;if(Math.abs(cx-352)<72&&Math.abs(cz-1365)<36)continue;
    const d=Math.hypot(cx-352,cz-1365);let h=R()<.06?120+R()*110:R()<.3?60+R()*60:18+R()*45;if(d<260)h=Math.min(h,85);if(d<120)h=Math.min(h,55);
    lots.push([cx,cz,w-1.5,zb-za-1.5,h])}
   x+=w}}}
const pal=['#b89a92','#9c9aa0','#a08890','#c2ae9c','#85848c','#b4a2a0','#8f8288','#aa9688','#76737c','#c0b2aa'].map(c=>new T.Color(c).multiplyScalar(.8));
const box=new T.BoxGeometry(1,1,1);box.translate(0,.5,0);
const body=new T.InstancedMesh(box,new T.MeshLambertMaterial({color:0xffffff}),lots.length),roof=new T.InstancedMesh(box,new T.MeshLambertMaterial({color:0xffffff}),lots.length);
const M=new T.Matrix4(),q=new T.Quaternion(),rc=new T.Color(0x4a3a3e);
lots.forEach(([x,z,w,d,h],i)=>{M.compose(new T.Vector3(x,0,z),q,new T.Vector3(w,h,d));body.setMatrixAt(i,M);const c=pal[(R()*pal.length)|0];body.setColorAt(i,c);
 M.compose(new T.Vector3(x,h,z),q,new T.Vector3(w-1.2,1.2,d-1.2));roof.setMatrixAt(i,M);roof.setColorAt(i,c.clone().lerp(rc,.85))});
for(const m of [body,roof]){m.frustumCulled=false;S.add(m)}
const eb=new T.Box3();let nb=0;S.traverse(m=>{if(!m.isMesh||!m.material||!m.material.isMeshBasicMaterial)return;eb.setFromObject(m);if(eb.max.y>260&&eb.min.x>300&&eb.max.x<405&&eb.min.z>1330&&eb.max.z<1400){m.material=new T.MeshLambertMaterial({color:0xcfc6b2,fog:false});nb++}});   // 엠파이어 꼭대기(낮엔 빛을 안 받는 재질)를 빛 받는 돌색으로
console.log('DBG FILL',lots.length,'esbTop',nb)})();
