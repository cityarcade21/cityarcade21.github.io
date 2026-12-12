;window.JUMP=(i,h)=>{const g2=__S.MS[i].g2;g2.position.y=g2.userData.y0+h;g2.updateWorldMatrix(true,true)};
window.BOUNCE=(i,amp)=>{const g2=__S.MS[i].g2;let me=null;g2.traverse(o=>{if(o.isSkinnedMesh&&o.name=='body'&&!me)me=o});const at=me.geometry.attributes.position;
 if(!me.userData.bw){const P=at.array,n=at.count;const o=P.slice();let ymin=1e9,ymax=-1e9;for(let v=0;v<n;v++){ymin=Math.min(ymin,P[v*3+1]);ymax=Math.max(ymax,P[v*3+1])}
  const H=ymax-ymin,nip=[];for(const sg of [1,-1]){let best=-1e9,b=0;for(let v=0;v<n;v++){const x=P[v*3]*sg,y=P[v*3+1]-ymin,z=P[v*3+2];if(x>0.25&&x<1.8&&y>0.66*H&&y<0.8*H&&z>best){best=z;b=v}}nip.push([P[b*3],P[b*3+1],P[b*3+2]])}
  const w=new Float32Array(n);for(let v=0;v<n;v++){for(const q of nip){const dx=P[v*3]-q[0],dy=P[v*3+1]-q[1],dz=P[v*3+2]-q[2];if(dz<-1.1||P[v*3]*q[0]<0)continue;const d=Math.hypot(dx,dy*1.1)/1.05;if(d<1){const s=1-d*d;const f=Math.min(1,Math.max(0,(dz+1.1)/0.9));w[v]=Math.max(w[v],s*s*f)}}}
  me.userData.bw=w;me.userData.o=o;me.userData.nip=nip}
 const w=me.userData.bw,o=me.userData.o,P=at.array;for(let v=0;v<at.count;v++){P[v*3]=o[v*3];P[v*3+1]=o[v*3+1]+amp*w[v];P[v*3+2]=o[v*3+2]-Math.abs(amp)*0.25*w[v]}at.needsUpdate=true;me.geometry.computeVertexNormals&&0;return 'LOG nip '+i+' '+JSON.stringify(me.userData.nip.map(q=>q.map(x=>x.toFixed(2))))};

;for(let i=0;i<__S.MS.length;i++){JUMP(i,0);BOUNCE(i,0)};
