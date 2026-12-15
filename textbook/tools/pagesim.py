"""쪽 나눔 흉내: blocks.js 출력을 읽어 블록을 쪽에 채워 보고 쪽마다 채움 비율을 찍는다.

이 책의 Chromium 출력과 같게 맞춘 규칙
- 쪽 본문 높이 H = 994px, 본문 한 줄 L = 23px.
- 문단(p)은 아무 줄에서나 나뉜다(2/1, 1/1로도 나뉜다. widows·orphans가 걸리지 않는다).
- h2.sec, h3는 다음 블록과 함께 다음 쪽으로 넘어간다.
- 그 밖의 블록(상자·그림·표·식)은 나뉘지 않는다.
- 이름에 page-break가 붙은 블록(단원 머리, 단원 마무리 문제)은 새 쪽에서 시작한다.

쓰는 법(책 폴더에서 python3 build.py 뒤)
  node ../tools/blocks.js . Ⅳ-2 > /tmp/b.txt
  python3 ../tools/pagesim.py /tmp/b.txt                 # 지금 순서 그대로
  python3 ../tools/pagesim.py /tmp/b.txt 0-20,25,21-24,26- # 블록 순서를 바꿔 보기
  python3 ../tools/pagesim.py /tmp/b.txt --shrink 12=-46   # 블록 12를 46px 줄였을 때
"""
import sys

H, L = 994, 23


def load(path):
    rows = []
    for ln in open(path, encoding='utf-8'):
        t = ln.split(None, 4)
        if len(t) < 4 or not t[0].isdigit():
            continue
        rows.append(dict(h=int(t[1]), gap=int(t[2]), tag=t[3],
                         text=(t[4].strip() if len(t) > 4 else '')))
    return rows


def simulate(rows, order, H=H):
    """order: 블록 번호 목록. 돌려주는 값: [(그 쪽에 놓인 블록 번호들, 쓴 높이), ...]"""
    pages, y, cur = [], 0, []
    k = 0
    while k < len(order):
        r = rows[order[k]]
        if 'page-break' in r['tag'] and cur:
            pages.append((cur, y))
            cur, y = [], 0
        m = 0 if y == 0 else r['gap']
        if y + m + r['h'] <= H:
            y += m + r['h']
            cur.append(order[k])
            k += 1
            continue
        if r['tag'] == 'p':
            lines = round(r['h'] / L)
            av = (H - y - m) // L
            if av >= 1 and lines - av >= 1:
                cur.append(order[k])
                pages.append((cur, y + m + av * L))
                cur = [order[k]]
                y = (lines - av) * L
                k += 1
                continue
        moved = []
        while cur and rows[cur[-1]]['tag'] in ('h2.sec', 'h3', 'h2.sec.page-break'):
            moved.insert(0, cur.pop())
        if moved:
            y -= sum(rows[i]['h'] + rows[i]['gap'] for i in moved)
        pages.append((cur, y))
        cur, y = [], 0
        for i in moved:
            y += (0 if y == 0 else rows[i]['gap']) + rows[i]['h']
            cur.append(i)
    pages.append((cur, y))
    return pages


def show(rows, pages, label=''):
    if label:
        print('==', label, len(pages), 'pages')
    for n, (blocks, used) in enumerate(pages):
        first = rows[blocks[0]]['text'][:22] if blocks else ''
        print(f'{n + 1:2d} fill {used / H:.2f} blank {H - used:4d}  '
              f'[{",".join(map(str, blocks))}]  {first}')


def parse_order(spec, n):
    """'0-20,25,21-24,26-' 같은 글을 블록 번호 목록으로."""
    out = []
    for part in spec.split(','):
        if '-' in part:
            a, b = part.split('-')
            out.extend(range(int(a), int(b) + 1 if b else n))
        elif part:
            out.append(int(part))
    return out


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    rows = load(sys.argv[1])
    order = list(range(len(rows)))
    args = sys.argv[2:]
    while args:
        a = args.pop(0)
        if a == '--shrink':
            i, d = args.pop(0).split('=')
            rows[int(i)]['h'] += int(d)
        else:
            order = parse_order(a, len(rows))
    show(rows, simulate(rows, order), sys.argv[1])
