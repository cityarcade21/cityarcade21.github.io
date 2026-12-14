# 잭·케이 스파링 12장면(2026-12-15 잭복싱2, 사용자 "케이와 스파링 하는 전체 스샷"): python3 tools/characters/spar_jack_kay.py <장면.json> → W=1080 H=1920 node tools/characters/scene_photo.js <장면.json> <폴더> (서버 8802). 체육관 링, 잭 빨강·케이 파랑 글러브
import json,sys
RED,BLU=14232619,2842585
def P(id,x,yaw,ik,legs=None,spine=None,head=None,col=RED,z=0):
  st={'jack':{'l':[18,6,20,0],'r':[-14,8,18,0]},'kay':{'l':[12,6,22,0],'r':[-8,8,22,0]}}[id]
  o={'id':id,'x':x,'z':z,'yaw':yaw,'legs':legs or st,'flat':1,'ik':ik,'hand':{'l':'fist','r':'fist'},'w':{'fin':34},
     'prop':[{'b':'hand_l','k':'glove','s':.8,'c':col},{'b':'hand_r','k':'glove','s':.8,'c':col}]}
  if spine:o['spine']=spine
  if head:o['head']=head
  return o
G={'l':'guard','r':'guard'}
def J(ik=G,**k):return P('jack',-5,65,ik,col=RED,**k)
def K(ik=G,**k):return P('kay',5,-65,ik,col=BLU,**k)
side=lambda x=0,y=11,z=33,ly=8.6,fov=40:{'x':x-.8,'y':y,'z':z+4,'lx':-.8,'ly':ly,'lz':0,'fov':fov}
dk={'l':[30,6,60,0],'r':[-4,8,58,0]}   # 숙이기(무릎 많이)
SC=[
 ('s01_touch',side(),J({'l':'guard','r':'punch'},spine=[2,-6,0]),K({'l':'punch','r':'guard'},spine=[2,6,0])),
 ('s02_faceoff',side(z=35,ly=8.4),J(spine=[8,0,0],head=[6,0,0]),K(spine=[8,0,0],head=[6,0,0])),
 ('s03_jack_jab',side(x=6,z=32),J({'l':'punch','r':'guard'},spine=[4,-10,0]),K(spine=[10,0,14],head=[6,0,10])),
 ('s04_kay_jab',side(x=-6,z=32),J(spine=[-6,0,0],head=[-6,0,0]),K({'l':'punch','r':'guard'},spine=[4,10,0])),
 ('s05_jack_straight',side(x=4,z=31),J({'l':'guard','r':'punch'},spine=[8,-18,0]),K(legs=dk,spine=[28,0,0],head=[-14,0,0])),
 ('s06_kay_body',side(x=-4,z=31,ly=8.2),J(spine=[10,0,0],head=[8,0,0]),K({'l':'guard','r':'punch'},spine=[24,16,0],head=[-14,0,0])),
 ('s07_jack_counter',side(x=8,z=31),J({'l':'guard','r':'punch'},spine=[6,-16,0]),K(spine=[-14,0,0],head=[-8,0,0])),
 ('s08_over_kay',{'x':16,'y':15,'z':-9,'lx':-4,'ly':9.5,'lz':1,'fov':42},J(spine=[8,0,0],head=[6,0,0]),K({'l':'punch','r':'guard'},spine=[4,10,0])),
 ('s09_over_jack',{'x':-16,'y':16,'z':-9,'lx':4,'ly':9,'lz':1,'fov':42},J({'l':'punch','r':'guard'},spine=[4,-10,0]),K(spine=[10,0,0],head=[6,0,0])),
 ('s10_top',{'x':0,'y':30,'z':26,'lx':0,'ly':5,'lz':0,'fov':44},J(spine=[8,0,0],head=[6,0,0]),K({'l':'punch','r':'guard'},spine=[4,10,0])),
 ('s11_low',{'x':4,'y':3,'z':30,'lx':0,'ly':12,'lz':0,'fov':50},J({'l':'punch','r':'guard'},spine=[4,-10,0]),K({'l':'guard','r':'punch'},spine=[4,10,0])),
 ('s12_end',side(z=33),J({'l':'down','r':'down'},legs={'l':[4,4,6,0],'r':[-4,4,6,0]},head=[-4,0,0]),K({'l':'down','r':'down'},legs={'l':[2,4,6,0],'r':[-2,4,6,0]},head=[-4,0,0]))]
out=[{'name':n,'stage':'gym','cam':c,'people':[j,k]} for n,c,j,k in SC]
json.dump(out,open(sys.argv[1],'w'))
