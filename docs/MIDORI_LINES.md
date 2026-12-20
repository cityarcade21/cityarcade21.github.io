# 미도리 대사 (2026-12-16 어려운 일 25, Room1009용)

설정(tools/characters/makehuman/midori/README.md '사용자가 정한 설정'): 25세, 후쿠오카 출신, 어머니 일본인·아버지 이탈리아인, 패션 디자이너, 킥복싱 10년·필라테스.
목소리 파일은 `sfx/midori/<상황>_<번호>.mp3`(번호는 0부터). 만드는 법은 `tools/voice/midori_lines.py` 맨 위.
Room1009에서 쓰는 묶음: word(한마디), snap(쏘아붙임), come(들어와), spin(새 옷 보여 주기), fortune(미래 암시), dance(춤)

## 한마디 word (14)
1. Fashion week never sleeps. Neither do I.
2. Fukuoka girl. Manhattan nights.
3. I sketched you a jacket. You're welcome.
4. Red looks good on everyone. Mostly me.
5. Ten years of kickboxing. Knock softer.
6. Ciao. Or should I say, konbanwa?
7. My mother taught me manners. My father taught me style.
8. I was just pinning a hem. Make it quick.
9. Midnight is when the best ideas show up.
10. Squats done. Sketches done. Now what?
11. This city is my runway.
12. Don't touch the fabric. It's silk.
13. Late again? I like a dramatic entrance.
14. Black, red, and a little trouble.

## 쏘아붙임 snap (7)
1. Knock like that again and you'll meet my left hook.
2. Wrong door, sweetie.
3. I don't do surprises. I design them.
4. You're wrinkling my mood.
5. One more knock and you're modeling for me.
6. Not now. Sharp scissors in my hand.
7. Careful. I kick higher than I look.

## 들어와 come (3)
1. Come in. Shoes off. Mind the pins.
2. Door's open. Tell me what you think of this.
3. Come in, quick. I need a second opinion.

## 새 옷 spin (4)
1. New piece. Be honest.
2. Hand-stitched. Every seam.
3. Tell me this doesn't turn heads.
4. Runway ready. Right?

## 미래 암시 fortune (4)
1. Someone will wear my name one day. Watch.
2. Tokyo. Milan. Then the world.
3. I dreamed of a red dress on a big stage.
4. Big things are coming. I can feel it in the fabric.

## 춤 dance (10)
1. Okay. One song.
2. Feel the beat. Then own it.
3. Pilates pays off.
4. Watch the footwork.
5. Kickboxing rhythm. Same thing.
6. Don't blink.
7. This is my runway walk. Faster.
8. Music up!
9. Strong legs, strong moves.
10. Again. Louder.

---

# Room1009 추가 대사 (2026-12-20 룸1009호16, 사용자 "지금보다 3배 많게, md 문서에")

- 위 초안은 예전 것이다. 지금 게임에 나오는 대사는 `tools/voice/midori_lines.py`의 R과 `room1009/index.html`의 `if(MDR){const MR=` 줄에 있다(같은 내용).
- 묶음마다 지금 게임 대사 수의 2배를 더 써서, 합치면 3배가 된다(지금 36줄 + 추가 72줄 = 108줄).
- 말씨는 docs/WORLD.md '미도리'를 따른다(대놓고 섹시한 영어, bella·cara·amore, ne?, sugoi). 한 줄은 8단어 안팎으로 쓰고, 지금 게임 대사·위 초안과 겹치지 않게 했다.
- 아직 게임에 넣지 않았고 목소리도 만들지 않았다. 넣을 때는 midori_lines.py R과 index.html MR 뒤에 이어 붙이면 번호가 그대로 이어진다(목소리 파일은 있는 것은 건너뛰고 새 번호만 만든다).

## 한마디 word (+24, 게임 12 → 36)
1. Ciao, bella. You look like trouble. Good.
2. I just got out of the shower. Hurry.
3. Sugoi. You actually came.
4. You're late, amore. I started without you.
5. My sponsor's away. The Plaza is boring.
6. I made this dress to be taken off.
7. Knock again and I'll make you wait longer.
8. Don't stare at my legs. Okay, stare.
9. Squats this morning. You can tell, ne?
10. I sew all day. Entertain me.
11. You smell nice. Come closer.
12. Half Italian, half Japanese. All dangerous.
13. My mother never hugged me. You might.
14. Tell me I'm pretty. Then mean it.
15. I tried three dresses for you. Guess which.
16. Room 1009. Best view in New York.
17. Pins out, hair down. Lucky you.
18. You knock like a man who wants something.
19. Cara, I was hoping it was you.
20. I can't sleep. Fix that.
21. My heels hurt. Carry me later?
22. Silk on my skin. Nothing else. Maybe.
23. Kickboxer hands. Soft heart. Careful with both.
24. Sugoi. Your face just turned red.

## 쏘아붙임 snap (+10, 게임 5 → 15)
1. Hands off. Earn it first.
2. Wrong move, cara. Try again.
3. I bite. Ask nicely.
4. That's my good dress. Hands down.
5. Easy. I break boys like you.
6. You touch, I kick. Simple.
7. No, no. Look, don't touch.
8. Rude. I like rude. Still no.
9. Too fast, amore. Slow down.
10. One more step and you're on the floor.

## 들어와 come (+6, 게임 3 → 9)
1. Inside. Before I change my mind.
2. Come in, bella. Lock the door.
3. In. The bed's covered in fabric. Sit anyway.
4. Come. I need someone to zip me up.
5. Get in here. I'm cold.
6. Come in, ne? I don't bite. Much.

## 새 옷 spin (+8, 게임 4 → 12)
1. Look at the back. That's the best part.
2. Slit up to here. My idea.
3. Too short? Perfect.
4. Sugoi. It fits like skin.
5. Turn with me. Watch the hem fly.
6. One more spin. Slowly this time.
7. Tight here, loose here. Like me.
8. Like it? It's even better off.

## 미래 암시 fortune (+8, 게임 4 → 12)
1. One day Milan will call. I'll answer.
2. My dress on a red carpet. Soon.
3. Maybe I'll fall in love. Not tonight.
4. Someday I'll show my mother my name in lights.
5. Next season, everyone wears black. Because of me.
6. Tokyo first. Then Paris. Then you.
7. I'll find someone who stays. Maybe.
8. Fashion week, front row. Save the date.

## 춤 dance (+16, 게임 8 → 24)
1. Hips first. The rest follows.
2. Closer, amore. Match my rhythm.
3. Sugoi. You can actually move.
4. Slow song? Then hold me tighter.
5. Pilates core. Watch it work.
6. Left, right, kick. Kidding.
7. Dance like nobody's sewing.
8. Hands on my waist. Not lower.
9. Spin me. Don't drop me.
10. My heels stay on. Mostly.
11. Bella, you're stepping on my hem.
12. Feel that? That's ten years of training.
13. Turn up the music. Turn down the lights.
14. Your move now. Impress me.
15. Faster, cara. Come on, keep up.
16. Last song. Make it count.
