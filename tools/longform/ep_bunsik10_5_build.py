# 분식집 10분 5 "심야 분식집" 대본 만들기: python3 tools/longform/ep_bunsik10_5_build.py → ep_bunsik10_5.json, docs/longform_script_bunsik10_5.md
# 줄: who|영어(목소리)|한국어 자막|cam|그 밖(k=v; ...)   그 밖: on=보이는 사람, lay=자리 묶음, cap=분홍 자막, sign=간판 불(심야분식 네 글자 0/1), ps=자세(p:sleep,s:stir), show=소품(+cup,-cup), fx=효과, act=한참(앞에 긴 틈)
# '#N 제목|시각|카드 구도' 줄은 장 시작(제목 카드 2.8초). cam·lay 이름은 render5_5.js의 CAMS·LAY.
import json,os
SRC=r'''
#1 간판 불 켜기|밤 11시|clock
s|Listen up. We open at eleven. We close at sunrise.|잘 들어. 밤 11시에 열고, 해 뜨면 닫아.|front|on=spr; lay=L1; cap=사장님 세리나; ps=s:stir,r:cross
p|Yes, boss! I am so awake!|네, 사장님! 저 완전 말똥말똥해요!|close_p|cap=말똥말똥
r|Why only at night?|근데 왜 밤에만 열어?|two_sr
s|Because at night, everything tastes better.|밤에는 뭐든 더 맛있으니까.|close_s
r|And nobody can see the kitchen.|주방도 안 보이고.|close_r|cap=어두워서 다행
s|That too.|그것도 맞아.|two_sr
s|First, the sign. I will light it with magic.|먼저 간판. 마법으로 켤게.|front|cap=마법 준비
r|We have a switch.|스위치 있는데.|close_r
s|We have a wizard.|마법사도 있어.|close_s|cap=자존심
s|Light!|켜져라!|close_s|ps=s:cast
p|Oh! One letter!|오! 한 글자 켜졌다!|sign|sign=0001; cap=한 글자
r|It just says, eat.|그냥 '식'이야. 먹을 식.|sign
s|Good. That is the whole menu.|됐어. 그게 메뉴 전부야.|close_s|cap=간판 완성(?); ps=s:stir
p|Boss, what do I do?|사장님, 전 뭐 해요?|two_sp
s|You take the orders. Blackray cooks.|넌 주문 받아. 블랙레이는 요리.|two_sp
r|I am a medical student. I only cut things.|나 의대생이야. 써는 것만 해.|close_r|cap=써는 건 자신 있음
s|Then cut the kimbap.|그럼 김밥 썰어.|two_sr
r|How thin?|얼마나 얇게?|two_sr
s|Normal.|보통으로.|close_s
r|Done. Forty two slices. All the same.|끝. 마흔두 조각. 전부 똑같아.|close_r|cap=42조각; ps=r:
p|That took one second!|1초 걸렸어!|close_p|cap=닌자 김밥
s|Not with the swords.|그 칼로 썰지 마.|two_sr
r|They are clean. Mostly.|깨끗해. 거의.|close_r|cap=거의?; ps=r:cross
p|Boss, what is our best seller?|사장님, 우리 제일 잘 팔리는 게 뭐예요?|two_sp
s|We have not sold anything yet.|아직 하나도 안 팔았어.|close_s|cap=매출 0
p|So everything is tied for first!|그럼 전부 공동 1등이네요!|close_p|cap=공동 1등
r|I like her math.|쟤 계산법 마음에 들어.|close_r
r|I told my whole school we are open.|우리 학교에 다 홍보했어.|two_sr
s|How many are coming?|몇 명 온대?|close_s
r|It is exam week. Zero.|시험 기간이야. 0명.|close_r|cap=홍보 효과 0
s|Rule one. Nothing is free.|규칙 하나. 공짜는 없다.|front
r|Not even for pretty customers?|예쁜 손님한테도?|close_r
s|It comes out of your pay.|네 알바비에서 깔 거야.|close_s|cap=알바비 차감 예고
p|And rule two?|규칙 둘은요?|two_sp
s|Rule two. Nobody sleeps.|규칙 둘. 졸지 않기.|two_sp
p|Easy! Fairies never get sleepy.|쉽죠! 요정은 절대 안 졸…|close_p
r|She is asleep. Standing up.|잔다. 서서.|two_pr|cap=졸음 1회; ps=p:nod; act=한참
s|Pixie.|픽시.|close_s
p|Welcome! What can I get you!|어서 오세요! 뭐 드릴까요!|close_p|cap=자동 응대; ps=p:
r|It is me. I work here.|나야. 여기 직원.|two_pr
p|One Blackray. Coming right up.|블랙레이 하나. 금방 나갑니다.|two_pr|cap=주문 접수; ps=p:nod
s|This is going to be a long night.|긴 밤이 되겠네.|front|cap=밤 11시 3분

#2 첫 손님은 커피를 찾는다|자정|clock
k|Are you open? The sign just says, eat.|여기 열었어? 간판에 '식'만 있던데.|door|on=sprk; lay=L2d; ps=p:
p|A customer! A real one!|손님이다! 진짜 손님!|close_p|cap=첫 손님!
r|Kay! Welcome to my restaurant.|케이! 내 가게에 온 걸 환영해.|close_r2|lay=L2; ps=r:
s|My restaurant.|내 가게야.|close_s|cap=사장은 나
k|One black coffee, please.|블랙커피 하나.|two_kr
p|We do not have coffee.|커피는 없는데요.|close_p2
k|It is midnight. I need coffee.|자정이잖아. 커피가 필요해.|close_k
r|One moment.|잠깐만.|two_kr
r|Here. Black. Hot. In a paper cup.|자. 까맣고, 뜨겁고, 종이컵.|two_kr|show=+cup; cap=커피(?)
k|This is fish cake broth.|…이거 어묵 국물이잖아.|close_k|cap=어묵 국물; act=한참
r|It is a dark roast.|다크 로스트야.|close_r2
k|Okay. It is really good.|…근데 진짜 맛있네.|close_k|cap=인정
k|One more coffee.|커피 한 잔 더.|two_kr|cap=커피 2잔째
r|This one is on the house.|이건 서비스!|two_kr
s|That comes out of your pay.|그 서비스, 네 알바비에서 나가.|close_s|cap=알바비 -1
r|Worth it.|그럴 가치 있어.|close_r2
r|So, Kay. What brings you out at midnight?|그래서 케이. 이 밤에 웬일이야?|two_kr
k|My car broke down. Again.|차가 또 퍼졌어.|close_k|cap=또
r|I could drive you home.|내가 집까지 태워다 줄까?|close_r2
s|You are working until sunrise.|넌 해 뜰 때까지 근무야.|close_s|cap=퇴근 불가
r|I could drive you home at sunrise.|그럼 해 뜨면 태워다 줄게.|close_r2
k|I will walk. I like the bridge at night.|걸어갈래. 밤에 다리 걷는 거 좋아해.|close_k|cap=산책 선언
p|Ooh. Rejected.|우와. 차였다.|close_p2|cap=차임 1회
r|That was not a rejection. That was a walk.|차인 거 아니야. 산책이야.|close_r2
k|So, what is good here?|그래서, 여기 뭐가 맛있어?|front
p|Everything! I think! I have not tried anything!|전부요! 아마도요! 저도 안 먹어 봤어요!|close_p2|cap=솔직한 알바
s|The spicy rice cakes. I made them.|떡볶이. 내가 만들었어.|close_s
k|With magic?|마법으로?|close_k
s|With my hands. The magic is for the sign.|손으로. 마법은 간판용이야.|close_s
k|The sign that says, eat.|'식'만 켜진 그 간판.|close_k|cap=간판 얘기 금지
s|Extra rice cakes for you.|넌 떡 더 줄게.|side|cap=떡 추가
r|Hey! You said nothing is free!|야! 공짜는 없다며!|close_r2
s|I am the boss.|난 사장이잖아.|close_s|cap=사장 특권
r|Then an egg for Kay. From me.|그럼 케이한테 계란 하나. 내가 쏴.|two_kr
s|Minus one.|하나 차감.|close_s|cap=알바비 -2
r|Two eggs.|계란 두 개.|close_r2
s|Minus two.|둘 차감.|close_s|cap=알바비 -4
k|Are you two fighting with my food?|둘이 지금 내 밥으로 싸우는 거야?|front|show=+mount
p|Her bowl is a mountain now.|그릇이 산이 됐어요.|side|cap=떡볶이 산
k|I am not complaining.|난 불만 없어.|close_k
p|Boss. The customer is a mountain.|사장님… 손님이… 산이에요…|close_p2|cap=졸음 2회; ps=p:nod; act=한참
k|Is she okay?|쟤 괜찮아?|two_kr
r|She takes orders in her sleep. Best worker we have.|자면서 주문 받는 중이야. 우리 가게 에이스.|two_kr|cap=에이스

#3 공주님의 야식 라이브|새벽 1시|clock
b|Good evening. I am only here to look.|좋은 밤이에요. 전 구경만 하러 왔어요.|door|on=sprkb; lay=L3d; cap=구경만; ps=p:
k|Bess? It is one in the morning.|베스? 지금 새벽 1시야.|close_k
b|A princess never eats at night.|공주는 밤에 안 먹어요.|door
p|Okay! What can I get you?|네! 뭐 드릴까요?|two_bp|lay=L3
b|Nothing.|아무것도요.|close_b
b|Rice cakes. The soft ones. Extra sauce.|…떡볶이요. 말랑한 떡으로. 국물 많이.|close_b|act=한참
b|Fried dumplings on top. And an egg. Not the big one.|튀김만두 올려서. 계란도요. 큰 거 말고.|two_bp|cap=처음 치고 너무 자세함
r|You have done this before.|해 본 솜씨인데.|close_r2
b|I read about it. In a book.|책에서 읽었어요.|close_b
k|What book?|무슨 책?|close_k|cap=무슨 책?
b|A royal book.|왕실 책이요.|close_b
b|Now. Lights, please. I am going live.|자, 조명 주세요. 라이브 켤게요.|side2|show=+phone; cap=새벽 먹방 라이브
s|I will fix the lighting. With magic.|조명은 내가 할게. 마법으로.|close_s3
kr|No!|안 돼!|front|cap=만장일치
s|Light!|켜져라!|close_s3|ps=s:cast
p|Two letters now!|이제 두 글자예요!|sign|sign=0101; cap=두 글자
k|Late night snack. That is actually better.|'야식'. 오히려 좋은데?|sign
s|I meant to do that.|의도한 거야.|close_s3|cap=의도(?); ps=s:
b|Hello, my people. Tonight I am tasting street food. For research.|안녕하세요, 백성 여러분. 오늘은 길거리 음식을 시식해요. 연구용으로요.|close_b|ps=b:phone
b|I will take one small bite.|딱 한 입만 먹을게요.|close_b
p|That was the whole bowl.|한 그릇 다 드셨는데요.|two_bp|cap=한 입 = 한 그릇; show=+bowl1; act=한참
b|It was a royal bite.|왕실 기준 한 입이에요.|close_b
b|One more. For the viewers.|하나 더요. 시청자분들을 위해서.|side2|cap=시식 2그릇; show=+bowl2
r|How many viewers?|몇 명이 보는데?|close_r2
b|Three.|세 명이요.|close_b
k|That is me. I am one of them.|그중 하나 나야.|close_k|cap=시청자 1
s|I am the second.|두 번째는 나.|close_s3|cap=시청자 2
b|Then who is the third?|그럼 세 번째는 누구예요?|side2
p|Like, and subscribe.|…좋아요… 구독…|close_p3|cap=시청자 3 (수면 중); ps=p:nod; act=한참
r|Sleep number three.|졸음 3회.|close_r2|cap=졸음 3회
b|A comment! Someone wrote, who is the ninja?|댓글이 왔어요! "저 닌자 누구예요?"래요.|close_b|cap=첫 댓글
r|Tell them I am single.|싱글이라고 전해 줘.|close_r2
k|I wrote that. As a joke.|그거 내가 썼어. 장난으로.|close_k|cap=범인: 시청자 1
r|So you were thinking about me.|결국 내 생각 했다는 거네.|close_r2|cap=긍정왕
s|Minus one. For flirting at work.|하나 차감. 근무 중 작업 걸기.|close_s3|cap=알바비 -5
b|Second comment. Is that a real crown?|두 번째 댓글. "그 왕관 진짜예요?"|close_b
b|Of course it is real. Blocked.|당연히 진짜죠. 차단.|close_b|cap=차단
s|That one was me.|그거 나였어.|close_s3|cap=시청자 2 차단됨
b|Blackray. Would you feed me one? For the camera.|블랙레이. 하나 먹여 줄래요? 카메라용으로.|side2|cap=공주님의 부탁
r|Of course, Your Highness.|물론이죠, 공주님.|close_r2
r|Pixie. Feed the princess.|픽시. 공주님 먹여 드려.|close_r2|cap=하청
p|Open wide!|아 하세요!|two_bp|ps=p:
b|Not you!|너 말고요!|close_b
p|But I washed my hands!|손 씻었는데요!|two_bp
k|One more coffee.|커피 한 잔 더.|close_k|cap=커피 3잔째
b|And one more bowl for me.|저도 한 그릇 더요.|side2|cap=시식 5그릇; show=+bowl5
s|That is five tastings.|'시식'만 다섯 그릇째야.|close_s3
b|Research takes time.|연구는 시간이 걸려요.|close_b
k|Who is paying for the research?|그 연구비는 누가 내?|close_k
b|I left my purse at the palace.|지갑을 궁에 두고 왔어요.|close_b|cap=궁 = 바다 건너
r|Put it on my|내 앞으로 달아—|close_r2
s|Minus five.|다섯 차감.|close_s3|cap=알바비 -10

#4 마녀는 단것을 좋아해|새벽 2시|clock
p|Boss? The lights are scared.|사장님? 전등이 겁먹었어요.|front4|on=sprd; lay=L4d; fx=flicker; cap=오싹; ps=b:; show=-cup,-mount,-phone,+tcup
s|That was not me.|이번엔 나 아니야.|close_s
d|Good evening, darlings.|좋은 밤이야, 자기들.|door|cap=새벽 2시의 손님; fx=flicker
p|I am not here!|저 없어요!|close_p4|ps=p:peek; cap=픽시 실종
d|I can see your wings, little one.|날개 보여, 꼬마야.|close_d|lay=L4
p|Those are napkins.|이건… 냅킨이에요.|close_p4|cap=냅킨(?)
r|Welcome. What would you like?|어서 와. 뭐 줄까?|two_dr
d|Something that suffers.|고통받는 걸로.|close_d|cap=주문: 고통
r|Spicy, then.|…매운 거구나.|two_dr
d|How spicy?|얼마나 매운데?|close_d
s|People cry.|먹고 우는 사람 있어.|close_s
d|Lovely. Extra crying.|좋네. 눈물 추가.|close_d|cap=눈물 추가
k|She says it like a curse. But it is just an order.|저주처럼 말하는데 그냥 주문이야.|win_kb|on=sprdkb
b|Will she pay with a soul?|설마 영혼으로 계산하나요?|win_kb|cap=시식 7그릇째
d|I heard that. I pay with cash, princess.|다 들려. 난 현금 내, 공주님.|close_d|cap=유일한 현금 손님
s|Finally. A paying customer.|드디어. 돈 내는 손님.|close_s
r|Does the cat want anything?|고양이는 뭐 안 먹어?|two_dr
d|He wants the fish cake. All of it.|어묵 달래. 전부 다.|close_d|cap=어묵 싹쓸이 예고
r|He can have one.|하나만 줄게.|two_dr
d|He says, we will see.|"두고 보자"래.|close_d|cap=두고 보자
b|Kay. She is looking at us.|케이. 우리 쳐다봐요.|win_kb
k|Do not look back. Eat your research.|쳐다보지 마. 네 연구나 먹어.|win_kb|cap=연구나 먹어
d|Interesting.|…흠.|two_dr|show=+dbowl; act=한참
p|Is she crying? Tell me she is crying.|울어요? 운다고 해 줘요.|close_p4
d|It is not spicy.|안 매워.|close_d|cap=안 매움
s|What?|뭐?|close_s
r|I cried twice making it.|난 만들다가 두 번 울었는데.|close_r4|cap=만들다 2회 울음
d|I have tasted real darkness. This is ketchup.|난 진짜 어둠을 맛봤어. 이건 케첩이야.|close_d|cap=케첩 판정
s|Ketchup?|케첩?!|close_s
s|Fine. Magic. Make it hotter!|좋아. 마법이다. 더 맵게!|close_s|ps=s:cast
p|The sign went out!|간판 꺼졌어요!|sign|sign=0000; cap=간판 꺼짐
k|And now the rice cooker is singing.|밥솥이 노래하는데.|cooker|cap=밥솥 데뷔; fx=sing
s|It does that.|…원래 그래.|close_s|cap=원래 그럼(?); ps=s:stir; fx=sing
p|The napkin likes this song.|냅킨은 이 노래 좋대요.|close_p4|cap=냅킨의 취향; fx=sing
k|One more coffee. I am staying for the song.|커피 한 잔 더. 노래 끝까지 듣고 갈래.|win_kb|cap=커피 4잔째; fx=sing
d|Do you have anything sweet?|단 건 없어?|two_dr
r|Sweet? You?|네가? 단 거?|close_r4
d|Is that a problem?|문제 있어?|close_d
r|No, ma'am. One sweet pancake. Cinnamon inside.|아닙니다. 호떡 하나. 안에 계피 들었어.|two_dr|cap=문제 없습니다; show=+hott
d|Cinnamon.|…계피.|close_d|act=한참
d|Three more.|…세 개 더.|close_d|cap=호떡 3개 추가; act=한참
p|She smiled! I saw it!|웃었어요! 저 봤어요!|close_pR|ps=p:
d|I did not.|안 웃었어.|close_d
p|I am not here!|저 없어요!|close_p4|ps=p:peek; cap=다시 실종
d|Stand up, napkin. Have a pancake.|일어나, 냅킨. 호떡 먹어.|two_dr|cap=냅킨에게 호떡을
p|The napkin says thank you.|…냅킨이 고맙대요.|close_pR|ps=p:

#5 졸음, 그리고 속마음 한 줄|새벽 3시|clock
r|Three in the morning. The hardest hour.|새벽 3시. 제일 힘든 시간.|tab_r|on=sprkbd; lay=L5; show=-tcup,-bowl1,-bowl2,-bowl5,-dbowl,-hott; ps=p:slump,s:stir,r:
r|Pixie is down.|픽시는 쓰러졌고.|tab_p|cap=졸음 4회
s|I am not sleepy. I am resting my eyes.|난 안 졸려. 눈만 쉬는 거야.|tab_right|cap=눈만 쉬는 중; ps=s:stirnod
k|Boss. You are stirring the air.|사장님. 지금 허공 젓고 있어.|tab_right|cap=허공 젓기
s|It is a technique.|이것도 기술이야.|tab_right
b|A princess does not get sleepy.|공주는 안 졸려요.|tab_mid|ps=b:nod
b|I am simply blinking slowly.|…천천히 깜빡이는 거예요.|close_b5|cap=깜빡임 8초; act=한참
d|Amateurs. The night is my morning.|애송이들. 밤이 내 아침이야.|close_d5|ps=b:
r|I have an anatomy exam at nine.|나 9시에 해부학 시험 있어.|tab_r|cap=시험 6시간 전
k|Then why are you here?|근데 왜 여기 있어?|close_k5
r|The kimbap needed me.|김밥한테 내가 필요했어.|tab_r|cap=김밥의 부름
s|Nobody needed forty two slices.|마흔두 조각은 아무도 안 필요했어.|tab_right|cap=42조각 회수
r|Ramen. Ramen fixes everything.|라면. 라면이면 다 해결돼.|tab_right|show=+ramen; cap=새벽 3시의 라면; ps=s:
k|One pot. Six people. No fighting.|냄비 하나. 여섯 명. 싸우지 마.|tab_mid
b|I will just taste it.|저는 시식만 할게요.|close_b5
ksr|No!|안 돼!|tab_wide|cap=시식 금지
b|Then I will have a royal bite.|그럼 왕실 한 입만요.|close_b5
k|That is the whole pot!|그건 냄비째잖아!|close_k5|cap=왕실 한 입 = 한 냄비
d|You know what they say about three in the morning.|새벽 3시엔 그런 말이 있지.|close_d5
d|Nobody can lie over ramen.|라면 앞에선 거짓말을 못 해.|tab_mid|cap=라면의 법칙
r|Is that a curse?|그거 저주야?|tab_r
d|It is a tradition. One true thing each. I will know if you lie.|전통이야. 한 사람씩 진심 하나. 거짓말하면 내가 알아.|close_d5|cap=속마음 한 줄씩
r|Me first. I talk a lot because quiet scares me.|나부터. 난 조용한 게 무서워서 떠드는 거야.|tab_r|cap=블랙레이의 속마음
k|We know.|알아.|close_k5
b|We all know.|다 알아요.|close_b5|cap=다 앎
r|You could act surprised!|놀란 척이라도 해 주지!|tab_r
b|My turn. Nobody here calls me Your Highness.|제 차례요. 여기선 아무도 저를 공주님이라고 안 불러요.|close_b5|cap=베스의 속마음
b|I like it. Do not tell anyone.|…그게 좋아요. 비밀이에요.|close_b5|act=한참
k|You are still live, Bess.|베스, 아직 라이브 중이야.|tab_mid|cap=시청자 3명 전부 들음
b|Delete the internet.|…인터넷 지워 주세요.|close_b5
k|Me. I never stay anywhere for long.|나. 난 어디든 오래 안 있어.|close_k5|cap=케이의 속마음
k|But I had four coffees here. So.|근데 여기서 커피만 네 잔째야. 그러니까.|close_k5
r|It is broth.|그거 국물이야.|tab_r
k|Let me have this.|그냥 넘어가 줘.|close_k5|cap=커피라고 해 두자
s|Mine. My magic fails all the time.|나. 내 마법은 맨날 실패해.|tab_right|cap=세리나의 속마음
s|But tonight, nothing burned down. I am proud.|근데 오늘은 아무것도 안 탔어. 뿌듯해.|tab_right
k|And the rice cooker sings. That is a feature.|밥솥도 노래하잖아. 그건 장점이야.|close_k5|cap=장점
d|Mine.|내 차례.|close_d5
d|My mother baked with cinnamon. I had forgotten the smell.|우리 엄마가 계피로 빵을 구웠어. 그 냄새를 잊고 있었네.|close_d5|cap=딥다크의 속마음; act=한참
r|So that is why four pancakes.|…그래서 호떡이 네 개였구나.|tab_r|act=한참
d|Five. I hid one.|다섯 개. 하나는 숨겼어.|close_d5|cap=호떡 5개
p|I can not fly. But I deliver really fast.|…난 못 날지만… 배달은 엄청 빨라…|tab_p|cap=픽시의 속마음 (수면 중); act=한참
s|She does.|맞아, 빨라.|tab_right
k|Fastest napkin in town.|이 동네에서 제일 빠른 냅킨이야.|close_k5|cap=제일 빠른 냅킨
d|Do not wake her. She earned it.|깨우지 마. 잘 자격 있어.|tab_p
r|Okay, it is too quiet. Who wants more ramen?|…아, 너무 조용해. 라면 더 먹을 사람?|tab_r|cap=침묵 4초 컷; act=한참
ksbd|Me.|나.|tab_wide|cap=전원 손

#6 마감, 그리고 간판|새벽 5시|clock
s|Five in the morning. Let us count the money.|새벽 5시. 정산하자.|front6|on=sprkbd; lay=L6; show=-ramen,+till; cap=정산 시간; ps=s:,p:slump
s|Kay. Four coffees and one mountain.|케이. 커피 네 잔, 산 하나.|close_s6
k|I will pay you back. In the next city.|갚을게. 다음 도시에서.|close_k|cap=외상 1
s|Bess. Seven tastings.|베스. 시식 일곱 그릇.|close_s6
b|My purse is still at the palace.|지갑은 아직 궁에 있어요.|close_b|cap=외상 2
s|Deepdark. Five pancakes.|딥다크. 호떡 다섯 개.|close_s6
d|Cash. Keep the change, darling.|현금. 잔돈은 가져, 자기.|close_d6|cap=오늘 매출 전부
s|And one fish cake. For the cat.|그리고 어묵 하나. 고양이 몫.|close_s6
d|He ate six.|여섯 개 먹었어.|close_d6|cap=두고 본 결과
s|Six fish cakes.|어묵 여섯 개.|close_s6
d|He says, put it on the ninja.|"닌자 앞으로 달아"래.|close_d6|cap=고양이도 외상
r|Why me?|왜 나야?|close_r6
s|Blackray. Your pay.|블랙레이. 네 알바비.|two_sr6
r|Here it comes.|드디어.|close_r6
s|Minus ten. You owe me.|마이너스 열. 네가 나한테 줘야 돼.|two_sr6|cap=알바비 -10
r|I worked all night, and I am paying?|밤새 일했는데 내가 돈을 내?|close_r6|cap=돈 내고 일함
s|Pixie. Slept four times. Took an order every time.|픽시. 네 번 잤고, 그때마다 주문 받았어.|close_p6
s|Full pay.|전액 지급.|close_s6|cap=수면 근무 인정
r|She gets paid for sleeping?|쟤는 자고도 받아?!|close_r6
r|Fine. Put everyone on my bill.|됐어. 다 내 앞으로 달아.|close_r6|act=한참
k|Everyone?|전부 다?|close_k
r|My butler will cry. He always does.|우리 집사가 울 거야. 늘 그래.|close_r6|cap=결제: 집사 타나카
s|Paid in full. Thanks.|정산 끝. …고마워.|two_sr6|cap=오늘의 큰손
b|Blackray. That was very princely.|블랙레이, 방금 아주 왕자님 같았어요.|close_b
r|Please do not.|하지 마세요.|close_r6|cap=정중한 거절
k|The sun is coming up.|해 뜬다.|window|cap=새벽 5시 반; fx=dawn
@window|3.2|fx=dawn
s|One last thing. The sign.|마지막으로 하나만. 간판.|close_s6|fx=dawn
r|Boss, we are closing.|사장님, 우리 문 닫는데.|two_sr6|fx=dawn
s|Light!|켜져라!|close_s6|ps=s:cast; fx=dawn
k|All four letters. It works!|네 글자 다 켜졌어. 됐다!|sign6|sign=1111; cap=심야분식 점등!; fx=dawn; act=한참
d|At sunrise. Perfect timing, darling.|해 뜰 때 켜졌네. 타이밍 완벽해, 자기.|close_d6|cap=영업 종료 1분 전; fx=dawn
s|It is on. That is what matters.|켜졌잖아. 그게 중요한 거야.|close_s6|ps=s:; fx=dawn
k|Same time tomorrow night?|내일 밤에도 열어?|close_k|fx=dawn
s|It was a one night shop.|원래 하루만 하는 가게야.|close_s6|fx=dawn
b|But my research is not finished.|하지만 전 연구가 안 끝났어요.|close_b|fx=dawn
d|And I only hid one pancake.|난 호떡을 하나밖에 못 숨겼고.|close_d6|fx=dawn
k|And I like the coffee.|난 여기 커피가 좋고.|close_k|fx=dawn
s|One more night. That is all.|…딱 하루만 더. 그게 끝이야.|front6|cap=하루만 더; fx=dawn; act=한참
r|She will say that tomorrow, too.|내일도 저 말 할걸.|close_r6|cap=내일도 엽니다; fx=dawn
p|I am awake! Who wants rice cakes!|저 깼어요! 떡볶이 드실 분!|close_p6|ps=p:; cap=이제 깸; fx=dawn
ksbrd|We are closed!|문 닫았어!|front6|cap=영업 종료; fx=dawn
p|Good night, then.|…그럼 안녕히 주무세요.|close_p6|ps=p:slump; cap=졸음 5회; fx=dawn; act=한참
'''
NAME={'k':'케이','s':'세리나','b':'베스','p':'픽시','r':'블랙레이','d':'딥다크'}
out=[];md=['# 분식집 10분 5 — 심야 분식집 (읽기용 대본)','','밤에만 여는 분식집. 세리나가 사장, 픽시·블랙레이가 알바, 케이·베스·딥다크가 밤손님.','만든 곳: `tools/longform/ep_bunsik10_5_build.py`(이 문서와 `ep_bunsik10_5.json`을 함께 만듦). 괄호 안은 분홍 자막.',''];n=0;sec=0
for ln in SRC.strip().split('\n'):
  ln=ln.strip()
  if not ln: continue
  if ln[0]=='@':   # 말 없는 장면(초)
    f=ln[1:].split('|');n+=1;e={'n':n,'act':'beat','dur':float(f[1]),'cam':f[0]}
    for kv in f[2].split(';'):
      k,v=kv.strip().split('=',1);e[k]=v
    out.append(e);md.append('- *(말 없이 '+f[1]+'초: 창밖으로 해가 뜬다)*');continue
  if ln[0]=='#':
    t,clock,cam=ln.split('|');sec+=1;title=t.split(' ',1)[1]
    out.append({'sec':sec,'title':title,'clock':clock});n+=1;out.append({'n':n,'act':'card','dur':2.8,'cam':cam})
    md+=['',f'## #{sec} {title} ({clock})',''];continue
  f=ln.split('|');who,en,ko,cam=f[:4];n+=1;e={'n':n,'who':who,'en':en,'ko':ko,'act':'','cam':cam}
  if len(f)>4:
    for kv in f[4].split(';'):
      k,v=kv.strip().split('=',1);e[k]=v
  out.append(e)
  md.append('- **'+'·'.join(NAME[w] for w in who)+'**: '+ko+'  '+('*('+e['cap']+')* ' if 'cap' in e else '')+'— '+en)
R=os.path.dirname(os.path.abspath(__file__))
json.dump(out,open(R+'/ep_bunsik10_5.json','w'),ensure_ascii=False,indent=0)
open(R+'/../../docs/longform_script_bunsik10_5.md','w').write('\n'.join(md)+'\n')
print('줄',sum(1 for x in out if 'en' in x),'장',sec)
