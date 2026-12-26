"""통합과학2 Ⅰ-2-02 중화 반응 그림"""
import math
import random

from chem import ACID, BASE, BTB, LITMUS_B, LITMUS_R, METAL, METHYL, NEUT, PHEN, aq, eq, eq_w, water
from draw import GRAY, INK, MUTED, ORANGE, RED, T, Graph, _gid, arrow, chs, circle, ellipse, group, line, path, poly, rect, svg
from geo import clip, conifer, fish, grad, waves
from icons import bulb
from lab import beaker, bubbles, tube

ACID_F, BASE_F = '#fdf0ee', '#eef4fd'


# ── 첫머리 ────────────────────────────────────────────────
def _stomach(x, y, s=1.0):
    d = 'M-16,-50 V-28 C-46,-32 -58,4 -38,28 C-16,52 34,46 48,20 L66,22 V6 L50,2 C42,14 20,20 6,10 C-6,0 6,-14 1,-28 V-50Z'
    g = _gid('st')
    b = f'<clipPath id="{g}"><path d="{d}"/></clipPath>' + path(d, '#f9d3cb', 'none', 0) + f'<g clip-path="url(#{g})">' + rect(-70, 8, 150, 60, '#f3dc7c', 'none', 0, 0) + '</g>' + path(d, 'none', '#b5574a', 2)
    return group(b, x, y, s)


def _tablet(x, y, r=13):
    return ellipse(x, y + 4, r, r * 0.5, '#c9d2df', '#6b7385', 1.1) + rect(x - r, y, 2 * r, 4, '#e3e9f1', 'none', 0, 0) + ellipse(x, y, r, r * 0.5, '#ffffff', '#6b7385', 1.1) + line(x - r * 0.7, y, x + r * 0.7, y, '#b5bfcd', 1)


def _lemon(x, y, r=17):
    """레몬 조각"""
    b = circle(x, y, r, '#f7d43c', '#c79a14', 1.4) + circle(x, y, r * 0.82, '#fdf3b4', 'none', 0)
    for k in range(8):
        P = [(x + q * math.cos(math.radians(45 * k + 10 + d)), y + q * math.sin(math.radians(45 * k + 10 + d))) for q, d in ((2, 0), (r * 0.72, -18), (r * 0.72, 18))]
        b += poly(P, '#f9dc55')
    return b


def fig_open():
    """중화 반응이 숨어 있는 세 가지 일"""
    w, h, gap = 216, 108, 16
    b = clip(0, 0, w, h, rect(0, 0, w, h, '#fdf4f1', 'none', 0, 0) + _stomach(122, 56) + _tablet(42, 34) + _tablet(56, 50) + arrow(74, 38, 97, 28, MUTED, 2, 8))
    x = w + gap
    p = rect(x, 0, w, h, '#f1f6fb', 'none', 0, 0) + ellipse(x + 98, 66, 88, 30, '#ffffff', '#9fb0cc', 1.5) + ellipse(x + 98, 64, 66, 20, '#f4f7fb', '#cfd9e8', 1) + fish(x + 90, 60, 2.0, '#9db7d3', '#4b6a8f')
    p += _lemon(x + 176, 34) + ''.join(path(f'M{u},{v} q-4,7 0,9 q4,-2 0,-9Z', '#f7d43c', '#c79a14', 0.8) for u, v in ((x + 150, 40), (x + 140, 28), (x + 158, 54)))
    b += clip(x, 0, w, h, p)
    x = 2 * (w + gap)
    p = rect(x, 0, w, h, '#eaf5fd', 'none', 0, 0) + rect(x, 58, w, 50, '#a67c55', 'none', 0, 0) + ''.join(path(f'M{x},{v} q27,-7 54,0 t54,0 t54,0 t54,0', 'none', '#7f5b3a', 1.6) for v in (70, 84, 98))
    p += ''.join(path(f'M{u},{v} v-9 M{u},{v - 6} q-8,-1 -9,-9 q8,0 9,9 M{u},{v - 7} q8,-1 9,-9 q-8,0 -9,9', '#6fb865', '#36883f', 1.2) for u, v in ((x + 100, 66), (x + 134, 66), (x + 168, 66), (x + 200, 66)))
    rnd = random.Random(4)
    p += path(f'M{x + 18},22 q18,-7 36,0 l6,36 q-24,8 -48,0Z', '#f3ead6', '#8a7a55', 1.4) + T(x + 36, 46, '석회', 11, '#6b5a34', weight=700)
    p += ''.join(circle(x + 64 + rnd.uniform(0, 140), rnd.uniform(74, 104), rnd.uniform(1, 2.1), '#ffffff', 'none', 0) for _ in range(90))
    b += clip(x, 0, w, h, p)
    for k, (t, u) in enumerate((('제산제', '위산이 지나치게 나와 속이 쓰릴 때 먹는다'), ('레몬즙', '생선에 뿌려 비린내를 줄인다'), ('석회 가루', '산성으로 변한 밭에 뿌린다'))):
        cx = k * (w + gap) + w / 2
        b += T(cx, h + 19, t, 13, INK, weight=700) + T(cx, h + 36, u, 11.5, MUTED)
    return svg(680, h + 42, b)


