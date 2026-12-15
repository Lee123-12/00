"""절 안에서 옮길 수 있는 블록의 순서를 바꿔 가며 빈 곳이 적은 쪽 배치를 찾는다 (pagesim 규칙 그대로).

쓰는 법(책 폴더에서 python3 build.py 뒤)
  node ../tools/blocks.js . Ⅰ-4 > /tmp/b.txt
  python3 ../tools/ordersearch.py /tmp/b.txt 0-4 "5-12|13|14|15" "16-21|22|23" "42-45|46-47|48-49|53|!57-58"

- 인자 하나 = 절 하나. '|'로 나눈 첫 칸은 고정된 앞부분, 나머지 칸은 자리를 바꿀 수 있는 묶음(블록 번호 a-b는 함께 다님).
- 묶음 앞에 !를 붙이면 그 절의 맨 끝에 고정한다(한눈에 정리 표 등).
- 절 인자를 =로 시작하면 ';'로 나눈 순서 후보만 시험한다(예: "=14-21,22-30;14-15,22-25,16-21,26-30").
- 마지막 절 뒤의 블록(단원 마무리 문제)은 넣지 않는다. 결과는 점수 순으로 5개. 뜻이 자연스러운 것을 골라 소스 순서를 바꾼다.
점수 = (쪽 수, 마지막 쪽을 뺀 빈 곳 제곱의 합, 마지막 쪽 빈 곳).
"""
import itertools
import sys

from pagesim import H, load, simulate


def rng(t):
    out = []
    for part in t.split(','):
        if '-' in part:
            a, b = part.split('-')
            out.extend(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return out


def section_options(spec):
    if spec.startswith('='):                      # 뜻이 통하는 순서만 직접 나열: =0-3,5,4;0-5
        for alt in spec[1:].split(';'):
            yield rng(alt)
        return
    cells = spec.split('|')
    head = rng(cells[0])
    units, last = [], []
    for c in cells[1:]:
        (last if c.startswith('!') else units).append(rng(c.lstrip('!')))
    for p in itertools.permutations(units):
        yield head + [b for u in p for b in u] + [b for u in last for b in u]


def score(rows, order, final):
    pages = simulate(rows, order)
    done = pages if final else pages[:-1]
    blanks = [H - u for _, u in done]
    if final:
        return (len(pages), sum(b * b for b in blanks[:-1]), blanks[-1]), pages
    return (len(pages), sum(b * b for b in blanks), -pages[-1][1]), pages


def main():
    rows = load(sys.argv[1])
    specs = sys.argv[2:]
    beam = [[]]
    for si, spec in enumerate(specs):
        final = si == len(specs) - 1
        cand = []
        for base in beam:
            for o in section_options(spec):
                sc, _ = score(rows, base + o, final)
                cand.append((sc, base + o))
        cand.sort(key=lambda t: t[0])
        seen, nb = set(), []
        for sc, od in cand:
            key = (sc[0], sc[2]) if not final else tuple(od)
            if key in seen:
                continue
            seen.add(key)
            nb.append(od)
            if len(nb) >= (40 if not final else 5):
                break
        beam = nb
    for od in beam:
        sc, pages = score(rows, od, True)
        print('==', sc)
        print(','.join(map(str, od)))
        for n, (b, u) in enumerate(pages):
            print(f'{n + 1:2d} fill {u / H:.2f} blank {H - u:4d}  {b}')


if __name__ == '__main__':
    main()
