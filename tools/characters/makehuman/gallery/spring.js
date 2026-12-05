// 머리카락·옷 스프링(2026-12-05 케이 11 시험). springmorph.py로 spx·spy·spz 모양을 넣은 모델에서 쓴다.
// pt: 가속도를 재는 점(뼈 기준, 모델 단위. 머리는 머리카락 덩어리 가운데). 고개만 돌려도 이 점은 크게 움직여 관성이 생긴다.
// springStep(dt): 장마다 부른다. 붙은 뼈(머리카락=head, 티셔츠=spine_03)의 가속도 반대로 밀리고(관성) 기울면 아래로 처진다(중력). 감쇠 스프링으로 따라온다.
// 정지 사진 하나만 찍을 때는 springStep(0)이 중력 처짐만 준다. 값: SPR={k:강도, c:감쇠, g:처짐, a:관성}
window.SPR=Object.assign({hair:{bone:'head',pt:[0,0.6,-0.4],k:90,c:9,g:0.035,a:0.003},tee:{bone:'spine_03',pt:[0,-1.5,0],k:140,c:12,g:0.02,a:0.002}},window.SPR||{});
window.springStep=(dt)=>{const {BB,T,g2}=__S;g2.updateWorldMatrix(true,true);window.__spr=window.__spr||{};
  for(const [me,mk] of __S.morphMeshes){if(!SPR[me.name]||mk.indexOf('spx')<0)continue;const D={spx:mk.indexOf('spx'),spy:mk.indexOf('spy'),spz:mk.indexOf('spz')};
    const C=SPR[me.name],b=BB[C.bone];b.updateWorldMatrix(true,false);const p=new T.Vector3(),q=new T.Quaternion();if(C.pt)p.copy(b.localToWorld(new T.Vector3(...C.pt)));else b.getWorldPosition(p);b.getWorldQuaternion(q);
    const qi=q.clone().invert(),sc=g2.scale.y;const st=__spr[me.name]||(__spr[me.name]={o:new T.Vector3(),v:new T.Vector3(),p:p.clone(),pv:new T.Vector3()});
    // 중력: 뼈 기준의 아래 방향이 쉬는 자세의 아래(0,-1,0)에서 벗어난 만큼 목표가 옮겨진다
    const qg=new T.Quaternion();g2.getWorldQuaternion(qg);const down=new T.Vector3(0,-1,0).applyQuaternion(qi.clone().multiply(qg));const tgt=down.clone().sub(new T.Vector3(0,-1,0)).multiplyScalar(C.g*10);
    if(!dt){st.o.copy(tgt);st.v.set(0,0,0);st.p.copy(p);st.pv.set(0,0,0)}
    else{const vel=p.clone().sub(st.p).divideScalar(dt);const acc=vel.clone().sub(st.pv).divideScalar(dt);st.p.copy(p);st.pv.copy(vel);
      const al=acc.applyQuaternion(qi).multiplyScalar(-C.a/sc);   // 세계 가속도 → 뼈 기준, 모델 단위
      const n=Math.max(1,Math.ceil(dt/0.004)),h=dt/n;for(let i=0;i<n;i++){const f=tgt.clone().add(al).sub(st.o).multiplyScalar(C.k).sub(st.v.clone().multiplyScalar(C.c));st.v.add(f.multiplyScalar(h));st.o.add(st.v.clone().multiplyScalar(h))}}
    const o=st.o.clone().clampLength(0,0.6);me.morphTargetInfluences[D.spx]=o.x;me.morphTargetInfluences[D.spy]=o.y;me.morphTargetInfluences[D.spz]=o.z}};
