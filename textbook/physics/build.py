#!/usr/bin/env python3
"""물리학 개념 자습서 HTML 빌더.

    ./make.sh            # 전체 빌드 (차례 쪽수까지 맞춘 PDF)

구성: 표지(cover.html) + 본문(body.html)
본문 = 이 책의 구성 → 차례 → 대단원 표지 → 단원들 → 정답과 풀이(모든 단원)
단원 내용은 units/uX_Y.py, 목차와 성취기준은 curriculum.py에 있다.
"""
import importlib
import json
import re
from pathlib import Path

import draw
from curriculum import PARTS

HERE = Path(__file__).resolve().parent
OUT = HERE / 'build'


# 숫자와 단위 사이(1000 J, 6 m/s, 25 %)에서 줄이 바뀌지 않게 한다.
# 태그 밖의 글자에만 적용한다. SVG 경로 데이터(예: "0 0 A 5 5")를 건드리지 않기 위해서이다.
UNITS = r'(?:kWh|Wh|h|kJ|kcal|cal|J|kN|N|kg|km|cm|mm|nm|m|s|%|kW|W|°C|K|mA|A|V|Ω|Hz|eV|C)(?![A-Za-z])'
UNIT_GAP = re.compile(r'(?<=[0-9⁰¹²³⁴⁵⁶⁷⁸⁹]) (?=' + UNITS + ')')
# 10<sup>−19</sup> C 처럼 지수 뒤에 단위가 올 때
UNIT_AFTER_TAG = re.compile(r'(</sup>|</span>) (?=' + UNITS + ')')


def keep_units(html):
    parts = re.split(r'(<[^>]*>)', html)
    html = ''.join(p if p.startswith('<') else UNIT_GAP.sub('\u00a0', p) for p in parts)
    html = UNIT_AFTER_TAG.sub('\\1\u00a0', html)
    # '<보기>에서'가 '<'와 '보기>' 사이에서 갈라지지 않게 한다.
    return html.replace('&lt;보기&gt;에서', '<span class="nw">&lt;보기&gt;에서</span>')


def load_units():
    mods = {}
    for _, _, _, units in PARTS:
        for code, _, _, _, mod in units:
            if mod:
                mods[code] = importlib.import_module(f'units.{mod}')
    return mods


def marker(key):
    return f'<span class="marker">@@{key}@@</span>'


def how_to_use():
    legend = ''.join(f'<span>{draw.legend_arrow(c)} {name}</span>' for c, name in
                     [(draw.BLUE, '속도'), (draw.GREEN, '가속도'), (draw.RED, '힘'), (draw.PURPLE, '변위 · 회전 방향'), (draw.ORANGE, '운동량'), (draw.TEAL, '전기장')])
    return f'''
<div class="unit-head"><div class="no">시작하기 전에</div><h1>이 책의 구성</h1></div>
<p>이 책은 2022 개정 교육과정 ‘물리학’의 성취기준 18개를 <b>순서 그대로</b> 18개 단원으로 나누어 설명한다. 단원마다 해당 성취기준의 원문을 함께 실었으니, 학교 진도와 맞추어 공부할 수 있다.</p>
<table class="t">
<tr><th style="width:28%">구성</th><th>내용</th></tr>
<tr><td><span class="sw" style="background:#5b6578"></span> 학습 목표 · 성취기준</td><td style="text-align:left">단원에서 무엇을 할 수 있어야 하는지와 교육과정의 성취기준 원문을 먼저 확인한다.</td></tr>
<tr><td><span class="sw" style="background:#3d63b8"></span> 핵심 개념</td><td style="text-align:left">꼭 알아야 할 내용을 짧게 정리했다. 수업 시작과 복습 때 먼저 본다.</td></tr>
<tr><td><span class="sw" style="background:#c58a00"></span> 비유로 이해하기</td><td style="text-align:left">어려운 개념을 익숙한 상황에 빗대어 설명했다. 꼭 필요한 곳에만 넣었다.</td></tr>
<tr><td><span class="sw" style="background:#c63d3d"></span> 오개념 바로잡기</td><td style="text-align:left">학생들이 자주 틀리는 생각(✗)과 올바른 생각(✓)을 나란히 비교한다.</td></tr>
<tr><td><span class="sw" style="background:#2f8a57"></span> 예제</td><td style="text-align:left">개념을 배운 바로 그 자리에서 풀어 보는 문제이다.</td></tr>
<tr><td><span class="sw" style="background:#24386b"></span> 단원 마무리 문제</td><td style="text-align:left">내신 시험 형식(보기 고르기, 계산, 서술형)으로 단원 전체를 점검한다.</td></tr>
<tr><td>정답과 풀이</td><td style="text-align:left">모든 단원의 예제와 단원 마무리 문제 풀이를 <b>책 맨 뒤</b>에 모았다.</td></tr>
</table>
<h3>그림 속 약속</h3>
<div class="legend">{legend}</div>
<p class="small">무게중심은 검은 점, 파란 점선은 연직선을 나타낸다. 이 책에서 중력 가속도는 <i>g</i> = 10 m/s²으로 계산하고, 특별한 말이 없으면 공기 저항과 마찰은 무시한다.</p>
'''


