import json,struct,sys
def load(f):
  b=open(f,'rb').read();jl=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+jl]);bo=20+jl;bl=struct.unpack('<I',b[bo:bo+4])[0];return b,j,bo+8,bl
def headimg(j):
  for m in j['materials']:
    if m['name'].endswith('_head'):
      t=m['pbrMetallicRoughness']['baseColorTexture']['index'];return j['textures'][t]['source']
def get(f):
  b,j,bs,bl=load(f);i=headimg(j);im=j['images'][i];bv=j['bufferViews'][im['bufferView']];o=bs+bv.get('byteOffset',0);return b[o:o+bv['byteLength']],im.get('mimeType')
def put(f,data,out):
  b,j,bs,bl=load(f);i=headimg(j);im=j['images'][i];bv=j['bufferViews'][im['bufferView']]
  if len(data)>bv['byteLength']:raise Exception('too big %d>%d'%(len(data),bv['byteLength']))
  o=bs+bv.get('byteOffset',0);b=bytearray(b);b[o:o+len(data)]=data;b[o+len(data):o+bv['byteLength']]=b'\0'*(bv['byteLength']-len(data))
  bv['byteLength']=len(data);js=json.dumps(j,separators=(',',':')).encode();js+=b' '*((4-len(js)%4)%4)
  oldjl=struct.unpack('<I',b[12:16])[0];rest=bytes(b[20+oldjl:]);tot=12+8+len(js)+len(rest)
  open(out,'wb').write(b'glTF'+struct.pack('<II',2,tot)+struct.pack('<I',len(js))+b'JSON'+js+rest)
def get_i(f,i):
  b,j,bs,bl=load(f);im=j['images'][i];bv=j['bufferViews'][im['bufferView']];o=bs+bv.get('byteOffset',0);return b[o:o+bv['byteLength']]
def put_i(f,i,data,out):  # same slot, so the new file must not be bigger than the old one
  b,j,bs,bl=load(f);im=j['images'][i];bv=j['bufferViews'][im['bufferView']]
  if len(data)>bv['byteLength']:raise Exception('too big %d>%d'%(len(data),bv['byteLength']))
  o=bs+bv.get('byteOffset',0);b=bytearray(b);b[o:o+len(data)]=data;b[o+len(data):o+bv['byteLength']]=b'\0'*(bv['byteLength']-len(data))
  bv['byteLength']=len(data);js=json.dumps(j,separators=(',',':')).encode();js+=b' '*((4-len(js)%4)%4)
  oldjl=struct.unpack('<I',b[12:16])[0];rest=bytes(b[20+oldjl:]);tot=12+8+len(js)+len(rest)
  open(out,'wb').write(b'glTF'+struct.pack('<II',2,tot)+struct.pack('<I',len(js))+b'JSON'+js+rest)
if __name__=='__main__':
  import glob,os
  for f in sorted(glob.glob('/home/user/cityarcade21.github.io/casino/models/*.glb')):
    if 'anim_' in f:continue
    d,mt=get(f);n=os.path.basename(f)[:-4];open(n+('.png' if 'png' in mt else '.jpg'),'wb').write(d);print(n,mt,len(d))
