// MakeHuman 자료실 머리(hair_lib/hairfit.py 결과 json)를 게임 인물 머리뼈에 붙여 바꿔 씌우기(2026-12-14 세리나케이5, 사용자 "받은 머리를 세리나·K에게").
// 맞춤 json은 그 인물 체형(cfg)으로 hairfit.py를 돌려 만든 것(MakeHuman 좌표 = 게임 모델 좌표). 머리뼈를 따라 통째로 움직인다(머리카락이 따로 흔들리지는 않음).
// 쓰기: await HairSwap.set(P, '맞춤.json 주소', '그림 주소' 또는 null, 색 0x... 선택) / HairSwap.set(P,null) 이면 원래 머리로
window.HairSwap={SC:.913,set:async(P,url,tex,col)=>{   // SC: 게임 모델은 MakeHuman 크기의 0.913배(pipe7.sh SC=0.913)
const G=__GP,T=G.T,K=P.K;
 if(!P._hs){const hn=(K.M.meshes.find(m=>m.name==='hair')||{}).pos;let sm=null,oh=[];K.root.traverse(o=>{if(!o.isSkinnedMesh)return;if(!sm)sm=o;if(hn&&o.geometry.attributes.position.count===hn.length)oh.push(o)});P._hs={sm,oh,cur:null}}
 const H=P._hs;if(H.cur){H.cur.parent.remove(H.cur);H.cur=null}for(const o of H.oh)o.visible=!url;if(!url)return 1;
 const m=await (await fetch(url)).json(),sk=H.sm.skeleton,hb=K.B.head,i=sk.bones.indexOf(hb);
 const M4=new T.Matrix4().multiplyMatrices(sk.boneInverses[i],H.sm.bindMatrix),v=new T.Vector3(),p=new Float32Array(m.pos.length);
 for(let j=0;j<m.pos.length;j+=3){v.set(m.pos[j]*HairSwap.SC,m.pos[j+1]*HairSwap.SC,m.pos[j+2]*HairSwap.SC).applyMatrix4(M4);p[j]=v.x;p[j+1]=v.y;p[j+2]=v.z}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(m.uv,2));g.setIndex(m.idx);g.computeVertexNormals();
 const t=tex?await new Promise(r=>new T.TextureLoader().load(tex,x=>{x.encoding=T.sRGBEncoding;r(x)},undefined,()=>r(null))):null;
 const mat=new T.MeshStandardMaterial({map:t,color:col!=null?col:(t?0xffffff:0x5a3a22),roughness:.75,metalness:0,transparent:true,alphaTest:.35,side:T.DoubleSide,depthWrite:true});
 const me=new T.Mesh(g,mat);me.renderOrder=3;me.frustumCulled=false;hb.add(me);H.cur=me;return m.pos.length/3}};