def toc(pages):
    rows = ''
    for roman, ptitle, _, units in PARTS:
        pp = pages.get(f'part-{roman}', '')
        rows += f'<tr class="part-row"><td colspan="3">{roman}. {ptitle}</td><td class="pg">{pp}</td></tr>'
        for code, title, std, _, mod in units:
            if mod:
                rows += (f'<tr><td class="code">{code}</td><td>{title}</td><td class="std">[{std}]</td>'
                         f'<td class="pg">{pages.get(code, "")}</td></tr>')
            else:
                rows += (f'<tr class="todo"><td class="code">{code}</td><td>{title}</td><td class="std">[{std}]</td>'
                         f'<td class="pg">제작 예정</td></tr>')
    rows += f'<tr class="part-row"><td colspan="3">정답과 풀이</td><td class="pg">{pages.get("sol", "")}</td></tr>'
    todo = any(u[4] is None for _, _, _, units in PARTS for u in units)
    note = ' ‘제작 예정’인 단원은 차례대로 추가한다.' if todo else ''
    return f'''
<div class="unit-head page-break"><div class="no">물리학 개념 자습서</div><h1>차례</h1></div>
<p class="small">단원 순서는 교육과정 성취기준 순서와 같다.{note}</p>
<table class="toc">{rows}</table>
'''


def part_open(roman, ptitle, intro, units):
    rows = ''.join(f'<tr><td class="code">{code}</td><td class="title">{title}</td>'
                   f'<td class="stdtext"><b>[{std}]</b> {text}</td></tr>' for code, title, std, text, _ in units)
    return f'''
<div class="part page-break">{marker('part-' + roman)}
<div class="part-label">대단원</div><div class="part-no">{roman}</div><h1>{ptitle}</h1>
<p class="part-intro">{intro}</p>
<div class="part-sub">이 대단원의 단원과 성취기준</div>
<table class="part-units">{rows}</table>
</div>
'''


def solutions_all(mods):
    out = f'<h2 class="sec page-break">{marker("sol")}<span class="n">풀이</span>정답과 풀이</h2>'
    for _, _, _, units in PARTS:
        for code, title, _, _, mod in units:
            if mod:
                out += f'<div class="sol-unit">{code} {title}</div>' + mods[code].SOLUTIONS
    return out


def cover():
    parts = ''.join(f'<li><b>{roman}</b><div><div class="pt">{ptitle}</div>'
                    f'<div class="pu">{" · ".join(t for _, t, _, _, _ in units)}</div></div></li>'
                    for roman, ptitle, _, units in PARTS)
    return f'''
<div class="cover">
  <div class="kicker">2022 개정 교육과정 · 고등학교 물리학</div>
  <h1>물리학 개념 자습서</h1>
  <div class="sub">성취기준 순서대로 배우는 개념 · 그림 · 예제</div>
  <div class="art">{draw.cover_art()}</div>
  <ul class="feat">
    <li>핵심 개념 요약</li><li>그림으로 보는 설명</li>
    <li>개념마다 바로 푸는 예제</li><li>오개념 바로잡기</li>
    <li>내신형 단원 마무리 문제</li><li>책 맨 뒤 정답과 풀이</li>
  </ul>
  <div class="toc"><div class="h">대단원</div><ol class="parts">{parts}</ol></div>
  <div class="foot">과외 수업용 · 내신 대비 · 통합과학을 마친 고등학생 대상</div>
</div>'''


def page(title, body):
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><title>{title}</title>
<link rel="stylesheet" href="../style.css"></head>
<body>{body}</body></html>'''


def main():
    OUT.mkdir(exist_ok=True)
    pages_file = OUT / 'pages.json'
    pages = json.loads(pages_file.read_text()) if pages_file.exists() else {}
    mods = load_units()
    body = how_to_use() + toc(pages)
    for roman, ptitle, intro, units in PARTS:
        done = [u for u in units if u[4]]
        if not done:
            continue
        body += part_open(roman, ptitle, intro, units)
        for code, *_ in done:
            body += mods[code].BODY
    body += solutions_all(mods)
    body = keep_units(body)
    (OUT / 'body.html').write_text(page('물리학 개념 자습서', body), encoding='utf-8')
    (OUT / 'cover.html').write_text(page('표지', cover()), encoding='utf-8')
    print('wrote build/body.html | units:', ', '.join(mods))


if __name__ == '__main__':
    main()
