# MakeHuman 자료실 표정(.mhpose, 얼굴 뼈 unit_poses 57가지) → 우리 얼굴 모양(expression units morph) 값.
# 사용: python3 -I mh2units.py <mhpose 폴더> > out.json   ({번호: {모양: 값}})
# 짝은 손으로 맞춘 근사값이다. 혀·눈동자 돌림·턱 옆/앞·볼 부풀림·입 좌우 이동은 우리 몸에 모양이 없어 버린다.
# 입은 좌우 따로 없는 모양이라 왼쪽·오른쪽 평균을 쓴다(한쪽만 웃는 표정은 양쪽으로 바뀜).
import sys,os,json
M={  # 자료실 단위: [(우리 모양, 곱)]
 'LeftUpperLidClosed':[('eye-left-closure',1)],'RightUpperLidClosed':[('eye-right-closure',1)],
 'LeftUpperLidOpen':[('eye-left-opened-up',1)],'RightUpperLidOpen':[('eye-right-opened-up',1)],
 'LeftLowerLidUp':[('eye-left-slit',.6)],'RightLowerLidUp':[('eye-right-slit',.6)],
 'LeftCheekUp':[('eye-left-slit',.35),('nose-left-elevation',.2)],'RightCheekUp':[('eye-right-slit',.35),('nose-right-elevation',.2)],
 'LeftBrowDown':[('eyebrows-left-down',1)],'RightBrowDown':[('eyebrows-right-down',1)],
 'LeftInnerBrowUp':[('eyebrows-left-inner-up',1)],'RightInnerBrowUp':[('eyebrows-right-inner-up',1)],
 'LeftOuterBrowUp':[('eyebrows-left-extern-up',1)],'RightOuterBrowUp':[('eyebrows-right-extern-up',1)],
 'MouthLeftPullUp':[('mouth-corner-puller',.5),('mouth-elevation',.1)],'MouthRightPullUp':[('mouth-corner-puller',.5),('mouth-elevation',.1)],
 'MouthLeftPullDown':[('mouth-depression',.5)],'MouthRightPullDown':[('mouth-depression',.5)],
 'MouthLeftPullSide':[('mouth-retraction',.5)],'MouthRightPullSide':[('mouth-retraction',.5)],
 'MouthLeftPlatysma':[('neck-platysma',.5),('mouth-depression-retraction',.25)],'MouthRightPlatysma':[('neck-platysma',.5),('mouth-depression-retraction',.25)],
 'JawDrop':[('mouth-open',1)],'JawDropStretched':[('mouth-open',.9),('mouth-retraction',.2)],
 'LipsKiss':[('mouth-pursing',.8),('mouth-protusion',.4)],
 'UpperLipForward':[('mouth-protusion',.5)],'lowerLipForward':[('mouth-eversion',.5)],
 'UpperLipUp':[('mouth-upward-retraction',1)],'UpperLipStretched':[('mouth-retraction',.3),('mouth-parling',.2)],
 'UpperLipBackward':[('mouth-compression',.4)],'lowerLipBackward':[('mouth-compression',.4)],
 'lowerLipUp':[('mouth-compression',.5)],'lowerLipDown':[('mouth-depression-retraction',.6),('mouth-parling',.3)],
 'NasolabialDeepener':[('mouth-corner-puller',.15),('nose-left-elevation',.25),('nose-right-elevation',.25)],
 'NoseWrinkler':[('nose-compression',.6),('nose-left-elevation',.5),('nose-right-elevation',.5)],
 'ChinDown':[('mouth-open',.3)],
}
out={}
d=sys.argv[1]
for fn in sorted(os.listdir(d),key=lambda s:int(s.split('.')[0])):
    J=json.load(open(os.path.join(d,fn),encoding='utf-8',errors='ignore'))
    r={}
    for k,v in J.get('unit_poses',{}).items():
        for u,c in M.get(k,[]): r[u]=r.get(u,0)+v*c
    # 입을 크게 벌린 채 윗입술 올림·옆으로 당김·입술 다물기·내밀기를 함께 쓰면 몸의 입속 살이 볼 밖으로 나온다(2026-12-14 자산2) → 벌린 만큼 줄임
    if r.get('mouth-open',0)>1: r['mouth-open']=1
    o=r.get('mouth-open',0)
    if o>.3:
        f=max(.15,1-(o-.3)*1.2)
        for k in ('mouth-upward-retraction','mouth-retraction','mouth-depression-retraction','mouth-compression','mouth-protusion','mouth-eversion'):
            if k in r: r[k]*=f
    out[fn.split('.')[0]]={k:round(min(1.2,v),3) for k,v in sorted(r.items()) if v>=.02}
print(json.dumps(out,ensure_ascii=False,indent=0))
