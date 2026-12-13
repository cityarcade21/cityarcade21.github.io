// 페이지 안에서 쓰는 도구들(evaluate로 심음)
module.exports.setup=async(p,{W=540,H=960,DPR=2}={})=>{await p.evaluate(([W,H,DPR])=>{const G=__G,T=THREE,r=window.__R,o=r.render.bind(r);
 r.render=(a,b)=>{if(window.__mine)o(a,b)};window.__Q=[];window.__now=performance.now()+200;window.requestAnimationFrame=cb=>{window.__Q.push(cb);return 1};
 window.__cam=new T.PerspectiveCamera(40,W/H,.1,6000);r.setPixelRatio(DPR/(window.devicePixelRatio>1?1:1));r.setSize(W,H,false);
 const cv=r.domElement;cv.style.cssText=`position:fixed;left:0;top:0;width:${W}px;height:${H}px;z-index:99999`;
 document.querySelectorAll('body>*').forEach(e=>{if(e!==cv&&!cv.contains(e)&&!e.contains(cv))e.style.display='none'});let pe=cv.parentElement;while(pe&&pe!==document.body){pe.style.display='block';pe.style.cssText+=';position:fixed;inset:0;z-index:99999';pe=pe.parentElement}
 G.player.mesh&&(G.player.mesh.visible=false);
 window.__load=async(ch,fit)=>{G.QS.set('char',ch);if(fit)G.QS.set('fit',fit);else G.QS.delete('fit');G.resetKay();const M=await G.kayModel();const I=G.kayInst(M);I.ch=G.kayModel.ch;I.M=M;G.scene.add(I.root);
   try{const bd=M.G.find(o=>o.name==='body');I.mo=window.Mouth?Mouth.setup(M,bd.g,null,{id:I.ch}):null;if(I.mo)I.mo.attach(I.K.B.head)}catch(e){I.mo=null;console.log('mouth',e.message)}return I};
 window.__step=(n,F)=>{for(let i=0;i<n;i++){const q=window.__Q;window.__Q=[];window.__now+=1000/F;q.forEach(cb=>{try{cb(window.__now)}catch(e){}})}};
 window.__render=()=>{const s=G.scene,c=window.__cam;c.updateMatrixWorld(true);window.__mine=1;r.render(s,c);window.__mine=0};
},[W,H,DPR])};
