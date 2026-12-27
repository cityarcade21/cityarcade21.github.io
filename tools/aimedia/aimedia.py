#!/usr/bin/env python3
"""그록(xAI)·뮤즈(메타) 공식 API로 사진 만들기 · 사진을 영상으로 바꾸기. 기본은 그록, 뮤즈는 --with muse.

쓰는 법 (결과는 --out 폴더에 한국 시간 이름으로 저장, 기본 /tmp/aimedia_out)
  사진 만들기      python3 tools/aimedia/aimedia.py image "비 오는 밤 네온 골목" --ratio 9:16
  사진 고치기·합치기 python3 tools/aimedia/aimedia.py image "@Image1을 밤으로" --ref a.jpg [--ref b.jpg]
  사진 → 영상      python3 tools/aimedia/aimedia.py video "천천히 고개를 돌려 웃는다" --photo a.jpg --sec 6
  글 → 영상        python3 tools/aimedia/aimedia.py video "등대지기가 계단을 오른다" --sec 6 --ratio 9:16
  사진 만들고 영상까지 python3 tools/aimedia/aimedia.py make "사진 설명" "움직임 설명" --sec 6 --ratio 9:16
  끊긴 영상 이어 받기 python3 tools/aimedia/aimedia.py get <작업 번호> [--with muse]
  돈 안 쓰고 요청만 보기 아무 명령에나 --dry

그록 영상은 저가형(1.5-lite), --hq면 상위형(1.5). 참고 사진(--ref)을 쓰는 영상은 상위형만 되어 저절로 바뀐다.
사진 번호는 두 곳 모두 @Image1부터 쓴다(그록에는 <IMAGE_0>으로 바꿔 보낸다).
키: 환경 설정의 네트워크 비밀(api.grok.com / api.meta.ai)에 두면 프록시가 넣어 준다. 다른 컴퓨터에서는 XAI_API_KEY / MODEL_API_KEY.
길이 그록 1~15초, 뮤즈 4~30초, 720p, 소리 포함. 가격은 아래 PRICE, 확인할 곳:
  https://docs.grok.com/developers/pricing · https://dev.meta.ai/docs/pricing-rate-limits
영상은 사용자가 번호로 고른 때에만 만든다(CLAUDE.md).
"""
import argparse, base64, datetime, io, json, os, re, sys, time
import urllib.error, urllib.request

BASES = {'grok': os.environ.get('GROK_BASE', 'https://api.grok.com/v1'),
         'muse': os.environ.get('MUSE_BASE', 'https://api.meta.ai/v1')}
KEYS = {'grok': 'XAI_API_KEY', 'muse': 'MODEL_API_KEY'}
SECS = {'grok': (1, 15), 'muse': (4, 30)}
GROK_IMAGE, GROK_LITE, GROK_HQ = 'grok-imagine-image-2.0', 'grok-imagine-video-1.5-lite', 'grok-imagine-video-1.5'
PRICE = {GROK_IMAGE: 0.04, 'muse-image-2.0': 0.01,  # 1장
         GROK_LITE: 0.02, GROK_HQ: 0.08, 'muse-video-2.0': 0.08}  # 1초
VIDEO_SIZE = {'16:9': (1280, 720), '9:16': (720, 1280), '4:3': (960, 720),
              '3:4': (720, 960), '1:1': (720, 720), '21:9': (1680, 720)}
POLL = float(os.environ.get('AIMEDIA_POLL', '10'))
KST = datetime.timezone(datetime.timedelta(hours=9))


def die(msg):
    sys.exit('오류: ' + msg)


def call(ai, method, path, body=None, raw=False):
    """GET은 잠깐 끊겨도 다시 한다. POST는 두 번 결제될 수 있어 429(시작 전 거절)만 다시 한다."""
    data = None if body is None else json.dumps(body).encode()
    for n in range(5):
        req = urllib.request.Request(BASES[ai] + path, data=data, method=method, headers={
            'Authorization': 'Bearer ' + os.environ.get(KEYS[ai], 'proxy-injected'),
            'Content-Type': 'application/json', 'User-Agent': 'aimedia-script/1.0'})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            text = e.read().decode('utf-8', 'replace')
            if n < 4 and (e.code == 429 or (method == 'GET' and e.code >= 500)):
                time.sleep(POLL * (n + 1))
                continue
            try:
                j = json.loads(text)
                err = j['error']
                text = f"{j.get('code')}: {err}" if isinstance(err, str) else f"{err.get('code')}: {err.get('message')}"
            except (ValueError, KeyError, TypeError, AttributeError):
                text = text[:300]
            if e.code == 401:
                text += ' (' + BASES[ai].split('/')[2] + ' 키가 없거나 틀림)'
            die(f'HTTP {e.code} {text}')
        except (urllib.error.URLError, OSError) as e:
            if method == 'GET' and n < 4:
                time.sleep(POLL * (n + 1))
                continue
            die(f'연결 실패: {e}' + ('' if method == 'GET' else ' — 요청이 들어갔을 수 있으니 다시 보내기 전에 확인할 것'))


