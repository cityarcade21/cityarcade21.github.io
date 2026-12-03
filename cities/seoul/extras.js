/* 서울 전용 코드 (ENGINE_PLAN 6단계). 엔진 index.html이 city.js·map.js 다음에 읽는다. 엔진이 부르는 자리는 cities/paris/extras.js 설명 참고
   - init(X): 지하철 출구 29곳 (2026-12-03 승인 시안 B안: 회색 낮은 벽으로 둘러싼 열린 계단 + 세운 표지판)
     자리와 번호는 OSM railway=subway_entrance(강남역 12곳, 신논현역 9곳, 역삼역 8곳). 게임 글자는 영어 */
window.CITY_X=(()=>{
const CX={};
// 역: 이름, 노선 번호, 노선 색 (강남·역삼 2호선 초록, 신논현 9호선 금색)
const ST={G:['GANGNAM','2','#00a84d'],S:['SINNONHYEON','9','#bdb092'],Y:['YEOKSAM','2','#00a84d']};
// [경도, 위도, 역, 출구 번호]
const EXITS=[[127.02702,37.49863,'G',10],[127.02741,37.49873,'G',11],[127.02863,37.49805,'G',1],[127.02811,37.49719,'G',2],[127.02690,37.49800,'G',9],[127.02854,37.49842,'G',12],[127.02772,37.49710,'G',7],[127.02707,37.49755,'G',8],
  [127.02848,37.49667,'G',3],[127.02805,37.49653,'G',6],[127.02907,37.49549,'G',4],[127.02862,37.49536,'G',5],
  [127.02463,37.50472,'S',3],[127.02417,37.50465,'S',2],[127.02400,37.50440,'S',1],[127.02489,37.50419,'S',5],[127.02502,37.50295,'S',7],[127.02522,37.50463,'S',4],[127.02398,37.50411,'S',9],[127.02445,37.50404,'S',8],[127.02541,37.50310,'S',6],
  [127.03717,37.50105,'Y',8],[127.03698,37.50111,'Y',7],[127.03660,37.50111,'Y',6],[127.03626,37.50081,'Y',5],[127.03736,37.50033,'Y',1],[127.03646,37.50033,'Y',2],[127.03516,37.50049,'Y',4],[127.03536,37.50012,'Y',3]];
CX.exits=[];   // 시험·미션용: 만든 출구 자리 {x,z,name}
CX.init=X=>{const THREE=X.THREE,L=(c,e)=>new THREE.MeshLambertMaterial({color:c,emissive:e||0});
  const wall=L(0x6f6878,0x121016),hole=L(0x15121a),step=L(0x3a3442),pole=L(0x3c4250,0x0c0e12);
  const wallL=new THREE.BoxGeometry(.18,1.1,4.2),wallB=new THREE.BoxGeometry(2.3,1.1,.18),holeG=new THREE.BoxGeometry(1.95,.02,4),stepG=new THREE.BoxGeometry(1.95,.05,.12),poleG=new THREE.CylinderGeometry(.06,.07,2.7,8),boxG=new THREE.BoxGeometry(1.7,.6,.1);
  // 표지판 그림 한 장: 출구마다 256×96 칸 (노선 동그라미, 역 이름, 노란 EXIT 번호)
  const N=EXITS.length,cols=4,rows=Math.ceil(N/cols),[c,x]=X.cnv(1024,1024),cellH=96;
  EXITS.forEach(([,,s,n],i)=>{const [nm,ln,col]=ST[s],ox=(i%cols)*256,oy=Math.floor(i/cols)*cellH;
    x.fillStyle='#24313f';x.fillRect(ox,oy,256,cellH);x.fillStyle=col;x.beginPath();x.arc(ox+48,oy+48,32,0,7);x.fill();
    x.fillStyle='#fff';x.font='900 40px Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillText(ln,ox+48,oy+50);
    x.textAlign='left';x.font='bold 22px Arial,sans-serif';x.fillText(nm,ox+92,oy+30,156);x.fillStyle='#ffd23f';x.font='900 32px Arial,sans-serif';x.fillText('EXIT '+n,ox+92,oy+66,156)});
  const tex=new THREE.CanvasTexture(c);tex.anisotropy=X.aniso;const signM=new THREE.MeshBasicMaterial({map:tex});
  const signG=i=>{const g=new THREE.PlaneGeometry(1.62,.56),uv=g.attributes.uv,u0=(i%cols)/cols,v1=1-Math.floor(i/cols)*cellH/1024,v0=v1-cellH/1024;
    for(let k=0;k<uv.count;k++)uv.setXY(k,u0+uv.getX(k)/cols,v0+uv.getY(k)*(v1-v0));return g};
  const ok=(px,pz)=>X.roadD(px,pz)<-1.4&&!X.inBuilding(px,pz,1.6);
  EXITS.forEach(([lon,lat,s,n],i)=>{let [ex,ez]=X.LL(lon,lat),found=ok(ex,ez);
    for(let r=1.5;r<=9&&!found;r+=1.5)for(let a=0;a<12&&!found;a++){const qx=ex+Math.cos(a/12*6.283)*r,qz=ez+Math.sin(a/12*6.283)*r;if(ok(qx,qz)){ex=qx;ez=qz;found=true}}
    if(!found)return;
    // 가장 가까운 차도 쪽(nx,nz)을 찾고, 계단은 차도와 나란히 놓는다
    let best=1e9,nx=0,nz=1;for(let a=0;a<16;a++){const dx=Math.cos(a/16*6.283),dz=Math.sin(a/16*6.283);for(let r=1;r<=14;r++){if(X.roadD(ex+dx*r,ez+dz*r)>0){if(r<best){best=r;nx=dx;nz=dz}break}}}
    const g=new THREE.Group();g.position.set(ex,0,ez);g.rotation.y=Math.atan2(nx,nz)+Math.PI/2;   // 그룹의 z축이 차도와 나란히
    const add=(geo,m,px,py,pz)=>{const o=new THREE.Mesh(geo,m);o.position.set(px,py,pz);g.add(o);return o};
    for(const sx of[-1.06,1.06])add(wallL,wall,sx,.5,0);add(wallB,wall,0,.5,-2.1);add(holeG,hole,0,.2,0);   // 보도 바닥보다 위에
    for(let k=0;k<5;k++)add(stepG,step,0,.23,1.6-k*.8);
    add(poleG,pole,0,1.35,-2.5);add(boxG,pole,0,2.55,-2.5);   // 표지판은 계단 뒤쪽 벽 너머에 세운다
    add(signG(i),signM,0,2.55,-2.44);add(signG(i),signM,0,2.55,-2.56).rotation.y=Math.PI;
    X.scene.add(g);CX.exits.push({x:ex,z:ez,name:ST[s][0]+' Exit '+n})});
  window.__exits=CX.exits;window.__scene=X.scene};   // 시험용(출구 스크린샷)
return CX})();
