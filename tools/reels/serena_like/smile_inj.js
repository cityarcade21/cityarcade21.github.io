// 입꼬리 올리기(이 릴스 전용): window.__SMA = 웃음 정도. mo.set을 감싸서 매번 원래 자리에서 다시 계산
window.__SMA=0;window.__smileOn=async id=>{const c=await __mt.get(id),mo=c.mo;if(mo._wrap)return;const g=c.body.geometry,A=g.attributes.position,a=A.array,o0=mo.o0,hw=mo.hw,yL=mo.yL,zF=mo.zF;
 const L=[];for(let i=0;i<A.count;i++){const x=o0[i*3],y=o0[i*3+1],z=o0[i*3+2];if(Math.abs(x)<1.9*hw&&Math.abs(y-yL)<1.3*hw&&z>zF-.9*hw)L.push(i)}
 const ss=(e0,e1,v)=>{const t=Math.min(1,Math.max(0,(v-e0)/(e1-e0)));return t*t*(3-2*t)},orig=mo.set;
 mo.set=(op,ro)=>{for(const i of L){a[i*3]=o0[i*3];a[i*3+1]=o0[i*3+1];a[i*3+2]=o0[i*3+2]}orig(op,ro);const amt=window.__SMA;if(amt){
  for(const i of L){const x=o0[i*3],y=o0[i*3+1],ax=Math.abs(x)/hw,wx=ss(.15,.95,ax)*(1-ss(1.1,1.9,ax)),wy=1-ss(.2,1.3,Math.abs(y-yL)/hw);
   a[i*3+1]+=amt*.32*hw*wx*wy;a[i*3]+=Math.sign(x)*amt*.1*hw*wx*wy;a[i*3+2]-=amt*.05*hw*wx*wy}}A.needsUpdate=true};mo._wrap=1};
