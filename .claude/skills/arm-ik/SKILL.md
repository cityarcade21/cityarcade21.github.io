---
name: arm-ik
description: 팔 IK(손을 머리 둘레 목표 자리에 놓기). MakeHuman 인물(딥다크·케이 등)의 사진·자세에서 "팔 머리 뒤", "깍지", "손을 머리 위로", "팔이 얼굴 앞을 지나간다", "팔이 머리를 뚫는다" 같은 일이 있을 때 쓴다. setPose 팔 값을 손으로 맞추지 않고 목표 자리에서 거꾸로 찾는다.
---

# 팔 IK (2026-12-11 딥다크8, 사용자 선택 A 뒤통수 깍지)

## 쓰는 법

- 파일: `tools/characters/makehuman/gallery/armik.js`. `gallery/run.py`가 `EXTRA=armik.js`로 읽는다(yoga.js와 함께면 `EXTRA=yoga.js,armik.js`).
- 장면 `o.post` 끝에 `;armIK(P,{l:"back",r:"back"})`를 붙인다. P는 그 장면 자세이며, 찾은 값으로 `P.arms`를 고치고 setPose를 다시 한다.
- 목표 이름: `back` 뒤통수 깍지(**기본, 사용자 확정**) / `top` 정수리 위 / `neck` 목 뒤 / `wide` 귀 옆 넓게(손바닥이 펴진 채 떠 보여 어색함) / 또는 머리 중심 기준 `[[손목 x,y,z],[손바닥 x,y,z]]`(머리 반지름 단위, x=인물 왼쪽, z=앞).
- 한쪽만: `{l:"back"}`. 기존 값에서 출발: `armIK(P,w,{keep:1})`. 디버그 공: `{debug:0.12}`(빨강 손목·파랑 손바닥 목표, 초록 머리 중심, 노랑 실제 뼈).
- 결과 오차는 `P.arms.l.err`(작을수록 좋음).

## 원리

- 비용 = 손목·손바닥(가운뎃손가락 뿌리) 두 점과 목표 거리 제곱 + 위팔·팔뚝·손이 머리 공을 뚫으면 벌점 + 얼굴 앞을 지나면 벌점.
- 거친 격자(raise·fwd·elbow·twist)로 출발점을 고른 뒤 좌표 하강(걸음 24→1.5도). 앞에서 멈추는 국소 최소를 피하려고 격자가 필요하다.
- 머리 크기는 몸 점(head 뼈 위 정수리, 앞뒤 폭)으로 잰다. head 뼈 길이로 재면 목표가 머리 속에 들어가 실패한다(마녀7에서 겪음).

## 사진 찍을 때 주의

- run.py의 첫 장(`_0000`)은 준비용이라 버린다. `_0001`부터가 장면 순서다.
- 팔을 든 장면은 머리·손이 잘리기 쉽다. 줌인은 `d`를 키우고 `ty`를 올린다(딥다크 무릎 위 줌: 팔 들면 d 4.6·ty 1.15, 아니면 d 3.8·ty 1.05). yoga 장면은 `o.zoom` 1.5.
- 딥다크 100장 장면: `witch/shots_b40.json`(서기 40, EXTRA=armik.js) + `witch/shots_y60.json`(앉기·스트레칭·점프 20 × yaw 0·120·−120, EXTRA=yoga.js). 둘은 따로 찍는다(섞으면 yoga의 바닥 맞춤이 남아 틀어짐).
- 맨몸 사진은 커밋하지 않고 스크래치에서 파일로만 보낸다(CLAUDE.md).

## 앉은 자세(yoga)와 함께 쓰기 (2026-12-12 마녀7·사진2)

