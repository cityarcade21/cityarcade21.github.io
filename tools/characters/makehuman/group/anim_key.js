// 자세 사이를 이어 움직이기(2026-12-13 촬영10-2): KEY(이름)로 세 사람 지금 상태(뼈 위치·회전, 몸 자리, 표정)를 저장하고
// BLEND([[키A,키B,u,ua],..])로 사람마다 두 키 사이를 섞는다. u 몸, ua 팔·손·손가락(먼저 움직여 가리기가 앞서게)
window.KEYS = window.KEYS || {};
const __ARM = /clavicle|upperarm|lowerarm|hand|thumb|index|middle|ring|pinky/;
window.KEY = name => { KEYS[name] = __S.MS.map(m => { const me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body');
  return { gp: m.g2.position.clone(), gq: m.g2.quaternion.clone(), b: me.skeleton.bones.map(b => [b.position.clone(), b.quaternion.clone()]),
    mo: m.morphMeshes.map(([x]) => Array.from(x.morphTargetInfluences)), sf: (window.__SITF || [])[__S.MS.indexOf(m)] || 0 } }) };
window.BLEND = L => { L.forEach((k, i) => { if (!k) return; const m = __S.MS[i], A = KEYS[k[0]][i], B = KEYS[k[1]][i], u = k[2], ua = k[3] ?? k[2];
  const me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body');
  m.g2.position.copy(A.gp).lerp(B.gp, u); m.g2.quaternion.copy(A.gq).slerp(B.gq, u);
  me.skeleton.bones.forEach((b, j) => { const w = __ARM.test(b.name) ? ua : u; b.position.copy(A.b[j][0]).lerp(B.b[j][0], w); b.quaternion.copy(A.b[j][1]).slerp(B.b[j][1], w) });
  m.morphMeshes.forEach(([x], j) => { const a = A.mo[j], c = B.mo[j]; for (let q = 0; q < a.length; q++) x.morphTargetInfluences[q] = a[q] + (c[q] - a[q]) * u });
  m.g2.updateWorldMatrix(true, true); const sf = (A.sf || 0) + ((B.sf || 0) - (A.sf || 0)) * u; if (sf > 0 && window.LEGFLOOR) { BUTTG(i, sf); LEGFLOOR(i, sf); ARMFLOOR(i); if (window.LOWDBG) LOWDBG(i); GROUND(i, 1) } else if (u > 0 && u < 1) GROUND(i) }) };
// 앉은 자세(키를 만들 때 __SITF[i]=1)는 발이 엉덩이보다 아래로 내려가 발끝으로 서고 엉덩이가 뜬다 → 무릎을 더 굽혀 발목을 엉덩이 바닥 높이에 맞춤(2026-12-13 극장2)
window.LEGFLOOR = (i, w) => { const m = __S.MS[i], { T, BB } = __S, g2 = m.g2, me = g2.children.find(c => c.isSkinnedMesh && c.name == 'body'), v = new T.Vector3();
  g2.updateWorldMatrix(true, true); me.updateMatrixWorld(true); me.skeleton.update(); const wp = b => b.getWorldPosition(new T.Vector3()); const bn = n => me.skeleton.bones.find(b => b.name == n);
  const P = wp(bn('pelvis')); let yb = 1e9; const n = me.geometry.attributes.position.count;
  for (let q = 0; q < n; q += 4) { me.boneTransform(q, v); v.applyMatrix4(me.matrixWorld); if (v.distanceTo(P) < 0.22 && v.y < yb) yb = v.y }
  const gq = g2.getWorldQuaternion(new T.Quaternion()), gi = gq.clone().invert();
  const FD = {}; for (const s of ['l', 'r']) { const fb = bn('foot_' + s), ch = fb.children.find(b => b.isBone); FD[s] = ch ? wp(ch).sub(wp(fb)).normalize().applyQuaternion(gi).toArray() : [0, -0.3, 1] } const fd0 = s => FD[s];
  for (const s of ['l', 'r']) { const cb = bn('calf_' + s), fb = bn('foot_' + s); const K = wp(cb), F = wp(fb), c = K.distanceTo(F), ty = yb + (window.LEGF_H ?? 0.075);
    if (F.y >= ty) continue;
    { // 먼저 허벅지를 들어(무릎을 세워) 발목을 올림 — 정강이만 접으면 다리가 엉덩이 밑으로 꼬였음(베스)
      const tb = bn('thigh_' + s), Hp = wp(tb), d0 = K.clone().sub(Hp), hz = new T.Vector3(d0.x, 0, d0.z); if (hz.lengthSq() < 1e-6) hz.set(0, 0, 1).applyQuaternion(gq);
      const ax = new T.Vector3().crossVectors(new T.Vector3(0, 1, 0), hz).normalize(); const q0 = tb.quaternion.clone(); const pw = tb.parent.getWorldQuaternion(new T.Quaternion());
      const setA = a => { const R = new T.Quaternion().setFromAxisAngle(ax, -a); tb.quaternion.copy(pw.clone().invert().multiply(R).multiply(pw).multiply(q0)); tb.updateWorldMatrix(false, true) };
      const fy = a => { setA(a); return wp(fb).y }; const amax = (window.LEGF_A ?? 50) * Math.PI / 180 * w;
      if (fy(amax) < ty) setA(amax); else { let lo = 0, hi = amax; for (let it = 0; it < 12; it++) { const md = (lo + hi) / 2; if (fy(md) < ty) lo = md; else hi = md } setA(hi) }
      K.copy(wp(cb)); F.copy(wp(fb)); if (F.y >= ty - 0.005) { fb.updateWorldMatrix(true, false); wdir('foot_' + s, fd0(s)); continue } }
    const tgt = Math.min(ty, F.y + (ty - F.y) * w); const ch = fb.children.find(b => b.isBone); const fd = ch ? wp(ch).sub(F) : new T.Vector3(0, -0.3, 1).applyQuaternion(gq);
    const dy = Math.max(-c * 0.999, Math.min(c * 0.999, tgt - K.y)); const h = new T.Vector3(F.x - K.x, 0, F.z - K.z); if (h.length() < 0.3 * c) { const Hp = wp(bn('thigh_' + s)); h.set(K.x - Hp.x, 0, K.z - Hp.z).negate(); if (h.lengthSq() < 1e-8) h.set(0, 0, -1).applyQuaternion(gq) }   // 발이 무릎 바로 밑이면 엉덩이 쪽으로 접음(정강이가 옆으로 엇갈리던 것) h.setLength(Math.sqrt(c * c - dy * dy));
    const d = h.add(new T.Vector3(0, dy, 0)).applyQuaternion(gi); wdir('calf_' + s, d.toArray()); fb.updateWorldMatrix(true, false); wdir('foot_' + s, fd.normalize().applyQuaternion(gi).toArray()) }
  g2.updateWorldMatrix(true, true) };
