/* 맨해튼 전용 코드 (ENGINE_PLAN 6단계). 엔진 index.html이 city.js·map.js 다음에 읽는다.
   엔진은 window.CITY_X의 자리만 부른다 (cities/paris/extras.js 설명 참고)
   - lmWall(lm,X): 명소 건물 벽 재질 (다코타 노란 벽돌). 없으면 엔진 기본
   - landmark(lm,b,X): 명소 건물에 붙이는 모양 (새해 공, 다코타 지붕·탑, 성당 첨탑·장미창). city.js landmarks의 ball·dakota·cathedral
   - afterLandmarks(X): 명소를 다 만든 뒤 한 번 (링컨센터 광장 분수, landmarks의 fountain) */
window.CITY_X=(()=>{
const CX={};
// 다코타: 노란 벽돌에 창이 촘촘한 벽
let _dak=null;const dakotaMat=X=>_dak||(_dak=(()=>{const m=X.windowMat('#b89a62',X.WARM,.45,31);m.color.setHex(0xe2cfa4);return m})());
CX.lmWall=(lm,X)=>lm.dakota?dakotaMat(X):null;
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
