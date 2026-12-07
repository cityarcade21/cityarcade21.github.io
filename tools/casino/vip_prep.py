import glob,shutil
from PIL import Image
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'
P={'roux':'Professions/Business_Female_02','lou':'Adults/Male_Adult_17','aldridge':'Professions/Business_Male_04','vivian':'Professions/Business_Female_04','count':'Professions/Business_Male_05','hale':'Professions/Business_Female_03','lin':'Professions/Business_Female_01','brandt':'Professions/Pilot_Male_03','rosa':'Adults/Female_Adult_11','tex':'Professions/Business_Male_07','pemberton':'Adults/Female_Adult_09'}
for k,p in P.items():
    d=R+p;n=p.split('/')[1]
    shutil.copy(d+'/Export/'+n+'.fbx',k+'.fbx')
    t=lambda s,m='RGB':Image.open(glob.glob(d+'/Textures/*_%s.tga'%s)[0]).convert(m).resize((512,512),Image.LANCZOS)
    t('body_color').save(k+'_body.jpg',quality=88);t('head_color').save(k+'_head.jpg',quality=88);(t('opacity_color','RGBA') if glob.glob(d+'/Textures/*_opacity_color.tga') else Image.new('RGBA',(4,4),(0,0,0,0))).save(k+'_opacity.png')
print('ok')
# ROSA: dress recolored red after prep (V<.5 outside boots/belt/hands, tint (165,22,38)), then conv.html with id+'.fbx' / id+'_body.jpg' names, then gltf-transform meshopt -> casino/models/vip_<id>.glb