// 움직이는 중간에는 몸이 뜨거나 바닥에 묻히므로 가장 낮은 살갗 점을 바닥에 붙인다(groundFrame과 같은 방법, 점을 6개마다)
window.GROUND = (i, up) => { const m = __S.MS[i], { T } = __S, me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body'), v = new T.Vector3();
  m.g2.updateWorldMatrix(true, true); me.updateMatrixWorld(true); me.skeleton.update(); let mn = 1e9; const n = me.geometry.attributes.position.count;
  for (let q = 0; q < n; q += 6) { me.boneTransform(q, v); v.applyMatrix4(me.matrixWorld); if (v.y < mn) mn = v.y }
  const pel = me.skeleton.bones.find(b => b.name == 'pelvis'); if (up && mn >= -0.002) return; pel.position.y += (0.004 - mn) / m.g2.scale.y; m.g2.updateWorldMatrix(true, true) };

// 살갗 점의 세계 자리 = boneTransform × matrixWorld. 그 전에 me.updateMatrixWorld(true)로 bindMatrixInverse를 지금 몸 행렬에 맞춰야 한다(안 하면 g2를 옮긴 만큼 xz가 어긋남)
// 엉덩이(골반 둘레 0.22m 안 살갗) 가장 낮은 점을 바닥에 붙임. w<1이면 지금 높이와 섞음
const __butt = i => { const m = __S.MS[i], T = __S.T, me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body'), v = new T.Vector3();
  m.g2.updateWorldMatrix(true, true); me.updateMatrixWorld(true); me.skeleton.update(); const P = me.skeleton.bones.find(b => b.name == 'pelvis').getWorldPosition(new T.Vector3()); let yb = 1e9, dd = 1e9;
  const n = me.geometry.attributes.position.count; for (let q = 0; q < n; q += 4) { me.boneTransform(q, v); v.applyMatrix4(me.matrixWorld); if (v.distanceTo(P) < 0.22 && v.y < yb) yb = v.y; if (window.BDBG) dd = Math.min(dd, v.distanceTo(P)) } if (window.BDBG) console.log('LOG butt ' + yb + ' dmin ' + dd + ' P ' + P.toArray()); return yb };
window.BUTTG = (i, w) => { const m = __S.MS[i], me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body'); GROUND(i); const yb = __butt(i);
  const pel = me.skeleton.bones.find(b => b.name == 'pelvis'); pel.position.y += (0.004 - yb) * Math.min(1, w) / m.g2.scale.y; m.g2.updateWorldMatrix(true, true) };
// 바닥 밑으로 들어간 손은 팔을 굽혀 바닥 위에 짚게(ARMTO, fx_ep1n.js)
window.ARMFLOOR = i => { if (!window.ARMTO) return; const m = __S.MS[i], T = __S.T, me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body');
  for (const s of ['l', 'r']) { const h = me.skeleton.bones.find(b => b.name == 'hand_' + s); m.g2.updateWorldMatrix(true, true); const H = h.getWorldPosition(new T.Vector3());
    if (H.y < 0.05) ARMTO(i, s, [H.x, 0.05, H.z], 'relax', [0, 0.2, -1]) } };
window.LOWDBG = i => { const m = __S.MS[i], T = __S.T, me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body'), v = new T.Vector3(); me.updateMatrixWorld(true); me.skeleton.update(); const si = me.geometry.attributes.skinIndex.array;
  const lo = {}; for (let q = 0; q < me.geometry.attributes.position.count; q += 2) { me.boneTransform(q, v); v.applyMatrix4(me.matrixWorld); const bn = me.skeleton.bones[si[q * 4]].name; if (!(bn in lo) || v.y < lo[bn]) lo[bn] = v.y }
  console.log('LOG low ' + Object.entries(lo).filter(e => e[1] < 0.03).map(e => e[0] + ':' + e[1].toFixed(3)).join(' ')) };
