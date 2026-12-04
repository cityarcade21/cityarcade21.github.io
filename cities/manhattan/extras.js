/* 맨해튼 전용 코드 (ENGINE_PLAN 6단계). 엔진 index.html이 city.js·map.js 다음에 읽는다.
   엔진은 window.CITY_X의 자리만 부른다 (cities/paris/extras.js 설명 참고)
   - lmWall(lm,X): 명소 건물 벽 재질 (다코타 노란 벽돌). 없으면 엔진 기본
   - landmark(lm,b,X): 명소 건물에 붙이는 모양 (새해 공, 다코타 지붕·탑, 성당 첨탑·장미창, 메트라이프 타워, 헬름슬리 지붕, 그랜드 센트럴 정면). city.js landmarks의 ball·dakota·cathedral·metlife·helmsley·gct
   - afterLandmarks(X): 명소를 다 만든 뒤 한 번 (링컨센터 광장 분수, landmarks의 fountain) */
window.CITY_X=(()=>{
const CX={};
// 다코타: 노란 벽돌에 창이 촘촘한 벽
let _dak=null;const dakotaMat=X=>_dak||(_dak=(()=>{const m=X.windowMat('#b89a62',X.WARM,.45,31);m.color.setHex(0xe2cfa4);return m})());
let _gct=null;const gctMat=()=>_gct||(_gct=new THREE.MeshLambertMaterial({color:0xcdb98c,emissive:0x2a2418}));   // 그랜드 센트럴 크림색 돌
CX.lmWall=(lm,X)=>lm.dakota?dakotaMat(X):lm.gct?gctMat():null;
// 글자판: 어두운 띠에 흰 글자(밤에도 보이게 늘 밝게)
const textPlane=(X,txt,w,h,bg,fg,glow)=>{const W=1024,H=Math.round(W*h/w),[c,x]=X.cnv(W,H);if(bg){x.fillStyle=bg;x.fillRect(0,0,W,H)}
  x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';x.font='900 '+Math.round(H*.62)+'px "Arial Black",Arial,sans-serif';if(glow){x.shadowColor=glow;x.shadowBlur=H*.18}
  x.fillText(txt,W/2,H/2+H*.04);const t=new THREE.CanvasTexture(c);t.anisotropy=X.aniso;return new THREE.Mesh(new THREE.PlaneGeometry(w,h),new THREE.MeshBasicMaterial({map:t,transparent:!bg,side:THREE.DoubleSide}))};
CX.landmark=(lm,b,X)=>{
    if(lm.ball){let cx=0,cz=0;for(const p of b.pts){cx+=p[0];cz+=p[1]}cx/=b.pts.length;cz/=b.pts.length;   // 새해 공
      const pole=new THREE.Mesh(new THREE.CylinderGeometry(.15,.2,9,8),X.ironMat);pole.position.set(cx,b.h+4.5,cz);X.scene.add(pole);
      const ball=new THREE.Mesh(new THREE.IcosahedronGeometry(2.4,1),new THREE.MeshBasicMaterial({color:0xd8f0ff}));ball.position.set(cx,b.h+9.5,cz);X.scene.add(ball);
      const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:X.texGlow,color:0x9fd8ff,transparent:true,opacity:.8,depthWrite:false,blending:THREE.AdditiveBlending}));gl.position.copy(ball.position);gl.scale.set(14,14,1);X.scene.add(gl)}
    if(lm.dakota){const [x0,z0,x1,z1]=b.bb,h=b.h,cu=new THREE.MeshLambertMaterial({color:0x5f9a84,emissive:0x16302a}),slate=new THREE.MeshLambertMaterial({color:0x4a4a58,emissive:0x111118});   // 경사 지붕, 박공, 모서리 탑(구리 지붕)
      const w=x1-x0,d=z1-z0,roof=new THREE.Mesh(new THREE.CylinderGeometry(0,1,1,4,1).rotateY(Math.PI/4),slate);roof.scale.set(w*.72,9,d*.72);roof.position.set((x0+x1)/2,h+4.5,(z0+z1)/2);X.scene.add(roof);
      for(const [cx,cz] of [[x0+3,z0+3],[x1-3,z0+3],[x0+3,z1-3],[x1-3,z1-3]]){const t=new THREE.Mesh(new THREE.BoxGeometry(5,4,5),dakotaMat(X));t.position.set(cx,h+2,cz);X.scene.add(t);
        const c=new THREE.Mesh(new THREE.ConeGeometry(3.6,7,4).rotateY(Math.PI/4),cu);c.position.set(cx,h+7.5,cz);X.scene.add(c)}
      for(let k=0;k<5;k++){const gx=x0+w*(.18+k*.16);for(const gz of [z0+.3,z1-.3]){const gb=new THREE.Mesh(new THREE.CylinderGeometry(0,2.4,3.2,3).rotateX(gz<z0+1?-Math.PI/2:Math.PI/2).rotateZ(Math.PI/2),cu);gb.position.set(gx,h+1.6,gz);X.scene.add(gb)}}}

    if(lm.cathedral){const [x0,z0,x1,z1]=b.bb,wx=x0+5.5;   // 5번가 쪽(서쪽)에 첨탑 두 개, 장미창
      for(const tz of [z0+6,z1-6]){const tw=new THREE.Mesh(X.buildingGeo(9,64,9),[X.stoneMat,X.stoneMat,X.spireMat,X.spireMat,X.stoneMat,X.stoneMat]);tw.position.set(wx,0,tz);X.scene.add(tw);
        const sp=new THREE.Mesh(new THREE.ConeGeometry(5.4,40,8),X.spireMat);sp.position.set(wx,64+20,tz);X.scene.add(sp);
        for(const [ox,oz] of [[-4,-4],[4,-4],[-4,4],[4,4]]){const pn=new THREE.Mesh(new THREE.ConeGeometry(.7,7,6),X.spireMat);pn.position.set(wx+ox,64+3.5,tz+oz);X.scene.add(pn)}}
      {const roof=new THREE.Mesh(new THREE.CylinderGeometry(0,(z1-z0)/2*.75,14,4,1).rotateY(Math.PI/4).scale(1,1,1),X.spireMat);}
      const rose=new THREE.Mesh(new THREE.CircleGeometry(4.2,24),new THREE.MeshBasicMaterial({color:0xffb46a}));rose.position.set(x0-.15,30,(z0+z1)/2);rose.rotation.y=-Math.PI/2;X.scene.add(rose);
      const door=new THREE.Mesh(new THREE.PlaneGeometry(5,9),new THREE.MeshBasicMaterial({color:0xffd9a0}));door.position.set(x0-.15,4.5,(z0+z1)/2);door.rotation.y=-Math.PI/2;X.scene.add(door)}
    if(lm.metlife){const [x0,z0,x1,z1]=b.bb,cx=(x0+x1)/2,cz=(z0+z1)/2,rx=(x1-x0)*.42,rz=Math.min(20,(z1-z0)*.2),H=62,y0=b.h;   // 실제(246m)보다 낮게: 낮은 운전 카메라에서 꼭대기 글자가 화면에 들어오게(사용자 선택)   // 넓은 팔각 판 모양 타워, 꼭대기 MetLife 글자(남북 양쪽)
      const oct=(r1,h)=>new THREE.CylinderGeometry(1,1,h,8).rotateY(Math.PI/8);
      const t=new THREE.Mesh(oct(1,H),X.windowMat('#77748a',X.COOL,.55,77));t.scale.set(rx,1,rz);t.position.set(cx,y0+H/2,cz);X.scene.add(t);
      const band=new THREE.Mesh(oct(1,14),new THREE.MeshLambertMaterial({color:0x2a2836,emissive:0x0a0a12}));band.scale.set(rx*1.02,1,rz*1.04);band.position.set(cx,y0+H-7,cz);X.scene.add(band);
      for(const sg of [-1,1]){const sgn=textPlane(X,'MetLife',rx*.76,11,null,'#ffffff','#7fd0ff');sgn.material.fog=false;sgn.position.set(cx,y0+H-7,cz+sg*(rz*1.04*Math.cos(Math.PI/8)+.25));if(sg<0)sgn.rotation.y=Math.PI;X.scene.add(sgn)}}

    if(lm.helmsley){const [x0,z0,x1,z1]=b.bb,cx=(x0+x1)/2,cz=(z0+z1)/2,h=b.h,cu=new THREE.MeshLambertMaterial({color:0x5f9a84,emissive:0x16302a}),gold=new THREE.MeshBasicMaterial({color:0xe0b04a});   // 초록 피라미드 지붕, 탑, 금빛 꼭대기, 북쪽 아치 두 개
      const w=Math.min(28,(x1-x0)*.4),d=Math.min(22,(z1-z0)*.5);
      const roof=new THREE.Mesh(new THREE.CylinderGeometry(0,1,1,4,1).rotateY(Math.PI/4),cu);roof.scale.set(w*.72,14,d*.72);roof.position.set(cx,h+7,cz);X.scene.add(roof);
      const tw=new THREE.Mesh(new THREE.BoxGeometry(6,10,6),cu);tw.position.set(cx,h+14+5,cz);X.scene.add(tw);
      const tip=new THREE.Mesh(new THREE.ConeGeometry(4,9,4).rotateY(Math.PI/4),gold);tip.position.set(cx,h+24+4.5,cz);X.scene.add(tip);
      const dark=new THREE.MeshBasicMaterial({color:0x140e1c});for(const ox of [-6,6]){const a=new THREE.Mesh(new THREE.PlaneGeometry(8,10),dark);a.position.set(cx+ox,5,z0-.2);a.rotation.y=Math.PI;X.scene.add(a);
        const top=new THREE.Mesh(new THREE.CircleGeometry(4,16,0,Math.PI),dark);top.position.set(cx+ox,10,z0-.2);top.rotation.y=Math.PI;X.scene.add(top)}}

    if(lm.gct){const [x0,z0,x1,z1]=b.bb,cx=(x0+x1)/2,fz=z1+.25,h=b.h;   // 42가 쪽(남쪽) 정면: 큰 아치 창 3개, 글자, 시계, 조각상
      const warm=new THREE.MeshBasicMaterial({color:0xffe2a0}),frame=new THREE.MeshBasicMaterial({color:0x8a7650}),stone=gctMat();
      for(const ox of [-26,0,26]){const W=13,top=Math.min(h-12,32),sh=new THREE.Shape();sh.moveTo(-W/2,6);sh.lineTo(W/2,6);sh.lineTo(W/2,top-W/2);sh.absarc(0,top-W/2,W/2,0,Math.PI,false);sh.lineTo(-W/2,6);
        const a=new THREE.Mesh(new THREE.ShapeGeometry(sh,12),warm);a.position.set(cx+ox,0,fz);X.scene.add(a);
        for(const [bw,bh,by,bx] of [[.5,top-6,(6+top)/2,0],[W,.5,(6+top)/2,0]]){const m=new THREE.Mesh(new THREE.PlaneGeometry(bw,bh),frame);m.position.set(cx+ox+bx,by,fz+.05);X.scene.add(m)}}
      for(const ox of [-39,-13,13,39]){const col=new THREE.Mesh(new THREE.BoxGeometry(3,h-6,1.2),stone);col.position.set(cx+ox,(h-6)/2,fz+.4);X.scene.add(col)}
      // 지붕 위 장식은 실제의 약 2배(사용자 선택): 42가를 비스듬히 지나가도 보이게
      const ped=new THREE.Shape();ped.moveTo(-28,0);ped.lineTo(28,0);ped.lineTo(0,18);ped.lineTo(-28,0);const pm=new THREE.Mesh(new THREE.ShapeGeometry(ped),new THREE.MeshLambertMaterial({color:0xd8c493,emissive:0x3a3020,side:THREE.DoubleSide}));pm.position.set(cx,h,fz);X.scene.add(pm);
      const tx=textPlane(X,'GRAND CENTRAL',60,7,null,'#ffffff','#ffcf70');tx.material.fog=false;tx.position.set(cx,h-5,fz+.35);X.scene.add(tx);
      const cy=h+8,R=7;const clk=new THREE.Mesh(new THREE.CircleGeometry(R,32),new THREE.MeshBasicMaterial({color:0xfff4d6,fog:false}));clk.position.set(cx,cy,fz+.15);X.scene.add(clk);
      const ring=new THREE.Mesh(new THREE.RingGeometry(R,R+1.3,32),new THREE.MeshBasicMaterial({color:0xb08a3a,fog:false}));ring.position.set(cx,cy,fz+.16);X.scene.add(ring);
      for(const [len,ang] of [[5,0],[3.5,-2.0]]){const hd=new THREE.Mesh(new THREE.PlaneGeometry(.7,len),new THREE.MeshBasicMaterial({color:0x222222}));hd.geometry.translate(0,len/2,0);hd.position.set(cx,cy,fz+.2);hd.rotation.z=ang;X.scene.add(hd)}
      const verd=new THREE.MeshLambertMaterial({color:0x7c9a84,emissive:0x2a4a38});const body=new THREE.Mesh(new THREE.ConeGeometry(6,14,8),verd);body.position.set(cx,h+22,fz-2.5);X.scene.add(body);
      const head=new THREE.Mesh(new THREE.SphereGeometry(2.4,12,8),verd);head.position.set(cx,h+31,fz-2.5);X.scene.add(head);
      for(const sg of [-1,1]){const fig=new THREE.Mesh(new THREE.ConeGeometry(3.6,10,8),verd);fig.position.set(cx+sg*13,h+11,fz-2.5);X.scene.add(fig)}
      const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:X.texGlow,color:0xffcf70,transparent:true,opacity:.45,depthWrite:false,blending:THREE.AdditiveBlending}));gl.position.set(cx,cy,fz+1);gl.scale.set(40,40,1);X.scene.add(gl)}
};
// 링컨센터 광장 분수
CX.afterLandmarks=X=>{
for(const lm of X.LANDMARKS){
    if(lm.fountain){let fx=lm.x,fz=lm.z;if(X.inBuilding(fx,fz,9)){let bd=1e9;for(let a=0;a<12;a++)for(const r of [14,22,30]){const x=lm.x+Math.cos(a/12*6.28)*r,z=lm.z+Math.sin(a/12*6.28)*r;if(!X.inBuilding(x,z,9)&&X.roadD(x,z)<-6&&r<bd){bd=r;fx=x;fz=z}}}   // 링컨센터 광장 분수
      const st=new THREE.MeshLambertMaterial({color:0x2a2630,emissive:0x0c0a10}),wt=new THREE.MeshPhongMaterial({color:0x6fb8ff,emissive:0x1a4a80,specular:0xffffff,shininess:120});
      const rim=new THREE.Mesh(new THREE.CylinderGeometry(7,7.3,.7,28,1,true),st);rim.position.set(fx,.35,fz);X.scene.add(rim);
      const pool=new THREE.Mesh(new THREE.CircleGeometry(7,28).rotateX(-Math.PI/2),wt);pool.position.set(fx,.55,fz);X.scene.add(pool);
      const jet=new THREE.Mesh(new THREE.CylinderGeometry(.25,1.2,5,10),new THREE.MeshBasicMaterial({color:0xd8f0ff,transparent:true,opacity:.65}));jet.position.set(fx,3,fz);X.scene.add(jet);
      const gl=new THREE.Sprite(new THREE.SpriteMaterial({map:X.texGlow,color:0x9fd8ff,transparent:true,opacity:.6,depthWrite:false,blending:THREE.AdditiveBlending}));gl.position.set(fx,2,fz);gl.scale.set(16,8,1);X.scene.add(gl);
      lm.fx=fx;lm.fz=fz}
}
};
return CX})();
