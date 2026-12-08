# 현지어 케이 대사 목소리(한국어 SunHi, 노르웨이어 Pernille, 아이슬란드어 Gudrun). edge-tts(Microsoft Edge 읽어 주기 온라인 서비스)로 만듦. Kokoro(케이 원래 목소리)는 이 세 언어가 없음
# 준비: python3 -m venv tts && ./tts/bin/pip install edge-tts / 실행(저장소 맨 위): ./tts/bin/python tools/reels/vox/make_local_vox.py
# 주의: 케이 원래 목소리(Bella)와 다른 목소리. 상업 광고에 써도 되는지 약관이 분명하지 않음(사용자에게 알림)
import certifi
certifi.where=lambda:"/root/.ccr/ca-bundle.crt"   # 프록시 인증서
import asyncio,sys,ssl,aiohttp,edge_tts
# 프록시·인증서를 쓰게 aiohttp 세션을 바꿔 끼움(trust_env=True, SSL_CERT_FILE)
_orig=aiohttp.ClientSession.__init__
def _init(self,*a,**k):
  k['trust_env']=True;_orig(self,*a,**k)
aiohttp.ClientSession.__init__=_init
async def main():
  for v,r,t,o in [('ko-KR-SunHiNeural','+8%','여기가 진짜 강남역!','ko_gangnam'),('nb-NO-PernilleNeural','+5%','Kaldt, men vakkert.','no_kaldt'),('is-IS-GudrunNeural','+5%','Þetta reddast.','is_reddast'),('nb-NO-PernilleNeural','+0%','Der er det!','no_derer')]:
    await edge_tts.Communicate(t,v,rate=r).save(f'tools/reels/vox/{o}.mp3')
asyncio.run(main())
