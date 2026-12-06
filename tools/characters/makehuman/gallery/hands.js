// 손 모양 2판(2026-12-05 케이 11): enh.js의 hand()는 모든 마디를 손가락 마디선(kn) 둘레로 굽혀서 많이 굽히면 손가락이 옆으로 말린다(달팽이 모양).
// 여기서는 fight.js의 fist()처럼 마디마다 "뼈 방향 × 손바닥 법선" 축으로 굽힌다. f: 손가락별 [뿌리, 둘째, 끝] 굽힘(도), sp: 벌림(도, 검지 기준), t: 엄지 [뿌리 손바닥 쪽으로, 첫 마디, 끝 마디].
window.HANDS2={
 relax:{f:[[14,22,12],[18,26,14],[22,30,16],[26,34,18]],sp:4,t:[18,10,10]},
 open:{f:[[2,2,1],[2,2,1],[2,2,1],[3,2,1]],sp:9,t:[-6,0,0]},
 soft:{f:[[22,34,20],[28,40,22],[34,46,24],[40,50,26]],sp:3,t:[28,14,14]},
 point:{f:[[2,4,2],[78,92,40],[84,96,42],[88,98,44]],sp:2,t:[52,28,30]},
 v:{f:[[2,3,2],[2,3,2],[80,96,42],[86,98,44]],sp:10,t:[56,30,32]},
 thumb:{f:[[86,96,40],[88,98,42],[90,98,44],[90,98,44]],sp:0,t:[-14,-6,-4]}
};
window.hand2=(s,name)=>{const {BB,qa,T,M}=__S;const H=HANDS2[name]||HANDS2.relax;const V=a=>new T.Vector3(a[0],a[1],a[2]);
 const bh=n=>V(M.bones.find(x=>x.name===n).head),bt=n=>V(M.bones.find(x=>x.name===n).tail);const sd=s=='l'?1:-1;
 const h=bh('hand_'+s),n=new T.Vector3().crossVectors(bh('index_01_'+s).sub(h),bh('pinky_01_'+s).sub(h)).normalize().multiplyScalar(-sd);
 ['index','middle','ring','pinky'].forEach((f,fi)=>{const spr=(H.sp||0)*[1,0,-0.8,-1.6][fi]*sd;
  ['01','02','03'].forEach((j,k)=>{const nm=f+'_'+j+'_'+s;const d=bt(nm).sub(bh(nm)).normalize();const a=H.f[fi][k];
   if(j=='01'&&spr){const q=qa(n,spr);const d2=d.clone().applyQuaternion(q);BB[nm].quaternion.copy(qa(new T.Vector3().crossVectors(d2,n),a)).multiply(q)}
   else BB[nm].quaternion.copy(qa(new T.Vector3().crossVectors(d,n),a))})});
 const pal=bh('middle_01_'+s).sub(h).normalize();
 ['01','02','03'].forEach((j,k)=>{const nm='thumb_'+j+'_'+s;const d=bt(nm).sub(bh(nm)).normalize();const ax=k==0?pal:new T.Vector3().crossVectors(d,n).normalize();BB[nm].quaternion.copy(qa(ax,(k==0?sd:1)*H.t[k]))});
 BB['hand_'+s].updateWorldMatrix(false,true)};
// 2026-12-06 사용자 승인(케이 11): 사진용 손 동작은 2판이 기본. HANDS2에 있는 이름은 hand2로, 없는 이름(fist 등)은 예전 hand()로.
if(!window.__hand1){window.__hand1=window.hand;window.hand=(s,n)=>HANDS2[n]?hand2(s,n):__hand1(s,n)}
