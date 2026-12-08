// 1인칭 3번(눈 1.62m) + 세 가지 고침. node에서 require해 index.html 문자열에 적용
module.exports=(s,eye=1.62,k=.12,fix=true)=>{const R=(a,b)=>{if(s.split(a).length!==2)throw new Error('patch miss: '+a.slice(0,50));s=s.replace(a,b)};
 R('FP_EYE=[.42,1.36,-.6]',`FP_EYE=[.42,${eye},-.6]`);R('(camera.aspect<1?.2:.12)',`(camera.aspect<1?${k}:.12)`);
 if(!fix)return s;
 // ③ 앞유리 위 틀·기둥·백미러를 눈 높이만큼 올린다
 const d=+(eye-1.36).toFixed(2);
 R('B(1.6,.05,.05,dk,0,1.66,.28);for(const x of [-.79,.79]){const a=B(.05,.7,.05,dk,x,1.33,.45);a.rotation.x=-.5}',`B(1.6,.05,.05,dk,0,${1.66+d},.28);for(const x of [-.79,.79]){const a=B(.05,${.7+d},.05,dk,x,${1.33+d/2},.45);a.rotation.x=-.5}`);
 R('B(.2,.06,.02,dk,.05,1.6,.3);B(.18,.045,.01,glass,.05,1.6,.29);',`B(.2,.06,.02,dk,.05,${1.6+d},.3);B(.18,.045,.01,glass,.05,${1.6+d},.29);`);
 // ① 1인칭 동안 차 몸체 반짝임(반사)을 끈다
 R('function fpHide(P,on){',"function fpGloss(P,on){let r=P.inner;while(r.parent&&!r.parent.isScene)r=r.parent;r.traverse(o=>{if(!o.isMesh||!o.material)return;for(const m of [].concat(o.material)){if(on){if(m.__g)continue;m.__g={s:m.specular&&m.specular.clone(),r:m.roughness,mt:m.metalness,e:m.envMapIntensity};if(m.specular)m.specular.setRGB(0,0,0);if(m.roughness!==undefined){m.roughness=1;m.metalness=0}if(m.envMapIntensity!==undefined)m.envMapIntensity=0;m.needsUpdate=true}else if(m.__g){const g=m.__g;if(g.s)m.specular.copy(g.s);if(g.r!==undefined){m.roughness=g.r;m.metalness=g.mt}if(g.e!==undefined)m.envMapIntensity=g.e;delete m.__g;m.needsUpdate=true}}})}\nfunction fpHide(P,on){");
 R('fpOn=on;fpCar=P;','fpOn=on;fpCar=P;if(P.inner)fpGloss(P,on);if(P.wheel)P.wheel.visible=!on||camera.aspect>=1;');
 R('if(fpCar.wheel)fpCar.wheel.parent.rotation.x=WHEEL_T;','if(fpCar.inner)fpGloss(fpCar,false);if(fpCar.wheel){fpCar.wheel.visible=true;fpCar.wheel.parent.rotation.x=WHEEL_T}');
 // ② 세로 화면에서는 3D 핸들을 숨긴다(화면 핸들 조작판과 겹침). 돌릴 때마다 다시 정함
 R('camera.position.set(FP_EYE[0],FP_EYE[1],FP_EYE[2]);','{const W=player.parts.wheel;if(W)W.visible=camera.aspect>=1}camera.position.set(FP_EYE[0],FP_EYE[1],FP_EYE[2]);');
 return s};