# ── 1절 산과 염기 ─────────────────────────────────────────
def _ions(cx, top, w, h, level, fill, rows, r=12, dy=None):
    """비커 속 이온. rows = 아래 줄부터 [[이온, …], …]. 'H2O'는 물 분자"""
    g, ly = beaker(cx, top, w, h, level, fill)
    b, y = g, top + h - r - 6
    for row in rows:
        gap = (w - 14) / len(row)
        for k, f in enumerate(row):
            x = cx - w / 2 + 7 + gap * (k + 0.5)
            b += water(x, y, r * 0.86) if f == 'H2O' else aq(x, y, f, r)
        y -= dy or 2 * r + 4
    return b


def fig_ionize():
    """산과 염기의 이온화"""
    b = ''
    for x, bg, ln, c, t, hot, ions, eqs in (
            (0, ACID_F, '#e6b3ab', ACID, '산은 ' + chs('H+', 13) + '을 내놓는다', 'H+', ('H+', 'Cl-'), (('염화 수소', 'HCl -> H+ + Cl-'), ('황산', 'H2SO4 -> 2H+ + SO4^2-'), ('아세트산', 'CH3COOH -> H+ + CH3COO-'))),
            (348, BASE_F, '#afc4ea', BASE, '염기는 ' + chs('OH-', 13) + '을 내놓는다', 'OH-', ('OH-', 'Na+'), (('수산화 나트륨', 'NaOH -> Na+ + OH-'), ('수산화 칼륨', 'KOH -> K+ + OH-'), ('수산화 칼슘', 'Ca(OH)2 -> Ca^2+ + 2OH-')))):
        b += rect(x + 0.7, 0.7, 330.6, 150, bg, ln, 8, 1.3) + T(x + 16, 22, t, 13, c, 'start', 700)
        p, q = ions
        b += _ions(x + 66, 43, 104, 88, 0.84, '#ffffff', [[p, q, p], [q, p, q]], 13, 32) + T(x + 66, 145, '염산' if x == 0 else '수산화 나트륨 수용액', 10.5, INK, weight=700)
        for k, (n, e) in enumerate(eqs):
            y = 44 + 38 * k
            b += T(x + 136, y, n, 10.5, MUTED, 'start') + eq(x + 136, y + 17, e, 13, arrow_w=26, cmap={hot: c})[0]
    return svg(680, 152, b)


