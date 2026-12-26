#!/usr/bin/env python3
"""소단원 하나를 점검한다: 빌드 → 블록 높이 → 쪽 나눔 → 줄바꿈·id 검사 → 쪽 그림(두 쪽씩).

    python3 check.py Ⅰ-01            # 통합과학1의 Ⅰ-01
    python3 check.py Ⅰ-01 --fast     # PDF를 만들지 않고 쪽 나눔만 계산
    python3 check.py Ⅱ-1-02 --book 2 # 통합과학2
    → /tmp/chk/u-1.png …(소단원 두 쪽씩), /tmp/chk/s-1.png …(풀이 쪽)
"""
import re
import subprocess
import sys
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent / 'tools'
OUT = Path('/tmp/chk')


def run(*cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], cwd=HERE, capture_output=True, text=True, **kw)
    if r.returncode:
        raise SystemExit(f'{cmd}\n{r.stdout[-1500:]}\n{r.stderr[-3000:]}')
    return r.stdout


def main():
    args = sys.argv[1:]
    book = '1'
    if '--book' in args:
        i = args.index('--book')
        book = args[i + 1]
        del args[i:i + 2]
    fast = '--fast' in args
    code = [a for a in args if not a.startswith('--')][0]
    run('python3', 'build.py', book)
    OUT.mkdir(exist_ok=True)
    blocks = run('node', TOOLS / 'blocks.js', '.', code)
    (OUT / 'b.txt').write_text(blocks)
    rows = [ln for ln in blocks.splitlines() if ln.strip()[:1].isdigit()]
    for n, ln in enumerate(rows):
        print(f'{n:3d} {ln[:96]}')
    print(run('python3', TOOLS / 'pagesim.py', OUT / 'b.txt'))
    html = (HERE / 'build' / 'body.html').read_text()
    ids = re.findall(r'id="([^"]*)"', html)
    dup = {i for i in ids if ids.count(i) > 1} if len(ids) < 20000 else set()
    if dup:
        print('겹치는 id:', sorted(dup)[:10])
    if fast:
        return
    pdf = OUT / 'book.pdf'
    run('node', 'render.js', pdf)
    pages = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True, text=True).stdout.split('\f')
    marks = [(i + 1, k) for i, p in enumerate(pages) for k in re.findall(r'@@(.+?)@@', p)]
    keys = [k for _, k in marks]
    a = marks[keys.index(code)][0]
    after = [p for p, k in marks[keys.index(code) + 1:]]
    b = (after[0] if after else len(pages)) - 1
    sol0 = marks[keys.index('sol')][0]
    name = run('python3', '-c', f'import books; books.use("{book}"); print(books.find("{code}")[4])').strip()
    norm = lambda s: re.sub(r'[\s\u2060]', '', s)
    sp = [i + 1 for i, p in enumerate(pages) if i + 1 >= sol0 and norm(f'{code}{name}') in norm(p)]
    print(f'소단원 {code}: PDF {a}~{b}쪽 ({b - a + 1}쪽), 풀이 시작 {sp[:1]}쪽, 전체 {len(pages) - 1}쪽')
    print(subprocess.run(['python3', str(TOOLS / 'fill.py'), str(pdf), str(a), str(b), '/tmp/chk/fill'], capture_output=True, text=True).stdout)
    print(subprocess.run(['python3', str(TOOLS / 'badbreak.py'), str(pdf), str(a), str(b)], capture_output=True, text=True).stdout)
    for f in list(OUT.glob('u-*.png')) + list(OUT.glob('s-*.png')) + list(OUT.glob('q-*.png')):
        f.unlink()

    def sheets(p0, p1, prefix):
        run('pdftoppm', '-r', '108', '-f', p0, '-l', p1, '-png', pdf, OUT / 'q')
        fs = sorted(OUT.glob('q-*.png'))
        for k in range(0, len(fs), 2):
            ims = [Image.open(f) for f in fs[k:k + 2]]
            w, h = ims[0].size
            s = Image.new('RGB', (w * 2 + 8, h), '#888888')
            for j, im in enumerate(ims):
                s.paste(im, (j * (w + 8), 0))
            s.save(OUT / f'{prefix}-{k // 2 + 1}.png')
        for f in fs:
            f.unlink()
    sheets(a, b, 'u')
    if sp:
        sheets(sp[0], min(sp[0] + 2, len(pages) - 1), 's')


if __name__ == '__main__':
    main()
