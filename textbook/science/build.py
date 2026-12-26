#!/usr/bin/env python3
"""통합과학 자습서 HTML 빌더.

    ./make.sh 1                  # 통합과학1 전체 빌드 (차례 쪽수까지 맞춘 PDF)
    python3 build.py 1           # build/cover.html, build/body.html 만 만들기
    python3 build.py 1 --final   # 쪽수 찾기용 표시를 지운 마지막 출력용

구성: 표지(cover.html) + 본문(body.html)
본문 = 이 책의 구성 → 차례 → 대단원 표지 → 소단원들 → 정답과 풀이(모든 소단원)
소단원 내용은 units/, 목차와 성취기준은 books.py에 있다. 모듈이 없는 소단원은 차례에 「제작 예정」으로 나온다.
"""
import importlib
import json
import re
import sys
from itertools import groupby
from pathlib import Path

import books
import draw

HERE = Path(__file__).resolve().parent
OUT = HERE / 'build'

# 숫자와 단위 사이(9.8 m/s², 25 °C, 30 mL)에서 줄이 바뀌지 않게 한다.
# 태그 밖의 글자에만 적용한다. SVG 경로 데이터(예: "0 0 A 5 5")를 건드리지 않기 위해서이다.
UNITS = (r'(?:kg·m/s|m/s²|km/h|cm/s|km/s|m/s|N·s|kWh|Wh|kW|MW|GW|W|kJ|J|kcal|cal|kN|N|Hz|MB|GB|TB|mg/L|g/cm³|mol|'
         r'mL|L|hPa|atm|Pa|kg|mg|μg|g|°C|K|%|ppm|μm|nm|cm|mm|km|m|min|ms|s|h|mV|V|mA|A|Ω)(?![A-Za-z])')
UNIT_GAP = re.compile(r'(?<=[0-9⁰¹²³⁴⁵⁶⁷⁸⁹억만조]) (?=' + UNITS + ')')
# 10<sup>−19</sup> C 처럼 지수 뒤에 단위가 올 때
UNIT_AFTER_TAG = re.compile(r'(</sup>|</span>) (?=' + UNITS + ')')
# '㉡은', '①에서', 'Ⅱ단원'처럼 동그라미 글자·로마 숫자와 뒤의 한글 사이에서 줄이 바뀌지 않게 한다(U+2060 단어 결합자).
CIRC_JOIN = re.compile(r'([\u2160-\u217f\u2460-\u2473\u3260-\u327b])(?=[가-힣])')
# '(2) 기온이 …'에서 번호만 줄 끝에 남지 않게 한다.
ITEM_GAP = re.compile(r'(?<=\([1-9]\)) (?=\S)')
# 쪽수를 찾는 데 쓰는 표시. 마지막 출력에서는 글자를 지우고 차례에서 건너올 자리로만 남긴다.
MARK = re.compile(r'<span class="marker">@@(.+?)@@</span>')


def keep_units(html):
    parts = re.split(r'(<[^>]*>)', html)
    html = ''.join(p if p.startswith('<') else CIRC_JOIN.sub('\\1\u2060', ITEM_GAP.sub('\u00a0', UNIT_GAP.sub('\u00a0', p)))
                   for p in parts)
    html = UNIT_AFTER_TAG.sub('\\1\u00a0', html)
    # 풀이의 '(○)', '(×)'가 줄 앞에 홀로 남지 않게 앞 낱말과 붙인다.
    html = html.replace(' (○)', '\u00a0(○)').replace(' (×)', '\u00a0(×)')
    # '<보기>에서'가 '<'와 '보기>' 사이에서 갈라지지 않게 한다.
    return html.replace('&lt;보기&gt;에서', '<span class="nw">&lt;보기&gt;에서</span>')


def load_units():
    return {code: importlib.import_module(f'units.{mod}') for code, *_, mod in books.units() if mod}


def marker(key):
    return f'<span class="marker">@@{key}@@</span>'


def std_text(stds):
    """차례의 성취기준 번호. 앞부분이 같으면 줄여 쓴다: [10통과1-02-03, 04]"""
    head, *rest = stds
    return '[' + ', '.join([head] + [s.rsplit('-', 1)[1] for s in rest]) + ']'