def load(path):
    """사진을 바로 세우고(휴대폰 회전) 긴 변 2048 안으로 줄여 (data URL, 크기)로 준다."""
    from PIL import Image, ImageOps
    try:
        im = ImageOps.exif_transpose(Image.open(path))
    except OSError as e:
        die(f'사진을 못 엶: {path} ({e})')
    im.thumbnail((2048, 2048))
    buf = io.BytesIO()
    if 'A' in im.getbands() or 'transparency' in im.info:
        im.convert('RGBA').save(buf, 'PNG'); kind = 'png'
    else:
        im.convert('RGB').save(buf, 'JPEG', quality=93); kind = 'jpeg'
    return f'data:image/{kind};base64,' + base64.b64encode(buf.getvalue()).decode(), im.size


def near_ratio(size):
    r = size[0] / size[1]
    return min(VIDEO_SIZE, key=lambda k: abs(VIDEO_SIZE[k][0] / VIDEO_SIZE[k][1] / r - 1))


def save(a, tag, ext, data, i=0):
    os.makedirs(a.out, exist_ok=True)
    stem = f"{tag}_{datetime.datetime.now(KST):%Y%m%d_%H%M%S}" + (f'_{i + 1}' if i else '')
    p, k = os.path.join(a.out, f'{stem}.{ext}'), 2
    while os.path.exists(p):
        p, k = os.path.join(a.out, f'{stem}_{k}.{ext}'), k + 1
    with open(p, 'wb') as f:
        f.write(data)
    print('저장:', os.path.abspath(p), flush=True)
    return p


def show(body):
    print(json.dumps(body, ensure_ascii=False, indent=1,
                     default=str) if len(str(body)) < 3000 else
          json.dumps(json.loads(json.dumps(body), object_hook=lambda d: {
              k: (v[:40] + '…' if isinstance(v, str) and v.startswith('data:') else v)
              for k, v in d.items()}), ensure_ascii=False, indent=1))


def tags(ai, prompt):
    return re.sub(r'@Image(\d+)', lambda m: f'<IMAGE_{int(m[1]) - 1}>', prompt) if ai == 'grok' else prompt


def do_image(a, prompt, refs):
    if not 1 <= a.n <= 10:
        die('-n은 1~10')
    grok = a.ai == 'grok'
    body = {'model': GROK_IMAGE if grok else 'muse-image-2.0', 'prompt': tags(a.ai, prompt), 'n': a.n}
    body.update({'response_format': 'b64_json'} if grok else {'output_format': 'jpeg'})
    if a.ratio and grok:
        body['aspect_ratio'] = a.ratio
    elif a.ratio:
        w, h = VIDEO_SIZE[a.ratio]
        body['size'] = f'{w * 3 // 2}x{h * 3 // 2}'
    pics = [load(p)[0] for p in refs]
    if grok and len(pics) == 1:
        body['image'] = {'url': pics[0]}
    elif pics:
        body['images'] = [{'url' if grok else 'image_url': u} for u in pics]
    print(f"{a.ai} 사진 {a.n}장, 약 ${a.n * PRICE[body['model']]:.2f}", flush=True)
    if a.dry:
        show(body); return []
    r = call(a.ai, 'POST', '/images/edits' if refs else '/images/generations', body)
    out = []
    for i, d in enumerate(r['data']):
        if not d.get('b64_json'):
            print(f'{i + 1}번 사진은 오지 않음(검열에 걸렸을 수 있음)'); continue
        raw = base64.b64decode(d['b64_json'])
        ext = 'png' if raw[:4] == b'\x89PNG' else 'webp' if raw[8:12] == b'WEBP' else 'jpg'
        out.append(save(a, f'{a.name}_{a.ai}_image', ext, raw, i))
    return out


def check_sec(a):
    lo, hi = SECS[a.ai]
    if not lo <= a.sec <= hi:
        die(f'{a.ai} 영상 --sec는 {lo}~{hi}')


