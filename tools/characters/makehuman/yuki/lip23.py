# 23차 입술 + 24차 눈썹 각도 값(2026-12-05): python3 lip23.py → eyes10.py 11의 값에 입술(도톰, 입술산)과 눈썹 각도 펴기를 더한 JSON(make_yuki.sh에 FACE_EXTRA로 넘긴다). yuki 폴더에서 실행
import json, subprocess
d = json.loads(subprocess.check_output(['python3', 'eyes10.py', '11']))
d.update({'mouth/mouth-upperlip-volume-decr': 0, 'mouth/mouth-lowerlip-volume-decr': 0, 'mouth/mouth-upperlip-volume-incr': 0.25, 'mouth/mouth-lowerlip-volume-incr': 0.45,
          'mouth/mouth-cupidsbow-incr': 0.5, 'mouth/mouth-scale-vert-decr': 0,
          'eyebrows/eyebrows-angle-down': 0})   # 눈썹 안쪽이 내려가 화나 보이던 것(14차 값 0.2)을 폄
print(json.dumps(d))