def how_to_use():
    atoms = ''.join(f'<span>{draw.legend_atom(el)} {name}</span>' for el, name in
                    [('H', '수소'), ('C', '탄소'), ('N', '질소'), ('O', '산소'), ('Na', '나트륨'), ('Cl', '염소')])
    ions = (f'<span>{draw.legend_ion("+")} 양이온</span><span>{draw.legend_ion("-")} 음이온</span>'
            f'<span>{draw.legend_dot(draw.E_COL)} 전자(회색 점은 안쪽 전자 껍질의 전자)</span>')
    arrows = [(draw.RED, '힘'), (draw.BLUE, '속도, 물질의 이동'), (draw.ORANGE, '에너지의 흐름, 운동량')]
    eras = ''
    if books.title() == '통합과학2':
        from fossil import ERA
        arrows = [(draw.BLUE, '물질의 이동'), (draw.ORANGE, '에너지의 흐름')]
        eras = '<div class="legend" style="margin-top:1.5mm">' + ''.join(
            f'<span><span class="sw" style="background:{c}"></span> {name}</span>' for name, (c, _) in ERA.items()) + '</div>'
    arrows = ''.join(f'<span>{draw.legend_arrow2(c)} {name}</span>' for c, name in arrows)
    n = len(books.units())
    return f'''
<div class="unit-head"><div class="no">시작하기 전에</div><h1>이 책의 구성</h1></div>
<p>이 책은 고등학교 1학년 ‘{books.title()}’을 <b>교과서 차례 그대로</b> {n}개 소단원으로 나누어 설명한다. 소단원의 순서와 이름은 동아출판 교과서의 차례를 따랐고, 설명과 그림, 문제는 2022 개정 교육과정의 성취기준에 맞추어 새로 만들었다.</p>
<table class="t guide">
<tr><th style="width:29%">구성</th><th>내용</th></tr>
<tr><td><span class="sw" style="background:#5b6578"></span> 학습 목표 · 성취기준</td><td style="text-align:left">소단원에서 무엇을 할 수 있어야 하는지와 교육과정의 성취기준 원문을 먼저 확인한다.</td></tr>
<tr><td><span class="sw" style="background:#14837d"></span> 중학교 복습</td><td style="text-align:left">필요한 중학교 내용을 짧게 되짚는다. ‘앞에서 배운 내용’은 앞 소단원을 되짚는다.</td></tr>
<tr><td><span class="sw" style="background:#3d63b8"></span> 핵심 개념</td><td style="text-align:left">꼭 알아야 할 내용을 짧게 정리했다. 수업 시작과 복습 때 먼저 본다.</td></tr>
<tr><td><span class="sw" style="background:#5b6578"></span> 풀이 순서 · 탐구 활동</td><td style="text-align:left">계산이나 그래프 읽기, 실험처럼 순서가 있는 내용을 단계별로 보여 준다.</td></tr>
<tr><td><span class="sw" style="background:#c58a00"></span> 비유</td><td style="text-align:left">어려운 개념을 익숙한 상황에 빗대어 설명했다. 꼭 필요한 곳에만 넣었다.</td></tr>
<tr><td><span class="sw" style="background:#c63d3d"></span> 오개념 바로잡기</td><td style="text-align:left">학생들이 자주 틀리는 생각(✗)과 올바른 생각(✓)을 나란히 비교한다.</td></tr>
<tr><td><span class="sw" style="background:#2f8a57"></span> 예제</td><td style="text-align:left">개념을 배운 바로 그 자리에서 풀어 보는 문제이다.</td></tr>
<tr><td><span class="sw" style="background:#24386b"></span> 마무리 문제</td><td style="text-align:left">내신 시험 형식(보기 고르기, 계산, 서술형)으로 소단원 전체를 점검한다.</td></tr>
<tr><td><span class="sw" style="background:#ffffff;border:0.3mm solid #9aa7c2"></span> 정답과 풀이</td><td style="text-align:left">모든 예제와 마무리 문제의 풀이를 <b>책 맨 뒤</b>에 소단원별로 모았다.</td></tr>
</table>
<h3>그림 속 약속</h3>
<div class="legend">{atoms}</div>
<div class="legend" style="margin-top:1.5mm">{ions}</div>
<div class="legend" style="margin-top:1.5mm">{arrows}</div>
{eras}<p class="small">원자와 이온의 크기와 색은 실제 모습이 아니라 구별하기 쉽게 정한 약속이다. 화살표의 색은 대체로 위와 같은 뜻으로 쓴다.</p>
<h3>주기율표(1~20번 원소)</h3>
<figure>{draw.periodic_table()}</figure>
'''


def toc(pages):
    rows = ''
    for roman, ptitle, _, chapters in books.parts():
        rows += (f'<tr class="part-row"><td colspan="3"><a href="#m-part-{roman}">{roman}. {ptitle}</a></td>'
                 f'<td class="pg">{pages.get(f"part-{roman}", "")}</td></tr>')
        for ch_no, ch_title, us in chapters:
            if ch_no:
                rows += f'<tr class="ch-row"><td colspan="4">{ch_no}. {ch_title}</td></tr>'
            for no, name, stds, mod in us:
                code = books.code_of(roman, ch_no, no)
                pg = pages.get(code, '') if mod else '제작 예정'
                label = f'<a href="#m-{code}">{name}</a>' if mod else name
                rows += (f'<tr{"" if mod else " class=todo"}><td class="code">{no}</td><td>{label}</td>'
                         f'<td class="std">{std_text(stds)}</td><td class="pg">{pg}</td></tr>')
    rows += f'<tr class="part-row"><td colspan="3"><a href="#m-sol">정답과 풀이</a></td><td class="pg">{pages.get("sol", "")}</td></tr>'
    todo = any(not u[-1] for u in books.units())
    note = ' ‘제작 예정’인 소단원은 차례대로 추가한다.' if todo else ''
    return f'''
<div class="unit-head page-break"><div class="no">{books.title()} 개념 자습서</div><h1>차례</h1></div>
<p class="small">오른쪽의 [ ]는 관련된 성취기준의 번호이다.{note}</p>
<table class="toc">{rows}</table>
'''


