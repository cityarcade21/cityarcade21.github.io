window.WRIST=(i)=>{const m=__S.MS[i],{T}=__S,B=m.BB;m.g2.updateWorldMatrix(true,true);const w=n=>B[n].getWorldPosition(new T.Vector3());let o=[];
 for(const s of ['l','r']){const e=w('lowerarm_'+s),h=w('hand_'+s),md=w('middle_01_'+s),ix=w('index_01_'+s),pk=w('pinky_01_'+s);
  const fa=h.clone().sub(e).normalize(),hd=md.clone().sub(h).normalize();const ang=Math.acos(Math.max(-1,Math.min(1,fa.dot(hd))))*180/Math.PI;
  const across=ix.clone().sub(pk).normalize();const pn=new T.Vector3().crossVectors(hd,across).normalize();if(s=='l')pn.negate();
  o.push(s+':bend '+ang.toFixed(0)+' palmN '+pn.toArray().map(x=>x.toFixed(2)).join(','))}
 window.__LOG='LOG '+o.join(' | ')};
