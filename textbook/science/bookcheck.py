#!/usr/bin/env python3
"""책 한 권을 다 만든 뒤 PDF를 점검한다.

    ./make.sh 1 && python3 bookcheck.py 1

책갈피와 차례 연결이 맞는 쪽으로 가는지, 쪽수 찾기용 표시가 남지 않았는지, 두 번 출력하는 사이에 쪽이 밀리지 않았는지,
많이 빈 쪽·나쁜 줄바꿈·짧게 남은 줄이 없는지 본다.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
TOOLS = HERE.parent / 'tools'


def squeeze(s):
    return re.sub(r'[\s\u2060\u200b\u00a0]', '', s)


def texts(pdf):
    out = subprocess.run(['pdftotext', '-enc', 'UTF-8', str(pdf), '-'], capture_output=True, text=True, check=True)
    return [squeeze(t) for t in out.stdout.split('\f')[:-1]]


def outline(reader, items, depth=0):
    for x in items:
        if isinstance(x, list):
            yield from outline(reader, x, depth + 1)
        else:
            yield depth, x.title, reader.get_destination_page_number(x)


def main():
    pdf = HERE / 'out' / f'science{sys.argv[1]}.pdf'
    pages = json.loads((HERE / 'build' / 'pages.json').read_text())
    r, txt = PdfReader(pdf), texts(pdf)
    first = [re.sub(r'@@.+?@@', '', t) for t in texts(HERE / 'build' / 'first.pdf')]
    drop = lambda t: re.sub(r'정답과풀이\d{3}쪽', '', t)
    print('쪽수', len(txt), '| 쪽수 찾기용 표시가 남은 쪽', sum('@@' in t for t in txt))
    # 3쪽(차례)은 쪽 번호를 채우므로 뺀다
    moved = [i + 1 for i, (a, b) in enumerate(zip(first, txt)) if i > 2 and drop(a) != drop(b)]
    print('두 번 출력하는 사이에 달라진 쪽', moved, '' if len(first) == len(txt) else '쪽수가 다르다!')

    marks = list(outline(r, r.outline))
    bad = [m for m in marks if squeeze(re.sub(r'^([ⅠⅡⅢ]|\d)\. ', '', m[1])) not in txt[m[2]]]
    print('책갈피', len(marks), '개, 어긋난 것', bad)

    where = {p.indirect_reference.idnum: i for i, p in enumerate(r.pages)}
    links = [(i + 1, a.get_object()) for i, p in enumerate(r.pages) for a in p.get('/Annots') or []]
    links = [(i, a) for i, a in links if a.get('/Subtype') == '/Link']
    goal = {v + 1 for v in pages.values() if isinstance(v, int)}
    lost = [i for i, a in links if not isinstance(a.get('/Dest'), list) or where.get(a['/Dest'][0].idnum, -1) + 1 not in goal]
    print('연결', len(links), '개, 끊긴 것이 있는 쪽', lost)

    n = str(len(txt))
    fill = subprocess.run([sys.executable, str(TOOLS / 'fill.py'), str(pdf), '1', n, '/tmp/bookcheck'],
                          capture_output=True, text=True).stdout.split()
    print('0.70보다 덜 찬 쪽', [f for f in fill if re.fullmatch(r'\d+:[\d.]+', f) and float(f.split(':')[1]) < 0.70])
    brk = subprocess.run([sys.executable, str(TOOLS / 'badbreak.py'), str(pdf), '1', n], capture_output=True, text=True).stdout
    print('나쁜 줄바꿈(분수와 그림 글자는 괜찮다)')
    print('\n'.join('  ' + line for line in brk.splitlines() if 'line ends with' not in line))
    print('짧게 남은 줄')
    print(subprocess.run(['node', str(HERE / 'shortlines.js')], capture_output=True, text=True).stdout)


if __name__ == '__main__':
    main()