def part_open(roman, ptitle, intro, chapters):
    body = ''
    for ch_no, ch_title, us in chapters:
        if ch_no:
            body += f'<div class="part-ch"><b>{ch_no}</b>{ch_title}</div>'
        else:
            body += '<div class="part-sub">이 대단원의 소단원과 성취기준</div>'
        rows = ''
        # 성취기준이 같은 이웃 소단원은 성취기준 칸을 하나로 합친다
        for stds, same in groupby(us, key=lambda u: u[2]):
            same = list(same)
            st = '<br>'.join(f'<b>[{s}]</b> {books.STANDARDS[s]}' for s in stds)
            for k, (no, name, _, _) in enumerate(same):
                std_cell = f'<td class="stdtext" rowspan="{len(same)}">{st}</td>' if k == 0 else ''
                rows += (f'<tr><td class="code">{books.code_of(roman, ch_no, no)}</td>'
                         f'<td class="title">{name}</td>{std_cell}</tr>')
        body += f'<table class="part-units">{rows}</table>'
    return f'''
<div class="part page-break">{marker('part-' + roman)}
<div class="part-label">대단원</div><div class="part-no">{roman}</div><h1>{ptitle}</h1>
<p class="part-intro">{intro}</p>
{body}
</div>
'''


def solutions_all(mods):
    out = f'<h2 class="sec page-break">{marker("sol")}<span class="n">풀이</span>정답과 풀이</h2>'
    for code, _, _, _, name, _, mod in books.units():
        if mod:
            out += f'<div class="sol-unit">{marker("sol-" + code)}{code} {name}</div>' + mods[code].SOLUTIONS
    return out


def with_answer_page(code, body, pages):
    """마무리 문제 제목 오른쪽에 그 소단원의 풀이가 시작되는 쪽을 적는다."""
    head = '마무리 문제</h2>'
    assert body.count(head) == 1, (code, body.count(head))
    ref = f'<a class="ansref" href="#m-sol-{code}">정답과 풀이 {pages.get("sol-" + code, "000")}쪽</a>'
    return body.replace(head, '마무리 문제' + ref + '</h2>')


def cover():
    items = ''
    for roman, ptitle, _, chapters in books.parts():
        names = [c[1] for c in chapters if c[0]] or [u[1] for u in chapters[0][2]]
        items += (f'<li><b>{roman}</b><div><div class="pt">{ptitle}</div>'
                  f'<div class="pu">{" · ".join(names)}</div></div></li>')
    return f'''
<div class="cover">
  <div class="kicker">2022 개정 교육과정 · 고등학교 1학년</div>
  <h1>{books.title()} 개념 자습서</h1>
  <div class="sub">교과서 차례대로 배우는 개념 · 그림 · 예제</div>
  <div class="art">{draw.cover_art(books.title())}</div>
  <ul class="feat">
    <li>핵심 개념 요약</li><li>그림으로 보는 설명</li>
    <li>개념마다 바로 푸는 예제</li><li>오개념 바로잡기</li>
    <li>내신형 마무리 문제</li><li>책 맨 뒤 정답과 풀이</li>
  </ul>
  <div class="toc"><div class="h">대단원</div><ol class="parts">{items}</ol></div>
  <div class="foot">과외 수업용 · 내신 대비 · 고등학교 1학년 대상</div>
</div>'''


def page(title, body):
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="../style.css"></head>
<body>{body}</body></html>'''


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    books.use(args[0] if args else '1')
    OUT.mkdir(exist_ok=True)
    name = f'{books.title()} 개념 자습서'
    pages_file = OUT / 'pages.json'
    pages = json.loads(pages_file.read_text()) if pages_file.exists() else {}
    if pages.get('book') != books.title():      # 다른 책을 만들 때 남은 쪽수는 쓰지 않는다
        pages = {}
    mods = load_units()
    body = how_to_use() + toc(pages)
    for roman, ptitle, intro, chapters in books.parts():
        done = [books.code_of(roman, c, u[0]) for c, _, us in chapters for u in us if u[3]]
        if done:
            body += part_open(roman, ptitle, intro, chapters) + ''.join(with_answer_page(c, mods[c].BODY, pages) for c in done)
    body += solutions_all(mods)
    if '--final' in sys.argv:
        body = MARK.sub('<span class="marker" id="m-\\1">\u200b</span>', body)
    (OUT / 'body.html').write_text(page(name, keep_units(body)), encoding='utf-8')
    (OUT / 'cover.html').write_text(page('표지', cover()), encoding='utf-8')
    (OUT / 'book.json').write_text(json.dumps({'title': books.title(), 'footer': name}, ensure_ascii=False))
    print(f'wrote build/body.html | {books.title()} |', ', '.join(mods))


if __name__ == '__main__':
    main()
