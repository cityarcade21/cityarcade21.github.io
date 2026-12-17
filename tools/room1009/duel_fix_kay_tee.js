// 춤대결4(2026-12-13): 케이 기본옷(tee_01 반바지) 옷뚫림 막기. PREJS=tools/room1009/duel_fix_kay_tee.js
// 반바지를 바깥(법선)으로 0.05 부풀림(밑단 0.25 안은 덜): 엉덩이춤에서 허벅지 앞 살이 반바지 밑단 위로 작게 비쳤음
window.INF=0.05;
(()=>{const E=+(window.INF||0.05);let so=null;K.g.traverse(o=>{if(o.isSkinnedMesh&&o.geometry.attributes.position.count==3281)so=o});if(!so)return;const g=so.geometry,P=g.attributes.position.array,N=g.attributes.normal.array;
let ymin=1e9;for(let u=1;u<P.length;u+=3)ymin=Math.min(ymin,P[u]);
for(let v=0;v<P.length;v+=3){const y=P[v+1],t=Math.min(1,Math.max(0,(y-ymin)/0.25));for(let k=0;k<3;k++)P[v+k]+=N[v+k]*E*(0.4+0.6*t)}g.attributes.position.needsUpdate=true;})();