def fig_property():
    """산성과 염기성에서 나타나는 공통 성질"""
    b, w, gap = '', 158, 16
    for k, (tag, c, bg, t, u) in enumerate((('산성', ACID, ACID_F, '마그네슘과 반응한다', '수소 기체가 발생한다'), ('산성', ACID, ACID_F, '달걀 껍데기를 녹인다', '이산화 탄소가 발생한다'),
                                            ('염기성', BASE, BASE_F, '단백질을 녹인다', '손에 닿으면 미끈거린다'), ('공통', '#55607a', '#f4f6fa', '전류가 흐른다', '이온이 들어 있기 때문이다'))):
        x = k * (w + gap)
        cx = x + w / 2
        b += rect(x + 0.6, 0.6, w - 1.2, 97, bg, '#ccd5e3', 8, 1.2)
        tw = 12 * len(tag) * 0.9 + 14
        b += rect(x + 8, 8, tw, 18, c, 'none', 4, 0) + T(x + 8 + tw / 2, 21, tag, 11, '#ffffff', weight=700)
        if k == 0:
            g, ly = beaker(cx + 8, 36, 72, 55, 0.76, '#ffffff')
            b += g + rect(cx + 2, 26, 12, 58, METAL['Mg'][0], METAL['Mg'][1], 1, 1.2) + bubbles(cx - 12, ly + 4, 10, 32, 7, 3) + bubbles(cx + 18, ly + 4, 10, 32, 7, 5)
        elif k == 1:
            g, ly = beaker(cx + 8, 36, 72, 55, 0.76, '#ffffff')
            b += g + ellipse(cx + 8, 75, 21, 14, '#e9c3a0', '#a8744a', 1.3) + bubbles(cx - 14, ly + 4, 44, 14, 13, 7)
        elif k == 2:
            b += rect(cx - 30, 50, 60, 34, '#f7dfe9', '#b06f8c', 8, 1.5) + rect(cx - 20, 58, 40, 18, 'none', '#d9a4bb', 5, 1.2) + T(cx, 71, '비누', 11, '#8a4a66', weight=700)
            b += ''.join(circle(cx + u, v, r, '#ffffff', '#8fb6dc', 1) for u, v, r in ((-38, 50, 6), (-44, 64, 4), (36, 46, 7), (44, 60, 5), (30, 88, 4), (-30, 90, 5), (22, 40, 4)))
        else:
            g, ly = beaker(cx + 8, 40, 72, 51, 0.7, '#ffffff')
            b += g + rect(cx - 10, 34, 7, 46, '#8a94a6', INK, 1, 1.1) + rect(cx + 19, 34, 7, 46, '#8a94a6', INK, 1, 1.1)
            b += path(f'M{cx - 6.5},34 V18 H{cx + 1} M{cx + 15},18 H{cx + 22.5} V34', 'none', INK, 1.4) + bulb(cx + 8, 14, 7)
        b += T(cx, 115, t, 12.5, INK, weight=700) + T(cx, 131, u, 11.5, MUTED)
    return svg(680, 135, b)


def _strip(x, y, top, bottom):
    """용액을 묻힌 리트머스 종이"""
    return rect(x - 8, y, 16, 64, top, '#8a94a6', 1.5, 1) + path(f'M{x - 7.4},{y + 34} q3.7,-4 7.4,0 t7.4,0 V{y + 62} q0,1.4 -1.4,1.4 H{x - 6} q-1.4,0 -1.4,-1.4Z', bottom, 'none', 0)


def fig_indicator():
    """지시약의 색 변화"""
    b, w, gap = '', 158, 16
    names = (('리트머스 종이', None, ('푸른색이 붉게', '변화 없음', '붉은색이 푸르게')), ('BTB 용액', BTB, ('노란색', '초록색', '파란색')), ('페놀프탈레인 용액', PHEN, ('무색', '무색', '붉은색')), ('메틸 오렌지 용액', METHYL, ('붉은색', '노란색', '노란색')))
    for k, (t, cols, cn) in enumerate(names):
        x = k * (w + gap)
        b += rect(x + 0.6, 0.6, w - 1.2, 140, '#fbfcfe', '#ccd5e3', 8, 1.2) + T(x + w / 2, 21, t, 12.5, INK, weight=700)
        for i, (u, c) in enumerate(((-50, ACID), (0, NEUT), (50, BASE))):
            cx = x + w / 2 + u
            if cols:
                b += tube(cx, 34, 22, 62, 0.72, cols[i])
            elif i == 1:
                b += _strip(cx - 10, 32, LITMUS_B, LITMUS_B) + _strip(cx + 10, 32, LITMUS_R, LITMUS_R)
            else:
                b += _strip(cx, 32, *((LITMUS_B, LITMUS_R) if i == 0 else (LITMUS_R, LITMUS_B)))
            b += T(cx, 115, ('산성', '중성', '염기성')[i], 11.5, c, weight=700)
            s = cn[i]
            b += T(cx, 131, s, 10.5, MUTED) if cols else T(cx, 131, ('붉어진다', '그대로', '푸르러진다')[i], 10.5, MUTED)
    return svg(680, 142, b)


