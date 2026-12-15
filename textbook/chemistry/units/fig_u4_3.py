"""Ⅳ-3 중화 반응과 양적 관계: 그림

색 약속(Ⅳ-1과 같다): 수소 이온(H+, 수용액에서는 H3O+) = 빨강, 수산화 이온(OH-) = 파랑,
반응에 참여하지 않는 구경꾼 이온(Na+, Cl-, SO4^2- 등) = 회색, 물 분자 = 흰 타원.
그래프에서 구경꾼 이온은 Na+ 진한 회색 점선, Cl- 연한 회색 실선으로 나눈다.
BTB 용액을 넣은 수용액은 액성에 따라 연노랑(산성)·연초록(중성)·연파랑(염기성)으로 칠한다.
문제 그림의 이온 모형은 색 없이 모양(●, ▲, ◆)으로만 나타내어 답이 드러나지 않게 한다.
"""
from draw import *  # noqa: F401,F403
from units.fig_u2_1 import WATER
from units.fig_u4_1 import _beaker, ion_c, pill, H3O_C, OH_C, SPEC_C, MOL_C

BTB = {'y': '#fbf0b4', 'g': '#d3ecce', 'b': '#d4e0f6'}    # BTB 용액을 넣은 수용액
BAND = {'y': '#f1d348', 'g': '#5fb35a', 'b': '#3c6fc4'}   # 띠 색 (Ⅳ-1 지시약 그림과 같다)
NA_C = '#4f5869'    # 그래프의 Na+
CL_C = '#a3abbb'    # 그래프의 Cl-
SHAPE_C = '#4f5869'  # 문제 그림의 모양 모형


def _ion(x, y, f, r=10.5, size=7.6):
    if f == 'H2O':
        return pill(x, y, 'H2O', w=34, size=8)
    if f.startswith('SO4'):
        return pill(x, y, f, True, w=40, size=8)
    kind = {'H+': 'h', 'OH-': 'oh'}.get(f, 's')
    return ion_c(round(x, 1), round(y, 1), f, kind, r, size)


def _ions(cx, rows, items, dx=28, jit=3):
    """rows: 줄마다의 y, items: 줄마다의 이온 목록. 줄 안에서 가운데 맞춤, 조금씩 엇갈린다."""
    b = ''
    k = 0
    for y, row in zip(rows, items):
        n = len(row)
        for j, f in enumerate(row):
            x = cx + (j - (n - 1) / 2) * dx
            b += _ion(x, y + (jit if k % 2 else -jit) * 0.6, f)
            k += 1
    return b