def do_video(a, prompt, photo, refs=()):
    check_sec(a)
    grok = a.ai == 'grok'
    key = 'url' if grok else 'image_url'
    model = (GROK_HQ if a.hq or refs else GROK_LITE) if grok else 'muse-video-2.0'
    body = {'model': model, 'prompt': prompt, 'duration': a.sec, 'resolution': '720p'}
    ratio, images = a.ratio, []
    if photo:
        url, size = load(photo)
        if grok:
            body['image'] = {'url': url}
            ratio = None  # 그록은 사진 비율을 그대로 따른다
        else:
            images.append({key: url})
            ratio = ratio or near_ratio(size)
            body['prompt'] = 'Use @Image1 as the exact first frame, keeping the same people, clothes, place and style. ' + prompt
    images += [{key: load(p)[0]} for p in refs]
    if images:
        body['reference_images'] = images
    if not (grok and photo):
        body['aspect_ratio' if grok else 'ratio'] = ratio or '16:9'
    body['prompt'] = tags(a.ai, body['prompt'])
    print(f"{model} 영상 {a.sec}초, 약 ${a.sec * PRICE[model]:.2f}", flush=True)
    if a.dry:
        show(body); return None
    v = call(a.ai, 'POST', '/videos/generations' if grok else '/videos', body)
    vid = v.get('request_id') or v['id']
    print(f'작업 번호: {vid} (끊기면 get {vid} --with {a.ai})', flush=True)
    return wait(a, vid)


def wait(a, vid):
    end = time.time() + 1200
    while True:
        v = call(a.ai, 'GET', '/videos/' + vid)
        if v['status'] not in ('queued', 'in_progress', 'pending'):
            break
        if time.time() > end:
            die(f'20분이 지나도 안 끝남. 나중에 get {vid} --with {a.ai}')
        time.sleep(POLL)
    if v['status'] not in ('completed', 'done'):
        e = v.get('error') or {}
        die(f"영상 실패 {e.get('code') or v['status']}: {e.get('message')} {e.get('block_reasons') or ''}")
    if a.ai == 'muse':
        data = call('muse', 'GET', f'/videos/{vid}/content', raw=True)
    else:
        url = (v.get('video') or {}).get('url')
        if not url:
            die('영상은 끝났지만 검열에 걸려 파일이 없음. 설명이나 사진을 바꿔야 함')
        for n in range(4):
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'aimedia-script/1.0'}), timeout=300) as r:
                    data = r.read()
                break
            except (urllib.error.URLError, OSError) as e:
                if n == 3:
                    die(f'영상 내려받기 실패({e}). get {vid} --with grok 으로 다시 받기')
                time.sleep(POLL)
        ticks = (v.get('usage') or {}).get('cost_in_usd_ticks')
        if ticks:
            print(f'실제 비용 ${ticks / 1e10:.3f}')
    return save(a, f'{a.name}_{a.ai}_video', 'mp4', data)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    com = argparse.ArgumentParser(add_help=False)
    com.add_argument('--out', default='/tmp/aimedia_out')
    com.add_argument('--name', default='ai', help='파일 이름 앞머리')
    com.add_argument('--with', dest='ai', choices=BASES, default='grok')
    com.add_argument('--hq', action='store_true', help='그록 상위형 영상')
    com.add_argument('--dry', action='store_true')
    rat = argparse.ArgumentParser(add_help=False)
    rat.add_argument('--ratio', choices=VIDEO_SIZE)
    p = sub.add_parser('image', parents=[com, rat]); p.add_argument('prompt')
    p.add_argument('--ref', action='append', default=[]); p.add_argument('-n', type=int, default=1)
    p = sub.add_parser('video', parents=[com, rat]); p.add_argument('prompt')
    p.add_argument('--photo', help='첫 장면이 될 사진')
    p.add_argument('--ref', action='append', default=[], help='참고 사진(--photo가 있으면 @Image2부터)')
    p.add_argument('--sec', type=int, default=6)
    p = sub.add_parser('make', parents=[com, rat]); p.add_argument('prompt'); p.add_argument('motion')
    p.add_argument('--ref', action='append', default=[]); p.add_argument('--sec', type=int, default=6)
    p = sub.add_parser('get', parents=[com]); p.add_argument('id')
    a = ap.parse_args()
    if a.cmd == 'image':
        do_image(a, a.prompt, a.ref)
    elif a.cmd == 'video':
        do_video(a, a.prompt, a.photo, a.ref)
    elif a.cmd == 'make':
        check_sec(a)
        a.n, a.ratio = 1, a.ratio or '9:16'
        pics = do_image(a, a.prompt, a.ref)
        do_video(a, a.motion, pics[0] if pics else None)
    else:
        wait(a, a.id)


if __name__ == '__main__':
    main()