def fig_cabbage():
    """자주색 양배추즙으로 알아본 생활 속 물질의 액성"""
    items = (('레몬즙', '#e2466a'), ('식초', '#e86f97'), ('탄산음료', '#c778b8'), ('물', '#8d74c4'), ('베이킹 소다', '#5b8fd0'), ('비눗물', '#4fae8f'), ('하수구 세정제', '#d3c94a'))
    d, g = grad([(0, '#f6d3cd'), (0.45, '#dcecd6'), (0.55, '#dcecd6'), (1, '#c9dbf8')], 0, 0, 1, 0)
    b = d + rect(0, 108, 680, 21, g, 'none', 6, 0) + T(76, 123, '산성', 12, ACID, weight=700) + T(340, 123, '중성', 12, NEUT, weight=700) + T(604, 123, '염기성', 12, BASE, weight=700)
    b += arrow(290, 119, 122, 119, ACID, 1.6, 7) + arrow(390, 119, 566, 119, BASE, 1.6, 7)
    for k, (t, c) in enumerate(items):
        cx = 52 + 96 * k
        b += path(f'M{cx - 24},{34} L{cx - 19},{82} q0,4 4,4 H{cx + 15} q4,0 4,-4 L{cx + 24},{34}Z', c, 'none', 0)
        b += path(f'M{cx - 27},{12} L{cx - 19},{82} q0,4 4,4 H{cx + 15} q4,0 4,-4 L{cx + 27},{12}', 'none', '#5b6578', 1.7) + line(cx - 24.5, 34, cx + 24.5, 34, '#ffffff', 1.2)
        b += T(cx, 101, t, 11.5, INK, weight=700)
    return svg(680, 130, b)


def fig_ex_litmus():
    """푸른색 리트머스 종이에서 이온의 이동"""
    b = rect(4, 40, 270, 52, '#eef4fa', '#8fa3bf', 3, 1.3) + rect(28, 48, 222, 36, LITMUS_B, '#5b78ad', 1, 1.1)
    d, g = grad([(0, LITMUS_R), (0.75, LITMUS_R), (1, '#b79fbf')], 0, 0, 1, 0)
    b += d + rect(139, 48.6, 58, 34.8, g, 'none', 0, 0)
    b += rect(136, 34, 6, 62, '#f7f4ec', '#8a7a55', 2.5, 1.1)
    for x, s, c in ((28, '(+)극', RED), (250, '(−)극', BASE)):
        b += rect(x - 9, 36, 18, 14, '#aeb8ca', INK, 2, 1.1) + line(x, 36, x, 20, INK, 1.6) + T(x + (0 if x > 100 else 4), 14, s, 11.5, c, weight=700)
    b += T(139, 14, '묽은 염산을 적신 실', 11, INK) + line(139, 19, 139, 33, GRAY, 1)
    b += T(168, 71, '붉은색', 11, '#7d1f2a', weight=700) + arrow(203, 66, 226, 66, '#ffffff', 2.4, 9)
    b += T(139, 110, '질산 칼륨 수용액을 적신', 11, INK) + T(139, 126, '푸른색 리트머스 종이', 11, INK)
    return svg(278, 132, b)


# ── 2절 중화 반응 ─────────────────────────────────────────
def fig_neutral():
    """중화 반응의 이온 모형"""
    b = _ions(70, 14, 112, 92, 0.8, '#fdf3f0', [['H+', 'Cl-', 'H+'], ['Cl-', 'H+', 'Cl-']], 13, 32) + T(70, 126, '묽은 염산', 12, ACID, weight=700)
    b += T(145, 74, '+', 20, INK, weight=700)
    b += _ions(220, 14, 112, 92, 0.8, '#f1f5fd', [['Na+', 'OH-', 'Na+'], ['OH-', 'Na+', 'OH-']], 13, 32) + T(220, 126, '수산화 나트륨 수용액', 12, BASE, weight=700)
    b += arrow(288, 70, 322, 70, MUTED, 2.6, 11)
    b += _ions(406, 6, 142, 100, 0.94, '#f3f8f1', [['Na+', 'H2O', 'Cl-'], ['Cl-', 'Na+', 'H2O'], ['H2O', 'Cl-', 'Na+']], 13, 29) + T(406, 126, '혼합 용액', 12, NEUT, weight=700)
    x = 494
    b += rect(x, 8, 185, 44, '#fff8ea', '#e6c47e', 8, 1.3) + eq(x + 92 - eq_w('H+ + OH- -> H2O', 16, 32) / 2, 36, 'H+ + OH- -> H2O', 16, arrow_w=32, cmap={'H+': ACID, 'OH-': BASE})[0]
    b += T(x + 4, 76, chs('H+', 12) + '과 ' + chs('OH-', 12) + '은 만나서 물이 된다.', 12, INK, 'start') + T(x + 4, 98, chs('Na+', 12) + '과 ' + chs('Cl-', 12) + '은 반응하지 않고', 12, INK, 'start') + T(x + 4, 115, '이온으로 남는다.', 12, INK, 'start')
    return svg(680, 132, b)


