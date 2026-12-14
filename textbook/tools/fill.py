"""Usage: python3 fill.py PDF FIRST LAST [OUTDIR]

쪽마다 채움 비율(마지막 진한 픽셀의 높이 ÷ 쪽 높이)을 출력하고, OUTDIR(기본 /tmp/chk)에
p-N.png(80 dpi)와 두 쪽씩 붙인 pairNN.png를 남긴다. 0.6 아래인 쪽이 빈 곳이 많은 쪽이다
(단원 본문 마지막 쪽처럼 뒤에 쪽 나눔이 있는 쪽은 비어도 된다).
"""
import sys, glob, subprocess, os
from PIL import Image
pdf, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
OUT = sys.argv[4] if len(sys.argv) > 4 else '/tmp/chk'
os.makedirs(OUT, exist_ok=True)
for f in glob.glob(f'{OUT}/p-*.png') + glob.glob(f'{OUT}/pair*.png'):
    os.remove(f)
subprocess.run(['pdftoppm', '-r', '80', '-f', str(a), '-l', str(b), '-png', pdf, f'{OUT}/p'], check=True)
files = sorted(glob.glob(f'{OUT}/p-*.png'))
res = []
for f in files:
    im = Image.open(f).convert('L')
    w, h = im.size
    px = im.load()
    last = 0
    for y in range(int(h * 0.94) - 1, 0, -1):
        if any(px[x, y] < 200 for x in range(0, w, 3)):
            last = y
            break
    res.append(f"{int(f.split('-')[-1][:-4])}:{last / h:.2f}")
print(' '.join(res))
for i in range(0, len(files), 2):
    ims = [Image.open(f) for f in files[i:i + 2]]
    out = Image.new('RGB', (sum(im.width for im in ims) + 10 * (len(ims) - 1), max(im.height for im in ims)), 'white')
    x = 0
    for im in ims:
        out.paste(im, (x, 0))
        x += im.width + 10
    out.save(f'{OUT}/pair{i // 2:02d}.png')
