# 대본(docs/longform_script.md) → tools/longform/ep1.json: python tools/longform/parse.py docs/longform_script.md tools/longform/ep1.json
import re,json,sys
SP={'케이':'k','세리나':'s','베스':'b','케이·세리나':'ks'};L=[]
for ln in open(sys.argv[1],encoding='utf-8'):
  m=re.match(r'^## (\d)\. (.+)',ln)
  if m: L.append({'sec':int(m.group(1)),'title':m.group(2).split(' — ')[0]});continue
  m=re.match(r'^(\d+)\. (.+)',ln)
  if not m: continue
  n=int(m.group(1));body=m.group(2)
  if n==1:   # 셋이 한꺼번에
    L+=[{'n':1,'who':'k','en':'Hi!','ko':'안녕!','act':'셋이 동시에','sim':1},{'n':1,'who':'s','en':'Hey.','ko':'안녕.','sim':1},{'n':1,'who':'b','en':'Good afternoon.','ko':'좋은 오후예요.','sim':1}];continue
  for part in body.split(' / '):
    acts=re.findall(r'\[([^\]]+)\]',part);p2=re.sub(r'\[[^\]]+\]\s*','',part).strip()
    mm=re.match(r'^(케이·세리나|케이|세리나|베스): (.+?) \((.+)\)$',p2)
    if not mm: L.append({'n':n,'act':' '.join(acts)})
    else: L.append({'n':n,'who':SP[mm.group(1)],'en':mm.group(2),'ko':mm.group(3),'act':' '.join(acts)})
json.dump(L,open(sys.argv[2],'w'),ensure_ascii=False,indent=0);print(len([x for x in L if 'en' in x]),'줄')