def fig_mix():
    """묽은 염산에 수산화 나트륨 수용액을 조금씩 넣을 때"""
    b = ''
    cx = [186, 324, 462, 600]
    lv = [0.42, 0.57, 0.72, 0.9]
    ions = ([['H+', 'Cl-', 'H+', 'Cl-']], [['H2O', 'Cl-', 'Na+'], ['Cl-', 'H+']], [['H2O', 'Na+', 'Cl-'], ['Cl-', 'H2O', 'Na+']], [['Na+', 'Cl-', 'H2O'], ['H2O', 'OH-', 'Na+'], ['Na+', 'Cl-']])
    for k in range(4):
        col = BTB[0] if k < 2 else BTB[k - 1]
        b += T(cx[k], 14, '(가)(나)(다)(라)'[3 * k:3 * k + 3], 12, INK, weight=700) + _ions(cx[k], 22, 110, 92, lv[k], col, ions[k], 11.5, 27)
        if k < 3:
            b += arrow(cx[k] + 60, 76, cx[k] + 80, 76, MUTED, 2, 8)
    rows = (('넣은 수산화 나트륨 수용액', ('0 mL', '5 mL', '10 mL', '15 mL'), [INK] * 4), ('남아 있는 ' + chs('H+', 11) + '이나 ' + chs('OH-', 11), (chs('H+', 11.5) + ' 2개', chs('H+', 11.5) + ' 1개', '없다', chs('OH-', 11.5) + ' 1개'), [ACID, ACID, NEUT, BASE]),
            ('생긴 물 분자', ('0개', '1개', '2개', '2개'), [INK] * 4), ('용액의 액성과 BTB 색', ('산성(노란색)', '산성(노란색)', '중성(초록색)', '염기성(파란색)'), [ACID, ACID, NEUT, BASE]))
    for r, (t, vals, cs) in enumerate(rows):
        y = 128 + 23 * r
        b += rect(0, y, 680, 23, '#f5f8fd' if r % 2 == 0 else '#ffffff', 'none', 0, 0) + T(4, y + 16, t, 11, INK, 'start', 700)
        b += ''.join(T(cx[k], y + 16, v, 11.5, cs[k], weight=700 if r in (1, 3) else 400) for k, v in enumerate(vals))
    b += line(0, 128, 680, 128, '#b7c4d8', 1.2) + line(0, 220, 680, 220, '#b7c4d8', 1.2)
    b += T(60, 62, '묽은 염산 10 mL에', 11.5, INK) + T(60, 79, 'BTB 용액을 넣었다', 11.5, INK)
    return svg(680, 222, b)


def fig_count():
    """수산화 나트륨 수용액을 넣을 때 이온 수의 변화"""
    col = {'H+': '#c2453a', 'OH-': '#2f5fb8', 'Na+': '#7650a3', 'Cl-': '#43803f'}
    g = Graph(330, 190, (0, 21), (0, 2.25), '넣은 수산화 나트륨 수용액(mL)', '이온 수', L=36, R=34, Tm=20, B=42)
    g.xdrop = 34
    g.plot([(0, 1), (20, 1)], col['Cl-']).plot([(0, 0), (20, 2)], col['Na+']).plot([(0, 1), (10, 0)], col['H+']).plot([(10, 0), (20, 1)], col['OH-'])
    g.guide(10, 1, True, False)
    for x in (5, 10, 15, 20):
        g.xtick(x)
    b = g.render() + T(g.X(20) + 6, g.Y(2) + 5, chs('Na+', 13), 13, col['Na+'], 'start', 700) + T(g.X(20) + 6, g.Y(1) - 2, chs('Cl-', 13), 13, col['Cl-'], 'start', 700)
    b += T(g.X(16.4), g.Y(0.42) + 4, chs('OH-', 13), 13, col['OH-'], weight=700) + T(g.X(3.2), g.Y(0.42) + 4, chs('H+', 13), 13, col['H+'], weight=700) + T(g.X(10), g.Y(1) - 9, '중화점', 11.5, ORANGE, weight=700)
    for k, (f, t, u) in enumerate((('H+', '줄어들다가 중화점에서 0이 된다', '넣어 준 수산화 이온과 만나 물이 되기 때문이다'), ('OH-', '중화점까지 0이고, 그 뒤에 늘어난다', '수소 이온이 없어지면 물이 되지 못하고 남는다'),
                                    ('Na+', '넣은 만큼 계속 늘어난다', '반응하지 않고 용액에 남는다'), ('Cl-', '변하지 않는다', '처음 들어 있던 것이 그대로 남는다'))):
        y = 10 + 43 * k
        b += aq(376, y + 17, f, 14) + T(400, y + 14, t, 12.5, col[f], 'start', 700) + T(400, y + 31, u, 11.5, MUTED, 'start')
    return svg(680, 190, b)


