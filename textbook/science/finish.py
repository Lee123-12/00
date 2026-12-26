#!/usr/bin/env python3
"""완성한 PDF에 제목과 책갈피(대단원 > 중단원 > 소단원, 정답과 풀이)를 넣고, 차례의 쪽 연결을 되살린다.

    python3 finish.py 1 out/science1.pdf     # make.sh가 마지막에 부른다

쪽수는 build/pages.json(본문 쪽 번호)에서 읽는다. 표지가 한 쪽 있으므로 본문 n쪽은 PDF의 n+1번째 쪽이다.
pdfunite로 합치면 '#m-…' 연결의 도착점 이름이 사라지므로, 이름을 쪽으로 바꾸어 적는다.
pypdf가 없으면 아무것도 바꾸지 않는다.
"""
import json
import sys
from pathlib import Path
from urllib.parse import unquote

import books

try:
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import ArrayObject, NameObject
except ImportError:
    PdfWriter = None

HERE = Path(__file__).resolve().parent


def fix_links(w, pages):
    """도착점 이름이 'm-소단원'인 연결을 그 쪽으로 가는 연결로 바꾼다. 바꾼 수를 돌려준다."""
    n = 0
    for page in w.pages:
        for ref in page.get('/Annots') or []:
            a = ref.get_object()
            key = unquote(str(a.get('/Dest', ''))).lstrip('/').removeprefix('m-')
            if a.get('/Subtype') == '/Link' and key in pages:
                a[NameObject('/Dest')] = ArrayObject([w.pages[pages[key]].indirect_reference, NameObject('/Fit')])
                n += 1
    return n


def main():
    book, path = sys.argv[1], Path(sys.argv[2])
    if PdfWriter is None:
        print('pypdf가 없어 책갈피를 넣지 않았다')
        return
    books.use(book)
    pages = json.loads((HERE / 'build' / 'pages.json').read_text())
    w = PdfWriter(clone_from=PdfReader(path))
    name = f'{books.title()} 개념 자습서'
    w.add_metadata({'/Title': name})
    w.add_outline_item('이 책의 구성', 1)
    w.add_outline_item('차례', 2)
    for roman, ptitle, _, chapters in books.parts():
        if f'part-{roman}' not in pages:
            continue
        part = w.add_outline_item(f'{roman}. {ptitle}', pages[f'part-{roman}'], bold=True, is_open=True)
        for ch_no, ch_title, us in chapters:
            codes = [(books.code_of(roman, ch_no, u[0]), u[1]) for u in us]
            codes = [(c, n) for c, n in codes if c in pages]
            up = w.add_outline_item(f'{ch_no}. {ch_title}', pages[codes[0][0]], parent=part) if ch_no and codes else part
            for code, unit in codes:
                w.add_outline_item(f'{code} {unit}', pages[code], parent=up)
    sol = w.add_outline_item('정답과 풀이', pages['sol'], bold=True, is_open=False)
    for code, _, _, _, unit, _, mod in books.units():
        if mod:
            w.add_outline_item(f'{code} {unit}', pages[f'sol-{code}'], parent=sol)
    w.page_mode = '/UseOutlines'
    links = fix_links(w, pages)
    w.write(path)
    print(f'책갈피와 연결 {links}개를 넣었다: {path}')


if __name__ == '__main__':
    main()
