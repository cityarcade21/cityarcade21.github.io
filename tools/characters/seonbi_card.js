// 선비 카드용 모델(2026-12-12): 잭 몸 chars/jack/outfits/base.json + 선비 옷 seonbi.json을 한 파일로 합친다 → chars/seonbi/seonbi_game.json
// 고르기 카드(chars/idle.js)만 쓴다. 게임 속 선비는 index.html kayModel이 잭 몸에 옷을 그 자리에서 입힌다. 저장소 뿌리에서: node tools/characters/seonbi_card.js
const fs=require('fs'),B=require('../../chars/jack/outfits/base.json'),O=require('../../chars/jack/outfits/seonbi.json'),L=require('../../chars/jack/outfits/list.json').find(o=>o.id==='seonbi_01');
const J='../jack/outfits/',meshes=[];
for(const m0 of B.meshes){const m=Object.assign({},m0);m.tex=J+((L.base||{})[m.name]||m.tex);
  if(m.name==='body'){const hd=new Uint8Array(m.idx.length/3),H=O.hide;for(let i=0;i<H.length;i+=2)hd.fill(1,H[i],H[i]+H[i+1]);const idx=[];for(let t=0;t<hd.length;t++)if(!hd[t])idx.push(m.idx[t*3],m.idx[t*3+1],m.idx[t*3+2]);m.idx=idx}
  meshes.push(m)}
for(const m0 of O.meshes){const m=Object.assign({},m0);m.tex=J+(L.tex[m.name]||m.tex);meshes.push(m)}
fs.writeFileSync(__dirname+'/../../chars/seonbi/seonbi_game.json',JSON.stringify({bones:B.bones,meshes}));console.log('ok',meshes.map(m=>m.name).join(','));