PEAK = ((10, 22.2), (20, 24.4), (30, 26.6), (40, 24.4), (50, 22.2))


def _temp_graph(w, h, plain=False, L=40, names=None):
    g = Graph(w, h, (0, 60), (18, 28.4), '', '최고 온도(°C)', L=L, R=14, Tm=26, B=48)
    g.plot(PEAK[:3], INK if plain else ORANGE, 2.4).plot(PEAK[2:], INK if plain else ORANGE, 2.4)
    for y in (20, 22, 24, 26):
        g.ytick(y)
    b = g.render() + ''.join(circle(g.X(x), g.Y(y), 3.6, INK if plain else '#ffffff', INK if plain else ORANGE, 1.8) for x, y in PEAK)
    return g, b


def fig_temp():
    """부피의 비를 바꾸며 섞을 때 최고 온도"""
    g, b = _temp_graph(372, 212, L=112)
    base = 212 - 48
    b += line(g.X(30), g.Y(26.6) + 5, g.X(30), base, GRAY, 1, '4 3')
    b += T(g.X(0) - 8, base + 17, '묽은 염산(mL)', 11, ACID, 'end') + T(g.X(0) - 8, base + 33, '수산화 나트륨(mL)', 11, BASE, 'end')
    for x, _ in PEAK:
        b += line(g.X(x), base - 3, g.X(x), base + 3, INK, 1.2) + T(g.X(x), base + 17, x, 11.5, ACID, weight=700) + T(g.X(x), base + 33, 60 - x, 11.5, BASE, weight=700)
    b += T(g.X(30), g.Y(26.6) - 10, '중화점', 12, ORANGE, weight=700)
    x0 = 396
    for k, (c, t1, t2, ln, tc) in enumerate(((BTB[2], '왼쪽: ' + chs('OH-', 12) + '이 남는다', '염기성, BTB 용액은 파란색', '#7f9ed4', BASE), (BTB[1], '가운데: 모두 반응한다', '중성, BTB 용액은 초록색', '#7fae72', NEUT), (BTB[0], '오른쪽: ' + chs('H+', 12) + '이 남는다', '산성, BTB 용액은 노란색', '#cbb04a', ACID))):
        y = 14 + 58 * k
        b += rect(x0, y, 284, 50, '#ffffff', ln, 8, 1.3) + tube(x0 + 22, y + 6, 18, 38, 0.7, c) + T(x0 + 44, y + 21, t1, 12, tc, 'start', 700) + T(x0 + 44, y + 39, t2, 11.5, INK, 'start')
    b += T(x0 + 142, 204, '섞기 전 두 용액의 온도는 20 °C로 같다.', 11, MUTED)
    return svg(680, 212, b)


def fig_ex_model():
    """이온 모형으로 액성 알아보기"""
    b = _ions(46, 24, 76, 84, 0.8, '#fdf3f0', [['H+', 'Cl-', 'H+'], ['Cl-', 'H+', 'Cl-']], 10, 27) + T(46, 14, '(가)', 12, INK, weight=700) + T(46, 124, '묽은 염산', 11, INK)
    b += T(94, 74, '+', 17, INK, weight=700)
    b += _ions(144, 24, 78, 84, 0.8, '#f1f5fd', [['Na+', 'OH-'], ['OH-', 'Na+']], 10, 27) + T(144, 14, '(나)', 12, INK, weight=700) + T(144, 124, '수산화 나트륨', 11, INK) + T(144, 138, '수용액', 11, INK)
    b += arrow(190, 68, 206, 68, INK, 1.8, 7)
    g, ly = beaker(242, 24, 64, 84, 0.86, '#f7f8fa')
    b += g + T(242, 78, '?', 24, INK, weight=700) + T(242, 14, '(다)', 12, INK, weight=700) + T(242, 124, '혼합 용액', 11, INK)
    return svg(278, 142, b)