def _c(f, col, size=10.5):
    """그림 글자 속 색 있는 화학식"""
    return f'<tspan fill="{col}" font-weight="700">{chs(f, size)}</tspan>'


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 중화 반응', chs('H+', 10) + ' + ' + chs('OH-', 10) + ' → ' + chs('H2O', 10), BLUE)
    b += node_(168, '② 이온 수의 변화', '중화점 앞뒤로 달라진다', GREEN)
    b += node_(334, '③ 양적 관계', chs('H+', 10) + '의 양 = ' + chs('OH-', 10) + '의 양', ORANGE)
    b += node_(500, '④ 혼합 용액', '남은 이온이 액성을 정한다', PURPLE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '산의 ' + chs('H+', 10.5) + '과 염기의 ' + chs('OH-', 10.5) + '은 1 : 1의 몰수비로 반응하여 물이 된다',
           10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 중화 반응 ─────────────────────────────────────────
def fig_neut():
    """염산과 수산화 나트륨 수용액을 섞을 때 (물 분자는 생긴 것만 그린다)"""
    TOP, H = 14, 112
    b = ''
    bk, _ = _beaker(86, TOP, 140, H, 0.8)
    b += bk + _ions(86, (64, 100), (['H+', 'Cl-', 'H+', 'Cl-'], ['Cl-', 'H+', 'Cl-', 'H+']), 30)
    b += T(176, 84, '+', 22, MUTED, weight=700)
    bk, _ = _beaker(266, TOP, 140, H, 0.8)
    b += bk + _ions(266, (64, 100), (['Na+', 'OH-', 'Na+', 'OH-'], ['OH-', 'Na+', 'OH-', 'Na+']), 30)
    b += arrow(350, 78, 402, 78, MUTED, 2, 8) + T(376, 68, '섞는다', 10.5, MUTED, weight=700)
    bk, _ = _beaker(522, TOP, 200, H, 0.86)
    b += bk + _ions(522, (54, 82, 110), (['Na+', 'H2O', 'Cl-', 'H2O'], ['Cl-', 'Na+', 'H2O', 'Na+'],
                                         ['H2O', 'Cl-', 'Na+', 'Cl-']), 44)
    y1, y2 = TOP + H + 18, TOP + H + 35
    b += T(86, y1, '(가) 염산', 11, INK, weight=700)
    b += T(86, y2, chs('H+', 10) + ' 4개, ' + chs('Cl-', 10) + ' 4개', 10, MUTED)
    b += T(266, y1, '(나) 수산화 나트륨 수용액', 11, INK, weight=700)
    b += T(266, y2, chs('Na+', 10) + ' 4개, ' + chs('OH-', 10) + ' 4개', 10, MUTED)
    b += T(522, y1, '(다) 섞은 용액', 11, INK, weight=700)
    b += T(522, y2, chs('Na+', 10) + ' 4개, ' + chs('Cl-', 10) + ' 4개, 물 분자 4개', 10, MUTED)
    return svg(640, TOP + H + 42, b)


# ── 2. 이온 수의 변화 ────────────────────────────────────
def fig_steps():
    """BTB 용액을 넣은 염산 10 mL에 수산화 나트륨 수용액을 5 mL씩 넣을 때 (물 분자는 그리지 않았다)"""
    TOP, H, W = 22, 118, 124
    bot = TOP + H
    rows3 = (bot - 70, bot - 44, bot - 18)
    data = ((80, 0.5, 'y', (['H+', 'Cl-', 'H+', 'Cl-'], ['Cl-', 'H+', 'Cl-', 'H+']), '(가) 0 mL', '노란색 · 산성'),
            (240, 0.62, 'y', (['H+', 'Cl-', 'Na+', 'Cl-'], ['Cl-', 'Na+', 'Cl-', 'H+']), '(나) 5 mL', '노란색 · 산성'),
            (400, 0.74, 'g', (['Na+', 'Cl-', 'Na+', 'Cl-'], ['Cl-', 'Na+', 'Cl-', 'Na+']), '(다) 10 mL', '초록색 · 중성'),
            (560, 0.86, 'b', (['Na+', 'OH-', 'Cl-', 'Na+'], ['Cl-', 'Na+', 'Na+', 'Cl-'], ['Na+', 'Cl-', 'OH-', 'Na+']),
             '(라) 15 mL', '파란색 · 염기성'))
    b = ''
    for k, (cx, lev, c, items, lab, sub) in enumerate(data):
        bk, _ = _beaker(cx, TOP, W, H, lev, BTB[c])
        b += bk + _ions(cx, rows3[-len(items):], items, 28)
        b += T(cx, bot + 17, lab, 11, INK, weight=700)
        b += T(cx, bot + 34, 'BTB ' + sub, 10, MUTED)
        if k < 3:
            b += arrow(cx + 66, 62, cx + 94, 62, MUTED, 1.6, 6) + T(cx + 80, 52, '+5 mL', 9.5, MUTED)
    return svg(640, bot + 40, b)


def _xl(g, s, x1=None):
    """x축 이름을 눈금 글자 아래 가운데에 쓴다 (긴 이름이 눈금 글자와 겹치지 않게)"""
    ax = g.Y(0) if g.y0 <= 0 <= g.y1 else g.Y(g.y0)
    x1 = g.x1 if x1 is None else x1
    return T((g.X(g.x0) + g.X(x1)) / 2, ax + 31, s, 10.5, INK)


def _band(g, xs, y, h=12):
    """그래프 위쪽의 액성 띠: xs = [(x0, x1, 'y'|'b', 글자)]"""
    b = ''
    for x0, x1, c, s in xs:
        b += rect(round(g.X(x0), 1), y, round(g.X(x1) - g.X(x0), 1), h, BAND[c], 'none', 0, 0)
        b += T((g.X(x0) + g.X(x1)) / 2, y + 9.5, s, 9, INK if c == 'y' else '#fff', weight=700)
    return b


def fig_ion_graph():
    """염산 10 mL에 수산화 나트륨 수용액을 넣을 때 이온 수와 물 분자 수 (그림 3과 같은 수)"""
    b = ''
    xl = '넣은 NaOH 수용액의 부피(mL)'
    # (가) 각 이온의 수
    g = Graph(318, 220, (0, 16.4), (0, 7.2), '', '이온 수', L=30, R=40, Tm=46, B=40)
    g.back.append(line(g.X(10), g.Y(0), g.X(10), g.Y(7.0), GRAY, 1.1, '5 4'))
    g.plot([(0, 4), (15, 4)], CL_C, 2.6)
    g.plot([(0, 0), (15, 6)], NA_C, 2.4, '6 4')
    g.plot([(0, 0), (10, 0), (15, 2)], OH_C, 2.6)
    g.plot([(0, 4), (10, 0), (15, 0)], H3O_C, 2.6)
    g.note(15.4, 6.0 - 0.15, chs('Na+', 10.5), 10.5, NA_C, 'start', 700)
    g.note(15.4, 4.0 - 0.15, chs('Cl-', 10.5), 10.5, '#7d8698', 'start', 700)
    g.note(15.4, 2.0 - 0.15, chs('OH-', 10.5), 10.5, OH_C, 'start', 700)
    g.note(0.9, 2.1, chs('H+', 10.5), 10.5, H3O_C, 'start', 700)
    g.note(10.3, 6.6, '중화점', 9.5, MUTED, 'start', 700)
    for x in (5, 10, 15):
        g.xtick(x)
    for v in (2, 4, 6):
        g.ytick(v)
    b += _band(g, ((0, 10, 'y', '산성'), (10, 15, 'b', '염기성')), 24)
    b += rect(round(g.X(9.7), 1), 22, round(g.X(10.3) - g.X(9.7), 1), 16, BAND['g'], 'none', 0, 0)
    b += T(g.X(10), 18, '중성', 9, GREEN, weight=700)
    b += T(g.X(7.5), 236, '(가) 각 이온의 수', 11, INK, weight=700)
    b += g.render() + _xl(g, xl, 15)
    # (나) 전체 이온 수와 생성된 물 분자 수
    g2 = Graph(318, 220, (0, 16.4), (0, 14.4), '', '수', ox=322, L=30, R=40, Tm=46, B=40)
    g2.back.append(line(g2.X(10), g2.Y(0), g2.X(10), g2.Y(14.0), GRAY, 1.1, '5 4'))
    g2.plot([(0, 8), (10, 8), (15, 12)], INK, 2.6)
    g2.plot([(0, 0), (10, 4), (15, 4)], MOL_C, 2.6, '7 4')
    g2.note(1.0, 9.1, '전체 이온 수', 10.5, INK, 'start', 700)
    g2.note(11.0, 5.0, '물 분자 수', 10.5, MOL_C, 'start', 700)
    g2.note(10.3, 13.2, '중화점', 9.5, MUTED, 'start', 700)
    for x in (5, 10, 15):
        g2.xtick(x)
    for v in (4, 8, 12):
        g2.ytick(v)
    b += _band(g2, ((0, 10, 'y', '산성'), (10, 15, 'b', '염기성')), 24)
    b += rect(round(g2.X(9.7), 1), 22, round(g2.X(10.3) - g2.X(9.7), 1), 16, BAND['g'], 'none', 0, 0)
    b += T(g2.X(10), 18, '중성', 9, GREEN, weight=700)
    b += T(g2.X(7.5), 236, '(나) 전체 이온 수와 생성된 물 분자 수', 11, INK, weight=700)
    b += g2.render() + _xl(g2, xl, 15)
    return svg(640, 244, b)


def fig_ba():
    """수산화 바륨 수용액에 황산을 넣을 때 전체 이온 수 (앙금이 생기는 중화 반응)"""
    g = Graph(300, 200, (0, 16.4), (0, 7.4), '', '전체 이온 수', L=30, R=14, Tm=26, B=40)
    g.back.append(line(g.X(10), g.Y(0), g.X(10), g.Y(7.0), GRAY, 1.1, '5 4'))
    g.plot([(0, 6), (10, 0), (15, 3)], INK, 2.6)
    g.front.append(circle(g.X(10), g.Y(0), 4, ORANGE, '#fff', 1.2))
    g.note(10.4, 6.5, '중화점', 9.5, MUTED, 'start', 700)
    g.note(1.0, 1.9, '이온이 거의 없어', 10, ORANGE, 'start', 700)
    g.note(1.0, 0.75, '전류가 거의 안 흐른다', 10, ORANGE, 'start', 700)
    for x in (5, 10, 15):
        g.xtick(x)
    for v in (3, 6):
        g.ytick(v)
    return svg(300, 200, g.render() + _xl(g, '넣은 황산의 부피(mL)', 15))


# ── 3. 양적 관계 ────────────────────────────────────────
def fig_amount():
    """완전히 중화되려면 H+의 양과 OH-의 양이 같아야 한다 (이온 모형 1개 = 0.001 mol, 막대 길이 ∝ 부피)"""
    b = ''
    for y0, tag, acid, aions, base, bw, bions, n in (
            (0, '(가)', '0.1 M 염산 20 mL', (['H+', 'H+'], ['Cl-', 'Cl-']), '0.1 M NaOH 수용액 20 mL', 100,
             (['OH-', 'OH-'], ['Na+', 'Na+']), 2),
            (100, '(나)', '0.1 M 황산 20 mL', (['H+', 'H+', 'SO4^2-'], ['H+', 'H+', 'SO4^2-']), '0.1 M NaOH 수용액 40 mL', 200,
             (['OH-', 'OH-', 'OH-', 'OH-'], ['Na+', 'Na+', 'Na+', 'Na+']), 4)):
        b += T(14, y0 + 58, tag, 11.5, INK, weight=700)
        b += T(90, y0 + 16, acid, 10.5, INK, weight=700)
        b += rect(40, y0 + 26, 100, 64, WATER, '#8fb4e3', 8, 1.2)
        if len(aions[0]) == 3:
            for yy, row in zip((y0 + 44, y0 + 72), aions):
                b += _ion(62, yy, row[0]) + _ion(88, yy, row[1]) + _ion(120, yy, row[2])
        else:
            b += _ions(90, (y0 + 44, y0 + 72), aions, 34, 0)
        b += T(160, y0 + 64, '+', 20, MUTED, weight=700)
        b += T(180 + bw / 2, y0 + 16, base, 10.5, INK, weight=700)
        b += rect(180, y0 + 26, bw, 64, WATER, '#8fb4e3', 8, 1.2)
        b += _ions(180 + bw / 2, (y0 + 44, y0 + 72), bions, 40 if bw > 100 else 34, 0)
        xr = 410
        b += T(xr, y0 + 48, _c('H+', H3O_C, 11.5) + f' {n}개 = ' + _c('OH-', OH_C, 11.5) + f' {n}개', 11.5, INK, 'start', 700)
        b += T(xr, y0 + 70, f'→ 물 분자 {n}개가 생기고 완전히 중화된다', 10.5, MUTED, 'start')
    return svg(640, 196, b)


def fig_grid():
    """탐구 활동: 결과를 그릴 빈 그래프"""
    g = Graph(262, 196, (0, 26.5), (20, 30.8), '', '최고 온도(°C)', L=34, R=10, Tm=22, B=38)
    for x in range(1, 26):
        g.back.append(line(g.X(x), g.Y(20), g.X(x), g.Y(30), '#e3e7ee' if x % 5 else '#c9cfda', 0.8))
    for t in range(21, 31):
        g.back.append(line(g.X(0), g.Y(t), g.X(25), g.Y(t), '#e3e7ee' if t % 2 else '#c9cfda', 0.8))
    for x in (5, 10, 15, 20, 25):
        g.xtick(x)
    for t in (22, 24, 26, 28, 30):
        g.ytick(t)
    s = g.render().replace(f'>0</text>', '></text>')
    s += T(g.X(0) - 7, g.Y(20) + 4, '20', 11, INK, 'end') + _xl(g, '황산의 부피 <tspan font-style="italic">x</tspan>(mL)', 25)
    return svg(262, 196, s)


# ── 문제 그림 ───────────────────────────────────────────
def _shape(x, y, kind):
    if kind == 'c':
        return circle(x, y, 8, SHAPE_C, SHAPE_C, 1.2)
    if kind == 't':
        return poly([(x, y - 9.5), (x + 9.5, y + 7), (x - 9.5, y + 7)], '#b4bccb', SHAPE_C, 1.3)
    return poly([(x, y - 10), (x + 10, y), (x, y + 10), (x - 10, y)], '#fff', SHAPE_C, 1.4)


def fig_q_model():
    """문제: 산성인 혼합 용액 속 이온 (◆ 4개, ● 2개, ▲ 2개)"""
    bk, _ = _beaker(82, 8, 150, 118, 0.8)
    b = bk
    for x, y, k in ((40, 62, 'd'), (74, 56, 'c'), (108, 64, 'd'), (132, 92, 't'), (50, 98, 't'),
                    (86, 92, 'd'), (118, 112, 'c'), (36, 116, 'd')):
        b += _shape(x, y, k)
    return svg(166, 134, b)


def fig_q_graph():
    """문제: 염산 20 mL에 NaOH 수용액을 넣을 때 이온 A, B의 수"""
    g = Graph(262, 172, (0, 17), (0, 3.6), '', '이온 수', L=34, R=12, Tm=22, B=38)
    g.back.append(line(g.X(0), g.Y(3), g.X(15), g.Y(3), GRAY, 1, '4 3'))
    g.back.append(line(g.X(15), g.Y(0), g.X(15), g.Y(3), GRAY, 1, '4 3'))
    g.plot([(0, 2), (10, 0)], INK, 2.4)
    g.plot([(0, 0), (15, 3)], INK, 2.2, '6 4')
    g.note(2.4, 2.0, 'A', 12, INK, 'start', 700)
    g.note(12.2, 2.0, 'B', 12, INK, 'start', 700)
    for x in (5, 10, 15):
        g.xtick(x)
    for v, s in ((1, '<tspan font-style="italic">N</tspan>'), (2, '2<tspan font-style="italic">N</tspan>'),
                 (3, '3<tspan font-style="italic">N</tspan>')):
        g.ytick(v, s)
    return svg(262, 172, g.render() + _xl(g, '넣은 NaOH(aq)의 부피(mL)', 15))


def fig_q_temp():
    """문제: 염산 V mL와 NaOH 수용액 (50 − V) mL를 섞은 뒤의 최고 온도"""
    g = Graph(262, 172, (0, 55), (20, 26.9), '', '최고 온도(°C)', L=34, R=12, Tm=22, B=38)
    g.plot([(0, 20), (20, 26), (50, 20)], GRAY, 1.3, '4 3')
    for x, t in ((10, 23), (20, 26), (30, 24), (40, 22)):
        g.guide(x, t, True, False)
        g.back.append(line(g.X(0), g.Y(t), g.X(x), g.Y(t), GRAY, 1, '4 3'))
        g.front.append(circle(g.X(x), g.Y(t), 4, INK, '#fff', 1.2))
    for x in (10, 20, 30, 40, 50):
        g.xtick(x)
    for t in (22, 23, 24, 26):
        g.ytick(t)
    s = g.render().replace('>0</text>', '></text>')
    s += T(g.X(0) - 7, g.Y(20) + 4, '20', 11, INK, 'end') + _xl(g, '염산의 부피 <tspan font-style="italic">V</tspan>(mL)', 50)
    return svg(262, 172, s)