- `EXTRA=yoga.js,armik.js`. 순서: `yoga(Y,o)`로 다리·몸통 방향을 정함 → 골반 자리·회전을 저장 → `armIK(P,{l:{abs:[...]},r:{abs:[...]}},{after:AF})`.
- **`opt.after`가 꼭 필요하다**: armIK는 비용을 잴 때마다 setPose를 다시 하는데, setPose는 모든 뼈를 처음으로 돌리고 골반 높이도 바꾼다. 그대로 두면 앉은 다리가 서 있는 다리로 돌아간 채 손 자리를 찾는다. AF에서 골반 자리·회전을 되돌리고 yoga에 준 뼈(팔 빼고)를 `wdir`로 다시 놓는다.
- 목표는 `{abs:[[손목 x,y,z],[손바닥 x,y,z]]}`(g2 좌표, 모델 단위). 머리 기준 이름(back 등)은 머리 둘레용이라 허벅지·무릎 위 손에는 abs를 쓴다. 허벅지 위 자리는 뼈에서 잰다: thigh→calf 뼈 머리 사이를 k로 나눈 점 + 위로 h(허벅지 두께 반쯤, 딥다크 0.42~0.45).
- 머리 공은 서 있는 몸에서 잰 크기를 **지금 head 뼈 자리**로 옮겨 쓴다(앉으면 머리가 내려감. 예전엔 공이 서 있는 높이 허공에 남아, 머리를 피한다며 팔이 얼굴 앞으로 갔다).
- **`start`를 꼭 준다**: armIK의 거친 격자는 팔을 든 자세(raise 90~170)만 훑는다. 손을 아래(허벅지·무릎)에 둘 때는 `start:{raise:15,fwd:25,elbow:70}` 없이 돌리면 손이 무릎 사이로 처진다(사진2에서 겪음).
- 허벅지 위 손은 뼈 위로 0.42면 허벅지 속에 들어가 손이 안쪽 허벅지로 숨는다. **위로 0.85 + 바깥으로 0.3**(A)이 허벅지 윗면에 얹혀 보였다. 이때 err는 0.7대로 커도 모양은 맞다(err만 보지 말고 정면·옆 사진으로 확인).
- 화면 가운데 맞추기: groundFrame의 tx·tz는 다리 꼬기(B)처럼 다리가 한쪽으로 가면 몇 장 뒤부터 인물이 화면 왼쪽으로 잘렸다. armIK 뒤에 뼈(head·pelvis·spine_03·calf·foot·ball·hand·upperarm) 위치 범위의 가운데로 `o.tx`·`o.tz`를 다시 잡으면 맞는다.

예(투명 의자 A, 손을 허벅지에). 장면 `o.post`:

```js
const Y={thigh_l:[0.12,-0.02,1],thigh_r:[-0.12,-0.02,1],calf_l:[0.02,-1,0.05],calf_r:[-0.02,-1,0.05],foot_l:[0.05,-0.35,0.94],foot_r:[-0.05,-0.35,0.94]};
yoga(Y,o);const B=__S.BB,pp=B.pelvis.position.clone(),pq=B.pelvis.quaternion.clone();
const AF=()=>{B.pelvis.position.copy(pp);B.pelvis.quaternion.copy(pq);B.pelvis.updateWorldMatrix(true,true);for(const n of ['spine_01','spine_02','spine_03','neck_01','head','thigh_l','calf_l','foot_l','thigh_r','calf_r','foot_r'])if(Y[n])wdir(n,Y[n])};
AF();const L=n=>{B[n].updateWorldMatrix(true,false);return __S.g2.worldToLocal(B[n].getWorldPosition(new __S.T.Vector3()))};
const on=(s,k,h,out)=>{const p=L('thigh_'+s).lerp(L('calf_'+s),k);p.y+=h;p.x+=(s==='l'?1:-1)*(out||0);return p.toArray()};
armIK(P,{l:{abs:[on('l',0.45,0.85,0.3),on('l',0.72,0.85,0.3)]},r:{abs:[on('r',0.45,0.85,0.3),on('r',0.72,0.85,0.3)]}},{after:AF,start:{raise:15,fwd:25,elbow:70}});
const mn=new __S.T.Vector3(1e9,1e9,1e9),mx=mn.clone().multiplyScalar(-1),v=new __S.T.Vector3();for(const n of ['head','pelvis','spine_03','calf_l','calf_r','foot_l','foot_r','ball_l','ball_r','hand_l','hand_r','upperarm_l','upperarm_r']){B[n].getWorldPosition(v);mn.min(v);mx.max(v)}
o.tx=(mn.x+mx.x)/2;o.tz=(mn.z+mx.z)/2;o.d=4.3;o.ty=0.72;o.cy=0.72;
```

- B(다리 꼬기): 왼 허벅지 [−0.2,0.2,1]·종아리 [−0.15,−0.8,0.5]·발 [−0.1,−0.5,0.85], 두 손 모두 왼 허벅지 위(l 0.55·0.85, r 0.5·0.8, 위로 0.45, 바깥 0). 무릎 위에 두 손을 포갠 모양이 된다. start·가운데 맞추기는 A와 같이.
- 정면은 yaw 0, 옆은 yaw −90. VW=340 VH=560(보낼 사진은 510×840)이면 한 사람 전신이 들어간다. 다섯 명(케이·딥다크·세리나·네이비스·엘리자베스) 모두 같은 값으로 맞았다. 엘리자베스(공주) 몸: `claude/eloquent-mendel-rekkd3`의 princess/make_all.sh 뒤 looks에 glove 1.5(장갑 없음)·KEEPBODY=1로 make_princess → gown·piping·shoes 뺌.
