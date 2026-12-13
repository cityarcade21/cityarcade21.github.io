// 자세 사이를 이어 움직이기(2026-12-13 촬영10-2): KEY(이름)로 세 사람 지금 상태(뼈 위치·회전, 몸 자리, 표정)를 저장하고
// BLEND([[키A,키B,u,ua],..])로 사람마다 두 키 사이를 섞는다. u 몸, ua 팔·손·손가락(먼저 움직여 가리기가 앞서게)
window.KEYS = window.KEYS || {};
const __ARM = /clavicle|upperarm|lowerarm|hand|thumb|index|middle|ring|pinky/;
window.KEY = name => { KEYS[name] = __S.MS.map(m => { const me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body');
  return { gp: m.g2.position.clone(), gq: m.g2.quaternion.clone(), b: me.skeleton.bones.map(b => [b.position.clone(), b.quaternion.clone()]),
    mo: m.morphMeshes.map(([x]) => Array.from(x.morphTargetInfluences)) } }) };
window.BLEND = L => { L.forEach((k, i) => { if (!k) return; const m = __S.MS[i], A = KEYS[k[0]][i], B = KEYS[k[1]][i], u = k[2], ua = k[3] ?? k[2];
  const me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body');
  m.g2.position.copy(A.gp).lerp(B.gp, u); m.g2.quaternion.copy(A.gq).slerp(B.gq, u);
  me.skeleton.bones.forEach((b, j) => { const w = __ARM.test(b.name) ? ua : u; b.position.copy(A.b[j][0]).lerp(B.b[j][0], w); b.quaternion.copy(A.b[j][1]).slerp(B.b[j][1], w) });
  m.morphMeshes.forEach(([x], j) => { const a = A.mo[j], c = B.mo[j]; for (let q = 0; q < a.length; q++) x.morphTargetInfluences[q] = a[q] + (c[q] - a[q]) * u });
  m.g2.updateWorldMatrix(true, true); if (u > 0 && u < 1) GROUND(i) }) };
// 움직이는 중간에는 몸이 뜨거나 바닥에 묻히므로 가장 낮은 살갗 점을 바닥에 붙인다(groundFrame과 같은 방법, 점을 6개마다)
window.GROUND = i => { const m = __S.MS[i], { T } = __S, me = m.g2.children.find(c => c.isSkinnedMesh && c.name == 'body'), v = new T.Vector3();
  m.g2.updateWorldMatrix(true, true); me.skeleton.update(); let mn = 1e9; const n = me.geometry.attributes.position.count;
  for (let q = 0; q < n; q += 6) { me.boneTransform(q, v); v.applyMatrix4(me.matrixWorld); if (v.y < mn) mn = v.y }
  const pel = me.skeleton.bones.find(b => b.name == 'pelvis'); pel.position.y += (0.004 - mn) / m.g2.scale.y; m.g2.updateWorldMatrix(true, true) };
