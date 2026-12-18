const {person}=require('/home/user/cityarcade21.github.io/tools/characters/pose_shot.js');
const ID=['kay','ember','bess','yujin','maypark','midori'],DX=5;
const WIDE=process.argv[3]==='wide';const row={y:9.5,z:37.5,ly:8.4,lz:0,fov:34};
const mk=(name,poses,o={})=>({name,stage:'studio',props:[],cam:(c=>WIDE&&!o.ids?{...c,z:c.z*1.18}:c)(o.cam||row),people:(o.ids||ID).map((id,i,a)=>{const n=poses[i%poses.length];const yaw=Array.isArray(o.yaw)?o.yaw[i]:(o.yaw||0);const WX=[-15,-10,-3,4.5,9.5,14.5],x=(WIDE&&a.length===6?WX[i]/5:(i-(a.length-1)/2))*(o.dx||DX),z=o.zz?o.zz[i]:0;return person(id,n,x,z,yaw)})});
const L=[
 mk('01_relaxed',['relaxed']),
 mk('02_hips',['hiphand','bothhips']),
 mk('03_wave',['wave'],{dx:5.8,cam:{y:9.5,z:47,ly:8.4,lz:0,fov:34}}),
 mk('04_peace',['peace','peace2'],{dx:5.6,cam:{y:9.5,z:41,ly:8.4,lz:0,fov:34}}),
 mk('05_cheer',['cheer','victory','fistpump']),
 mk('06_mixed',['think','cool','pockets','shy','listen','lookfar']),
 mk('07_walk',['walk'],{yaw:35}),
 mk('08_back',['behind'],{yaw:180}),
 mk('09_salute',['salute']),
 mk('10_heart',['heart','thumbs']),
 mk('11_dance',['disco','sway','salsa','sway','disco','salsa'],{dx:6.4,cam:{y:9.5,z:46,ly:8.4,lz:0,fov:34}}),
 mk('12_stretch',['stretchup','sidestretch'],{dx:5.6,cam:{y:10,z:42,ly:9,lz:0,fov:34}}),
 mk('13_feel',['laugh','surprise','proud','wink','laugh','proud'],{dx:5.8,cam:{y:9.5,z:42,ly:8.4,lz:0,fov:34}}),
 mk('14_close_left',['relaxed','hiphand','relaxed'],{ids:['kay','ember','bess'],dx:4.6,cam:{y:12.8,z:21,ly:12.4,lz:0,fov:34}}),
 mk('15_close_right',['relaxed','hiphand','relaxed'],{ids:['yujin','maypark','midori'],dx:4.6,cam:{y:12.8,z:21,ly:12.4,lz:0,fov:34}}),
 mk('16_faces',['relaxed'],{dx:3.7,cam:{y:13.6,z:38,ly:13,lz:0,fov:30}}),
 mk('17_side',['relaxed'],{yaw:90,dx:4.2}),
 mk('18_threequarter',['hiphand'],{yaw:-35,cam:{x:-6,y:10,z:39,lx:0,ly:8.4,lz:0,fov:34}}),
 mk('19_point',['point','pointup','present'],{dx:5.6,cam:{x:6,y:17,z:46,lx:0,ly:8,lz:0,fov:34}}),
 mk('20_vline',['clap','shrug'],{dx:4.4,zz:[-5,-2.5,0,0,-2.5,-5],cam:{y:10,z:35,ly:8.4,lz:-1.5,fov:34}}),
];
const P=require('/home/user/cityarcade21.github.io/tools/characters/pose_lib.js').P;
const bench=w=>[{k:'bench',x:0,z:-.6,w,h:4.8}],sit={y:9,z:40,ly:6.5,lz:0,fov:34};
const X=[
 Object.assign(mk('21_chair',['chair']),{props:bench(31),cam:sit}),
 Object.assign(mk('22_chairmix',['chaircross','chairchin','chairphone']),{props:bench(31),cam:sit}),
 mk('23_kneel',['kneel2','kneel1'],{dx:5.6,cam:{y:8,z:48,ly:5,lz:0,fov:34}}),
 mk('24_hop',['hop'],{dx:5.6,cam:{y:11,z:52,ly:10.5,lz:0,fov:34}}),
 mk('25_tuck',['tuck'],{yaw:65,dx:5.4,cam:{y:11,z:48,ly:10.5,lz:0,fov:34}}),
 mk('26_starjump',['starjump'],{dx:7.6,cam:{y:10.5,z:56,ly:9.5,lz:0,fov:34}}),
];
const m=process.argv[2];console.log(JSON.stringify(m==='x'?X:m==='fix'?L.filter(s=>/^(03|11|16)_/.test(s.name)):L));