# ── 3절 생활 속의 중화 반응 ───────────────────────────────
def _brush(x, y):
    b = rect(-50, -5, 72, 9, '#7fb2e8', '#3d74c0', 4, 1.3) + rect(18, -8, 28, 14, '#ffffff', '#6b7385', 2, 1.3) + ''.join(line(u, -8, u, -18, '#6fa8dc', 2.6) for u in range(21, 45, 4))
    b += path('M17,-19 q6,-9 13,-3 q8,-8 16,2 q-3,5 -14,4 q-10,3 -15,-3Z', '#ffffff', '#9fb0cc', 1.2)
    return group(b, x, y, 1, -12) + path(f'M{x - 40},{y + 22} h50 l8,-4 v18 l-8,-4 h-50Z', '#e9f2fc', '#5b7fae', 1.3) + rect(x + 18, y + 20, 9, 12, '#5b7fae', '#33507a', 1.5, 1.1) + T(x - 16, y + 31, '치약', 10.5, '#33507a', weight=700)


def _kimchi(x, y):
    b = path('M-38,-12 C-36,26 -24,30 0,30 C24,30 36,26 38,-12Z', '#e9eef5', '#5b6578', 1.6) + ellipse(0, -12, 38, 11, '#f4f7fb', '#5b6578', 1.6)
    b += path('M-30,-13 q8,-12 20,-6 q8,-10 20,-2 q14,-4 18,8 q-10,8 -30,8 q-20,0 -28,-8Z', '#d9553c', '#8f2d1c', 1.2)
    b += ''.join(path(f'M{u},{v} q6,-6 13,-1', 'none', '#f6d9b0', 2.6) for u, v in ((-22, -13), (-6, -16), (8, -12))) + ''.join(circle(u, v, 1.3, '#7d1f14', 'none', 0) for u, v in ((-14, -9), (2, -10), (18, -13), (-2, -19)))
    return group(b, x, y + 4)


def _plant(x, y):
    b = rect(-46, 4, 46, 30, '#c9ced8', '#5b6578', 1, 1.3) + rect(-40, 11, 10, 9, '#f4f6fa', '#5b6578', 1, 1) + rect(-24, 11, 10, 9, '#f4f6fa', '#5b6578', 1, 1)
    b += path('M12,34 L16,-22 H28 L32,34Z', '#b9a99c', '#5f4c40', 1.4) + ''.join(ellipse(u, v, r, r * 0.72, '#eef2f7', '#a9b6c8', 1) for u, v, r in ((26, -30, 8), (38, -36, 10), (54, -36, 9)))
    b += line(0, 20, 13, 20, '#5b6578', 4) + rect(-2, 12, 12, 16, '#f3ead6', '#8a7a55', 1.5, 1.1)
    return group(b, x - 4, y)


def _lake(x, y):
    b = path('M-79,6 q20,-12 40,-6 q30,-10 60,0 q30,-6 58,4 V42 H-79Z', '#a9d3f5', '#5b8fc0', 1.3) + ''.join(waves(x1, x2, v, '#5b8fc0', 1.2) for x1, x2, v in ((-60, -20, 20), (6, 48, 26), (-40, 4, 33)))
    b += path('M-20,12 h44 l-7,10 h-30Z', '#8b5e3c', '#4d3220', 1.3) + rect(-2, 0, 14, 12, '#f3ead6', '#8a7a55', 1.5, 1.1)
    rnd = random.Random(9)
    b += ''.join(circle(24 + rnd.uniform(0, 30), rnd.uniform(-2, 16), rnd.uniform(1, 1.9), '#ffffff', '#c3ccd9', 0.5) for _ in range(26))
    return group(conifer(-60, 0, 26) + conifer(-44, -4, 22) + conifer(56, -2, 24) + b, x, y)


def fig_life():
    """생활 속에서 중화 반응을 이용하는 예"""
    b, w, gap = '', 158, 16
    for k, (f, t, u, v) in enumerate(((_brush, '치약', '입속 세균이 만든 산을', '염기성 성분이 중화한다'), (_kimchi, '신 김치', '베이킹 소다를 조금 넣으면', '신맛이 줄어든다'),
                                      (_plant, '배기가스 처리', '산성 기체인 이산화 황을', '석회 가루로 없앤다'), (_lake, '산성화된 호수', '석회 가루를 뿌려', '물고기가 살 수 있게 한다'))):
        x = k * (w + gap)
        b += clip(x + 0.6, 0.6, w - 1.2, 88, rect(x, 0, w, 90, ('#f3f7fd', '#fdf5ef', '#f4f6fa', '#eef7fd')[k], 'none', 0, 0) + f(x + w / 2, 46), 8, '#ccd5e3')
        b += T(x + w / 2, 107, t, 12.5, INK, weight=700) + T(x + w / 2, 124, u, 11.5, MUTED) + T(x + w / 2, 139, v, 11.5, MUTED)
    return svg(680, 144, b)


