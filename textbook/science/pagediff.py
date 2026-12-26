"""두 PDF를 쪽별로 견주어 바뀐 쪽을 찾는다. 글자로 짝을 맞춘 뒤 그림 차이를 잰다.

    python3 pagediff.py 옛것.pdf 새것.pdf /tmp/pd
"""
import subprocess, sys, re, difflib, os, glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops
a, b, out = sys.argv[1:4]
os.makedirs(out, exist_ok=True)
for f in glob.glob(out + '/*'): os.remove(f)
def n(s): return re.sub(r'[\s\u2060\u200b\u00a0]', '', re.sub(r'@@.+?@@', '', s))
def texts(p): return subprocess.run(['pdftotext', '-enc', 'UTF-8', p, '-'], capture_output=True, text=True).stdout.split('\f')[:-1]
A, B = [n(t) for t in texts(a)], [n(t) for t in texts(b)]
strip = lambda t: re.sub(r'정답과풀이\d{3}쪽|\d{1,3}$', '', t)
def ren(args):
    p, pre, f, l = args
    subprocess.run(['pdftoppm', '-r', '40', '-gray', '-f', str(f), '-l', str(l), p, out + '/' + pre], check=True)
jobs = []
for p, pre, m in ((a, 'a', len(A)), (b, 'b', len(B))):
    for s in range(1, m + 1, 50): jobs.append((p, pre, s, min(m, s + 49)))
with ThreadPoolExecutor(4) as ex: list(ex.map(ren, jobs))
off = 0; ch = []
for j in range(len(B)):
    # 짝 찾기: 앞뒤 2쪽 안에서 가장 비슷한 쪽
    best = max(range(max(0, j - 1), min(len(A), j + 4)), key=lambda i: difflib.SequenceMatcher(None, A[i][:400], B[j][:400]).ratio())
    im = Image.open(f'{out}/a-{best+1:03d}.pgm'); jm = Image.open(f'{out}/b-{j+1:03d}.pgm')
    # 쪽 번호(아래)와 마무리 문제 제목 줄 오른쪽은 빼고 견준다
    d = ImageChops.difference(im, jm).crop((0, 0, im.width, int(im.height * .95)))
    d.paste(0, (int(im.width * .7), 0, im.width, int(im.height * .085)))
    h = d.point(lambda v: 255 if v > 40 else 0).histogram()[255]
    if h > 3 or strip(A[best]) != strip(B[j]): ch.append((j + 1, best + 1, h))
print('바뀐 쪽(PDF 쪽, 옛 쪽, 다른 점 수):', ch, len(ch))
