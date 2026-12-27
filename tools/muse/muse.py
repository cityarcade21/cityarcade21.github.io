#!/usr/bin/env python3
"""뮤즈(메타 공식 Model API)로 사진 만들기 · 사진을 영상으로 바꾸기.

쓰는 법 (결과는 --out 폴더에 한국 시간 이름으로 저장, 기본 /tmp/muse_out)
  사진 만들기      python3 tools/muse/muse.py image "비 오는 밤 네온 골목" --ratio 9:16
  사진 고치기·합치기 python3 tools/muse/muse.py image "@Image1을 밤으로" --ref a.jpg [--ref b.jpg]
  사진 → 영상      python3 tools/muse/muse.py video "천천히 고개를 돌려 웃는다" --photo a.jpg --sec 6
  글 → 영상        python3 tools/muse/muse.py video "등대지기가 계단을 오른다" --sec 6 --ratio 9:16
  사진 만들고 영상까지 python3 tools/muse/muse.py make "사진 설명" "움직임 설명" --sec 6 --ratio 9:16
  끊긴 영상 이어 받기 python3 tools/muse/muse.py get video_abc123
  돈 안 쓰고 요청만 보기 아무 명령에나 --dry

키: 환경 설정의 네트워크 비밀(api.meta.ai)에 두면 프록시가 넣어 준다. 다른 컴퓨터에서는 MODEL_API_KEY.
길이 4~30초, 720p, 소리 포함. 가격은 아래 PRICE_*, 확인할 곳 https://dev.meta.ai/docs/pricing-rate-limits
영상은 사용자가 번호로 고른 때에만 만든다(CLAUDE.md).
"""
import argparse, base64, datetime, io, json, os, sys, time
import urllib.error, urllib.request

BASE = os.environ.get('MUSE_BASE', 'https://api.meta.ai/v1')
PRICE_IMAGE, PRICE_SEC = 0.01, 0.08
VIDEO_SIZE = {'16:9': (1280, 720), '9:16': (720, 1280), '4:3': (960, 720),
              '3:4': (720, 960), '1:1': (720, 720), '21:9': (1680, 720)}
POLL = float(os.environ.get('MUSE_POLL', '15'))
KST = datetime.timezone(datetime.timedelta(hours=9))


def die(msg):
    sys.exit('오류: ' + msg)


def call(method, path, body=None, raw=False):
    """GET은 잠깐 끊겨도 다시 한다. POST는 두 번 결제될 수 있어 429(시작 전 거절)만 다시 한다."""
    data = None if body is None else json.dumps(body).encode()
    for n in range(5):
        req = urllib.request.Request(BASE + path, data=data, method=method, headers={
            'Authorization': 'Bearer ' + os.environ.get('MODEL_API_KEY', 'proxy-injected'),
            'Content-Type': 'application/json', 'User-Agent': 'muse-script/1.0'})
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
                err = json.loads(text)['error']
                text = f"{err.get('code')}: {err.get('message')}"
            except (ValueError, KeyError, TypeError, AttributeError):
                text = text[:300]
            if e.code == 401:
                text += ' (api.meta.ai 키가 없거나 틀림)'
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


def do_image(a, prompt, refs):
    if not 1 <= a.n <= 10:
        die('-n은 1~10')
    body = {'model': 'muse-image-2.0', 'prompt': prompt, 'n': a.n, 'output_format': 'jpeg'}
    if a.ratio:
        w, h = VIDEO_SIZE[a.ratio]
        body['size'] = f'{w * 3 // 2}x{h * 3 // 2}'
    if refs:
        body['images'] = [{'image_url': load(p)[0]} for p in refs]
    print(f'사진 {a.n}장, 약 ${a.n * PRICE_IMAGE:.2f}', flush=True)
    if a.dry:
        show(body); return []
    r = call('POST', '/images/edits' if refs else '/images/generations', body)
    return [save(a, a.name + '_image', r.get('output_format', 'jpeg').replace('jpeg', 'jpg'),
                 base64.b64decode(d['b64_json']), i) for i, d in enumerate(r['data'])]


def check_sec(a):
    if not 4 <= a.sec <= 30:
        die('--sec는 4~30')


def do_video(a, prompt, photo, refs=()):
    check_sec(a)
    body = {'model': 'muse-video-2.0', 'prompt': prompt, 'duration': a.sec}
    ratio, images = a.ratio, []
    if photo:
        url, size = load(photo)
        images.append({'image_url': url})
        ratio = ratio or near_ratio(size)
        body['prompt'] = 'Use @Image1 as the exact first frame, keeping the same people, clothes, place and style. ' + prompt
    images += [{'image_url': load(p)[0]} for p in refs]
    if images:
        body['reference_images'] = images
    body['ratio'] = ratio or '16:9'
    print(f"영상 {a.sec}초 {body['ratio']}, 약 ${a.sec * PRICE_SEC:.2f}", flush=True)
    if a.dry:
        show(body); return None
    v = call('POST', '/videos', body)
    print(f"작업 번호: {v['id']} (끊기면 get {v['id']})", flush=True)
    return wait(a, v)


def wait(a, v):
    end = time.time() + 1200
    while v['status'] in ('queued', 'in_progress'):
        if time.time() > end:
            die(f"20분이 지나도 안 끝남. 나중에 get {v['id']}")
        time.sleep(POLL)
        v = call('GET', '/videos/' + v['id'])
    if v['status'] != 'completed':
        e = v.get('error') or {}
        die(f"영상 실패 {e.get('code')}: {e.get('message')} (그대로 다시 해도 되는지: {e.get('retryable')}) {e.get('block_reasons') or ''}")
    return save(a, a.name + '_video', 'mp4', call('GET', f"/videos/{v['id']}/content", raw=True))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    com = argparse.ArgumentParser(add_help=False)
    com.add_argument('--out', default='/tmp/muse_out')
    com.add_argument('--name', default='muse', help='파일 이름 앞머리')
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
        wait(a, call('GET', '/videos/' + a.id))


if __name__ == '__main__':
    main()
