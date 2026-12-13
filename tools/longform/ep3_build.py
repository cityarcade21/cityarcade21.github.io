# 롱폼 3화(c팀: 블랙레이·네이비스·딥다크) 대본 → ep3.json. python tools/longform/ep3_build.py  (줄 62의 단어 수는 대본에서 실제로 세어 넣는다)
import json,re,os
S=lambda n,t:{'sec':n,'title':t}
def L(n,who,en,ko,act='',sim=0):
    d={'n':n,'who':who,'en':en,'ko':ko,'act':act}
    if sim:d['sim']=1
    return d
A=lambda n,act,dur:{'n':n,'act':act,'dur':dur}
E=[S(1,'Opening'),
L(1,'r','Hey hey hey!','헤이 헤이 헤이!','셋이 동시에',1),L(1,'n','Recording started.','녹화 시작.','',1),L(1,'d','Hello, darlings.','안녕, 자기들.','',1),
L(2,'r',"Welcome to the best three minutes of your day. I timed it.",'오늘 하루 중 최고의 3분에 온 걸 환영해. 내가 시간 재 봤어'),
L(3,'n','Incorrect. Your watch is painted on.','틀림. 네 시계는 그려진 것'),
L(4,'d','Three minutes with him. Nyx, we are being punished.','얘랑 3분이라니. 녹스, 우리 벌 받나 봐'),
L(5,'r','The cat loves me.','고양이는 날 좋아해'),
L(6,'d','She is planning your funeral.','네 장례식을 준비하는 중이야'),
L(7,'r',"See? She's thinking about me.",'봤지? 내 생각 하고 있잖아'),
L(8,'n','Proposal. Speaking order by word count. Shortest first.','제안. 말수 순서로 소개. 적은 쪽부터'),
L(9,'r','Great! So I go,','좋아! 그럼 내가—'),
L(10,'n','Last.','마지막'),
L(11,'d','Oh, I like her.','어머, 얘 마음에 드네'),
S(2,'Meet NAVIS'),
L(12,'n','Unit name: NAVIS. Half machine. Function: driving.','기체명: 네이비스. 반은 기계. 기능: 운전'),
L(13,'n','Introduction complete.','소개 끝'),
L(14,'r',"That's it? That was seven words!",'그게 다야? 일곱 단어였어!'),
L(15,'n','Seven. Correct. Your first accurate statement today.','일곱. 정확함. 오늘 네가 한 첫 번째 맞는 말'),
L(16,'d','Which half is the machine, darling?','어느 쪽 반이 기계니, 자기?'),
L(17,'n','The half that works.','일하는 쪽 반'),
L(18,'r','Do the hand thing! Show them the hand thing!','손 그거 해 봐! 손 그거 보여 줘!'),
L(19,'n','Palm laser. Output: two percent.','손바닥 레이저. 출력: 2퍼센트','손을 하늘로'),
A(20,'네이비스가 하늘로 레이저를 쏜다',2.4),
L(21,'r','She shot a cloud. The cloud is fine. Probably.','구름을 쐈어. 구름은 괜찮아. 아마도'),
L(22,'d','Two percent. Imagine her on a bad day.','2퍼센트래. 쟤 기분 나쁜 날을 상상해 봐'),
L(23,'n','I do not have bad days. I have error logs.','나에게 기분 나쁜 날은 없다. 오류 기록이 있을 뿐'),
L(24,'r','Honestly? Coolest arm in the business.','솔직히? 업계에서 제일 멋진 팔이야','칭찬'),
L(25,'n','Compliment received. Storing.','칭찬 수신. 저장 중'),
S(3,'Meet DEEPDARK'),
L(26,'d','Deepdark. I collect debts. And occasionally, souls.','딥다크. 빚을 받으러 다녀. 가끔은 영혼도'),
L(27,'r',"She's kidding.",'농담이야'),
L(28,'d','Am I?','그럴까?'),
L(29,'n','Scanning. No joke detected.','탐색 중. 농담 감지 안 됨'),
L(30,'r',"Okay, moving on! Who's the cat?",'좋아, 넘어가자! 고양이는 누구야?'),
L(31,'d','This is Nyx. She is older than this city.','얘는 녹스. 이 도시보다 나이가 많아'),
L(32,'n','Scan result: one cat. Age: three years.','탐색 결과: 고양이 한 마리. 나이: 세 살'),
L(33,'d',"She lies to machines. It's a hobby.",'얘는 기계한테 거짓말을 해. 취미야'),
L(34,'r','Can I pet her?','만져 봐도 돼?'),
L(35,'d','You have ten fingers. Do you want to keep that number?','너 손가락이 열 개지. 그 숫자 지키고 싶니?'),
L(36,'r',"...I'm good.",'…됐어, 괜찮아'),
L(37,'n','Observation. Her coat absorbs ninety-eight percent of light. Efficient.','관찰. 저 코트는 빛의 98퍼센트를 흡수한다. 효율적','칭찬'),
L(38,'d','That is the nicest thing a toaster has ever said to me.','토스터한테 들은 말 중에 제일 다정하네'),
L(39,'n','I am not a toaster.','나는 토스터가 아니다'),
L(40,'n','...I can make toast.','…토스트는 만들 수 있다','한참 뒤'),
S(4,'Meet BLACKRAY'),
L(41,'r',"Finally! The main character! Hi. It's me. BlackRay!",'드디어! 주인공 차례! 안녕. 나야. 블랙레이!'),
L(42,'r',"Mercenary. Driver. Two swords. Zero plans. And yes, I know you're watching.",'용병. 운전사. 칼 두 자루. 계획 없음. 그리고 그래, 너희가 보고 있는 거 알아','카메라를 보며'),
L(43,'d','Who is he talking to?','쟤 누구한테 말하는 거니?'),
L(44,'n','Unknown. He does this often.','알 수 없음. 자주 이럼'),
L(45,'r',"See that yellow text down there? That's me. In Korean. I sound great.",'저 아래 노란 글자 보여? 저게 나야. 한국어로. 나 멋지게 들리지','자막을 가리키며'),
L(46,'d','There is nothing down there, darling.','저 아래엔 아무것도 없어, 자기'),
L(47,'r','BlackRay. Great name. Great face. The full package.','블랙레이. 이름도 멋지고. 얼굴도 멋지고. 다 갖췄지'),
L(48,'n','You wear a mask. Face cannot be verified.','가면 착용 중. 얼굴 확인 불가'),
L(49,'r',"That's what makes it true! Heh.",'그래서 진짜인 거야! 헤헤'),
L(50,'r',"Hold on. That bus hasn't moved this whole video.",'잠깐. 저 버스 영상 내내 안 움직였어','딴소리'),
L(51,'n','Correct. The bus is parked.','정확함. 버스는 주차 중'),
L(52,'r',"Or somebody forgot to animate it. I'm just saying.",'아니면 누가 움직이게 만드는 걸 깜빡했거나. 그냥 그렇다고'),
L(53,'d','Nyx. Make him quiet.','녹스. 쟤 조용히 시켜','손을 들며'),
A(54,'딥다크의 저주 — 블랙레이는 계속 떠들지만 소리가 안 난다',4.6),
L(55,'n','Noise level: zero. I recommend keeping this setting.','소음 수치: 0. 이 설정 유지를 권장'),
L(56,'d','Five seconds of peace. My gift to the viewers.','5초의 평화. 시청자에게 주는 내 선물이야'),
L(57,'r','And that is how I got both swords back!','—그래서 칼 두 자루를 다 되찾은 거야!'),
L(58,'r','Wait. Did I miss something?','잠깐. 나 뭐 놓쳤어?'),
L(59,'nd','No.','아니','동시에'),
L(60,'d','...He is useful in a fight. I will admit that. Once.','…싸움에선 쓸모 있어. 그건 인정할게. 딱 한 번만','칭찬'),
L(61,'r',"I'm putting that on my business card.",'그거 내 명함에 넣을 거야'),
S(5,'Wrap-up'),
L(62,'n','Final report. Words spoken. BlackRay: {R}. Deepdark: {D}. NAVIS: {N}.','최종 보고. 말한 단어 수. 블랙레이 {r}. 딥다크 {d}. 네이비스 {n}'),
L(63,'r','You counted?!','그걸 셌어?!'),
L(64,'n','I count everything.','나는 전부 센다'),
L(65,'d','And he still said nothing.','그러고도 한 말은 하나도 없네'),
L(66,'r',"Okay! If you liked this, subscribe! If you didn't, subscribe anyway. We need gas money.",'자! 재밌었으면 구독! 재미없었어도 구독. 우리 기름값 필요해'),
L(67,'n','Subscribing costs zero dollars. Logical.','구독 비용 0달러. 합리적'),
L(68,'d',"Subscribe, darling. Nyx remembers who didn't.",'구독해, 자기. 녹스는 안 한 사람을 기억해'),
L(69,'r','Bye!','안녕!','셋이 동시에',1),L(69,'n','Recording ended.','녹화 종료.','',1),L(69,'d','Sweet dreams.','좋은 꿈 꿔.','',1),
L(70,'r','...Is it still recording? I have more!','…아직 찍고 있어? 나 할 말 더 있는데!'),
]
wc={'r':0,'n':0,'d':0}
for x in E:
    if 'en' in x and x['n']!=62:
        for w in x['who']:wc[w]+=len(re.findall(r"[A-Za-z']+",x['en']))
wc['n']+=9   # 줄 62의 숫자 아닌 낱말
ones='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split()
tens='x x twenty thirty forty fifty sixty seventy eighty ninety'.split()
def num(n):
    if n<20:return ones[n]
    if n<100:return tens[n//10]+('-'+ones[n%10] if n%10 else '')
    return ones[n//100]+' hundred'+(' '+num(n%100) if n%100 else '')
for x in E:
    if x.get('n')==62:
        wc['n']+=len(num(wc['r']).replace('-',' ').split())+len(num(wc['d']).replace('-',' ').split())
        nn=wc['n'];nn+=len(num(nn).replace('-',' ').split())
        x['en']=x['en'].format(R=num(wc['r']),D=num(wc['d']),N=num(nn));x['ko']=x['ko'].format(r=wc['r'],d=wc['d'],n=nn)
        print(x['en'],x['ko'])
json.dump(E,open(os.path.dirname(os.path.abspath(__file__))+'/ep3.json','w'),ensure_ascii=False,indent=0)