# ── 마무리 문제 ───────────────────────────────────────────
def _plain_ions(cx, top, w, h, level, rows, r=10.5, dy=25):
    g, ly = beaker(cx, top, w, h, level, '#f4f7fb')
    b, y = g, top + h - r - 5
    for row in rows:
        gap = (w - 8) / len(row)
        for k, f in enumerate(row):
            b += aq(cx - w / 2 + 4 + gap * (k + 0.5), y, f, r, plain=True)
        y -= dy
    return b


def fig_q_table():
    """세 용액의 성질"""
    rows = (('용액', 'BTB 용액의 색', '마그네슘을 넣으면'), ('A', '노란색', '기체가 발생한다'), ('B', '파란색', '변화가 없다'), ('C', '초록색', '변화가 없다'))
    b = rect(0.6, 0.6, 274.8, 30, '#eaeef6', 'none', 0, 0) + ''.join(line(0, y, 276, y, '#b7c4d8', 1.1) for y in (0.6, 30, 60, 90, 119.4)) + ''.join(line(x, 0, x, 120, '#b7c4d8', 1.1) for x in (0.6, 52, 154, 275.4))
    return svg(276, 120, b + ''.join(T(x, 30 * k + 20, t, 12, INK, weight=700 if k == 0 or i == 0 else 400) for k, row in enumerate(rows) for i, (x, t) in enumerate(zip((26, 103, 215), row))))


def fig_q_model():
    """묽은 염산에 수산화 나트륨 수용액을 넣을 때의 이온"""
    b = ''
    for k, (cx, lv, rows) in enumerate(((42, 0.62, [['H+', 'Cl-', 'H+'], ['Cl-', 'H+', 'Cl-']]), (138, 0.74, [['Na+', 'Cl-', 'Na+'], ['Cl-', 'H+', 'Cl-']]), (234, 0.92, [['Na+', 'Cl-', 'Na+'], ['Cl-', 'OH-', 'Na+'], ['Na+', 'Cl-']]))):
        b += T(cx, 13, '(가)(나)(다)'[3 * k:3 * k + 3], 12, INK, weight=700) + _plain_ions(cx, 22, 78, 88, lv, rows)
        if k < 2:
            b += arrow(cx + 42, 66, cx + 54, 66, INK, 1.6, 6)
    return svg(276, 116, b)


def fig_q_temp():
    """혼합 용액의 최고 온도"""
    g, b = _temp_graph(276, 176, True, 40)
    base = 176 - 48
    b += T(4, base + 17, 'HCl', 10.5, INK, 'start') + T(4, base + 33, 'NaOH', 10.5, INK, 'start')
    for x, _ in PEAK:
        b += line(g.X(x), base - 3, g.X(x), base + 3, INK, 1.2) + T(g.X(x), base + 17, x, 11, INK) + T(g.X(x), base + 33, 60 - x, 11, INK)
    b += T(g.X(60) + 8, base + 17, '(mL)', 10, INK, 'end') + T(g.X(60) + 8, base + 33, '(mL)', 10, INK, 'end')
    b += T(g.X(20) - 9, g.Y(24.4) - 6, '(가)', 11.5, INK, weight=700) + T(g.X(30), g.Y(26.6) - 9, '(나)', 11.5, INK, weight=700) + T(g.X(40) + 11, g.Y(24.4) - 6, '(다)', 11.5, INK, weight=700)
    return svg(276, 178, b)


def fig_q_count():
    """넣은 수산화 나트륨 수용액의 부피에 따른 이온 수"""
    g = Graph(276, 176, (0, 32), (0, 6.4), '넣은 수용액의 부피(mL)', '이온 수', L=30, R=16, Tm=22, B=42)
    g.xdrop = 34
    g.plot([(0, 4), (20, 0)], INK, 2.4).plot([(0, 4), (30, 4)], '#8a94a6', 2.4).plot([(0, 0), (30, 6)], INK, 2.2, '7 4').plot([(20, 0), (30, 2)], INK, 2.2, '2 3')
    for x in (10, 20, 30):
        g.xtick(x)
    g.ytick(4, 'N')
    b = g.render()
    b += T(g.X(15.6), g.Y(1.6) + 4, 'A', 13, INK, weight=700)
    b += T(g.X(12), g.Y(4) - 7, 'B', 13, '#5b6578', weight=700) + T(g.X(26), g.Y(5.2) - 9, 'C', 13, INK, weight=700) + T(g.X(27) + 4, g.Y(1.4) + 14, 'D', 13, INK, weight=700)
    return svg(276, 178, b)
