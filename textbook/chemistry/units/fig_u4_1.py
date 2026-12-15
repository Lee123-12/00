"""Ⅳ-1 물의 자동 이온화와 pH: 그림

색 약속(대단원 Ⅳ에서 계속 쓴다): 하이드로늄 이온(H3O+) = 빨강, 수산화 이온(OH-) = 파랑,
반응에 참여하지 않는 다른 이온(Cl-, Na+ 등) = 회색, 이온화하지 않은 분자 = 흰 타원, 물·수용액 = 연파랑(Ⅱ-1과 같다).
pH 띠는 만능 지시약의 색(산성 빨강 → 중성 초록 → 염기성 남보라)으로 칠한다.
가역 반응 화살표는 대단원 Ⅲ과 같이 정반응 초록, 역반응 보라.
"""
import math

from draw import *  # noqa: F401,F403
from draw import _gid
from units.fig_u2_1 import WATER, WATER_D
from units.fig_u3_1 import GLASS, eqline, eqarrow, _dropper

H3O_C, H3O_F = '#c63d3d', '#f9d3d3'      # 하이드로늄 이온
OH_C, OH_F = '#3d63b8', '#d3e0f8'        # 수산화 이온
SPEC_C, SPEC_F = '#7d8698', '#eceff3'    # 다른 이온
MOL_C, MOL_F = '#9a8a5a', '#fffaf0'      # 이온화하지 않은 분자
# 만능 지시약 색 (pH 0 ~ 14)
PH = ['#c0392b', '#d4472d', '#e25f2e', '#ec7f30', '#f2a334', '#f0c63c', '#c8d044', '#7fbf4d',
      '#3fae6c', '#26a08e', '#2b86b2', '#3866b6', '#4a4fae', '#5c3ea3', '#6a2f93']


def ph_col(p):
    """pH p(소수 가능)의 만능 지시약 색"""
    p = min(max(p, 0), 14)
    k = min(int(p), 13)
    return mix(PH[k], PH[k + 1], p - k)


def H3O(size=11):
    return chs('H3O+', size)


def OH(size=11):
    return chs('OH-', size)


def ion_c(x, y, f, kind, r=14, size=9.5):
    """이온 아이콘: 원 안에 화학식. kind = 'h'(H3O+), 'oh'(OH-), 's'(다른 이온)"""
    col, fill = {'h': (H3O_C, H3O_F), 'oh': (OH_C, OH_F), 's': (SPEC_C, SPEC_F)}[kind]
    return circle(x, y, r, fill, col, 1.4) + T(x, y + size * 0.36, chs(f, size), size, col, weight=700)


def pill(x, y, f, ion_=False, w=62, size=9):
    """긴 화학식을 넣는 타원: 이온화하지 않은 분자(흰색) 또는 다른 이온(회색)"""
    col, fill = (SPEC_C, SPEC_F) if ion_ else (MOL_C, MOL_F)
    return rect(x - w / 2, y - 10, w, 20, fill, col, 10, 1.3) + T(x, y + size * 0.36, chs(f, size), size, col, weight=700)


def _beaker(cx, top, w=168, h=128, level=0.82, liquid=WATER):
    """비커와 수용액. 액체 윗면의 높이를 돌려준다."""
    l, r = cx - w / 2, cx + w / 2
    bot = top + h
    ys = bot - h * level
    b = (f'<path d="M{l + 1.5},{ys:.1f} V{bot - 6} Q{l + 1.5},{bot - 1.5} {l + 7},{bot - 1.5} H{r - 7} '
         f'Q{r - 1.5},{bot - 1.5} {r - 1.5},{bot - 6} V{ys:.1f} Z" fill="{liquid}"/>'
         + line(l + 1.5, ys, r - 1.5, ys, WATER_D, 1))
    b += (f'<path d="M{l - 7},{top} Q{l},{top} {l},{top + 7} V{bot - 6} Q{l},{bot} {l + 6},{bot} H{r - 6} '
          f'Q{r},{bot} {r},{bot - 6} V{top}" fill="none" stroke="{GLASS}" stroke-width="1.8"/>')
    return b, ys


def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 10, 148, 56, '#fff', color, 9, 2)
                + T(x + 74, 34, title, 12.5, color, weight=700) + T(x + 74, 53, subt, 10, MUTED))
    b = node_(2, '① 물의 자동 이온화', chs('H2O', 10) + '끼리 ' + chs('H+', 10) + '을 주고받는다', BLUE)
    b += node_(168, '② 물의 이온화 상수', sb('K', 'w') + ' = [' + H3O(10) + '][' + OH(10) + ']', GREEN)
    b += node_(334, '③ 수용액의 액성', '[' + H3O(10) + ']와 [' + OH(10) + '] 비교', ORANGE)
    b += node_(500, '④ pH', 'pH = −log[' + H3O(10) + ']', PURPLE)
    for x in (150, 316, 482):
        b += arrow(x + 1, 38, x + 17, 38, MUTED, 1.6, 6)
    b += line(4, 76, 646, 76, INK, 1.2)
    b += T(325, 93, '모든 수용액에는 ' + H3O(10.5) + '과 ' + OH(10.5) + '이 함께 있고, 두 농도의 곱은 온도가 같으면 일정하다',
           10.5, INK, weight=700)
    return svg(650, 100, b)


# ── 1. 산과 염기 ─────────────────────────────────────────
def fig_ions():
    """강산·약산·강염기 수용액 속 입자 (물 분자는 그리지 않는다)"""
    b = ''
    alt = [(-57, 76), (-19, 92), (19, 74), (57, 90), (-57, 124), (-19, 138), (19, 122), (57, 138)]
    for k, (cx, name, kind, note) in enumerate(((110, '(가) 염산', '강산', '모두 이온화한다'),
                                                 (325, '(나) 아세트산 수용액', '약산', '일부만 이온화한다'),
                                                 (540, '(다) 수산화 나트륨 수용액', '강염기', '모두 이온화한다'))):
        bk, ys = _beaker(cx, 30)
        b += bk
        if k == 0:
            for j, (dx, y) in enumerate(alt):
                b += ion_c(cx + dx, y, 'H3O+', 'h') if j % 2 == 0 else ion_c(cx + dx, y, 'Cl-', 's', 12)
        elif k == 1:
            b += pill(cx - 38, 74, 'CH3COOH') + ion_c(cx + 46, 72, 'H3O+', 'h')
            b += pill(cx + 28, 104, 'CH3COOH') + pill(cx - 36, 104 + 2, 'CH3COOH', w=60)
            b += pill(cx - 38, 138, 'CH3COOH') + pill(cx + 34, 140, 'CH3COO-', True)
        else:
            for j, (dx, y) in enumerate(alt):
                b += ion_c(cx + dx, y, 'OH-', 'oh') if j % 2 else ion_c(cx + dx, y, 'Na+', 's', 12)
        b += T(cx, 180, name, 11.5, INK, weight=700)
        b += T(cx, 196, kind + ': ' + note, 10.5, MUTED)
    lg = 214
    b += ion_c(118, lg, 'H3O+', 'h', 11, 7.5) + T(134, lg + 4, '하이드로늄 이온', 10, INK, 'start')
    b += ion_c(250, lg, 'OH-', 'oh', 11, 7.5) + T(266, lg + 4, '수산화 이온', 10, INK, 'start')
    b += circle(368, lg, 9, SPEC_F, SPEC_C, 1.3) + T(382, lg + 4, '다른 이온', 10, INK, 'start')
    b += rect(450, lg - 8, 26, 16, MOL_F, MOL_C, 8, 1.2) + T(482, lg + 4, '이온화하지 않은 분자', 10, INK, 'start')
    return svg(640, 226, b)


# ── 2. 물의 자동 이온화 ──────────────────────────────────
def _water(cx, cy, s, rot=0.0):
    """물 분자(채움 모형). rot = 시계 반대 방향으로 돌린 각(도)"""
    h = math.radians(104.5 / 2)
    pts = [(-math.sin(h), -math.cos(h)), (math.sin(h), -math.cos(h))]
    a = math.radians(rot)
    rp = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    atoms = [('O', (0, 0, 0), round(0.57 * s, 1))] + [('H', (x, y, 0), round(0.44 * s, 1)) for x, y in rp]
    return mol(atoms, [], cx, cy, s, 0, 0, 2, True)


def _h3o(cx, cy, s):
    pts = shape_atoms('pyramid', 90)
    atoms = [('O', pts[0], round(0.57 * s, 1))] + [('H', p, round(0.44 * s, 1)) for p in pts[1:]]
    return mol(atoms, [], cx, cy, s, 0, 18, 2, True)


def _oh(cx, cy, s):
    atoms = [('O', (-0.45, 0, 0), round(0.57 * s, 1)), ('H', (0.5, -0.12, 0), round(0.44 * s, 1))]
    return mol(atoms, [], cx, cy, s, 0, 0, 2, True)


def fig_autoion():
    """물 분자 사이에서 H+이 옮겨 가 H3O+과 OH-이 생긴다 (가역 반응)"""
    s = 13
    left = eq_t('H2O', 'l', s) + ' + ' + eq_t('H2O', 'l', s)
    right = eq_t('H3O+', 'aq', s) + ' + ' + eq_t('OH-', 'aq', s)
    b = eqline(322, 22, left, right, s, 40)
    # 왼쪽: 물 분자 두 개 (오른쪽 분자의 H 하나가 왼쪽 분자의 O 쪽을 향한다)
    b += _water(96, 104, 30)
    b += _water(212, 100, 30, -37.75)
    b += f'<path d="M178,82 Q150,46 116,78" fill="none" stroke="{ORANGE}" stroke-width="2.2"/>'
    b += poly([(112, 84), (112.5, 72.5), (121.5, 79)], ORANGE)
    b += T(148, 52, chs('H+', 11) + '이 옮겨 간다', 10.5, ORANGE, weight=700)
    b += T(96, 160, '물 분자', 11, INK) + T(212, 160, '물 분자', 11, INK)
    b += eqarrow(296, 104, 52, 4, 9)
    b += T(322, 86, '정반응', 10, GREEN, weight=700) + T(322, 128, '역반응', 10, PURPLE, weight=700)
    # 오른쪽: 하이드로늄 이온과 수산화 이온
    b += circle(430, 104, 38, H3O_F, H3O_C, 1.4, '4 3') + _h3o(430, 108, 30)
    b += T(462, 76, '+', 20, H3O_C, weight=700)
    b += circle(556, 104, 32, OH_F, OH_C, 1.4, '4 3') + _oh(556, 104, 30)
    b += T(584, 80, '−', 20, OH_C, weight=700)
    b += T(430, 160, '하이드로늄 이온 ' + H3O(11), 11, H3O_C, weight=700)
    b += T(556, 160, '수산화 이온 ' + OH(11), 11, OH_C, weight=700)
    return svg(640, 168, b)


# ── 3. 물의 이온화 상수 ──────────────────────────────────
def _exp10(e, size=10.5):
    """10^e 글자"""
    e = str(e).replace('-', '−')
    return f'10<tspan dy="-{size * 0.4:.1f}" font-size="{size * 0.72:.1f}">{e}</tspan><tspan dy="{size * 0.4:.1f}">​</tspan>'


def fig_kw_bars():
    """산성·중성·염기성 수용액의 [H3O+]와 [OH-] (로그 눈금: 한 칸 = 10배). 두 지수의 합은 늘 14"""
    base, u = 192, 10.6          # 10^-14 의 높이, 한 칸(10배)의 높이
    ax = 62
    b = ''
    for e in range(0, 15):
        y = base - (14 - e) * u
        b += line(ax - 4, y, ax, y, INK, 1)
        if e % 2 == 0:
            b += T(ax - 7, y + 4, _exp10(-e, 10), 10, MUTED, 'end')
            b += line(ax, y, 626, y, '#eceef3', 1)
    b += arrow(ax, base + 2, ax, base - 14 * u - 14, INK, 1.2, 8)
    b += T(ax + 6, base - 14 * u - 6, '몰 농도(M) · 눈금 한 칸 = 10배', 10.5, INK, 'start')
    panels = ((180, '(가) 0.1 M 염산', -1, -13, '산성: [' + H3O(10.5) + '] > [' + OH(10.5) + ']', H3O_C),
              (366, '(나) 순수한 물', -7, -7, '중성: [' + H3O(10.5) + '] = [' + OH(10.5) + ']', INK),
              (552, '(다) 0.01 M 수산화 나트륨 수용액', -12, -2, '염기성: [' + H3O(10.5) + '] < [' + OH(10.5) + ']', OH_C))
    for cx, name, eh, eo, verdict, vc in panels:
        for dx, e, col, fill, lab in ((-26, eh, H3O_C, '#eea3a3', H3O(10)), (26, eo, OH_C, '#a9c0ee', OH(10))):
            top = base - (14 + e) * u
            b += rect(cx + dx - 17, round(top, 1), 34, round(base - top, 1), fill, col, 2, 1.3)
            b += T(cx + dx, top - 5, '1×' + _exp10(e, 10), 10, col, weight=700)
            b += T(cx + dx, base + 14, lab, 10, col, weight=700)
        b += T(cx, base + 32, name, 11, INK, weight=700)
        b += T(cx, base + 48, verdict, 10.5, vc, weight=700)
    b += line(ax, base, 626, base, INK, 1.2)
    return svg(640, 246, b)


def fig_kw_temp():
    """온도에 따른 물의 이온화 상수 (온도가 높을수록 크다)"""
    def kw(t):
        d = t - 25
        return 1.008 * math.exp(0.0777 * d - 0.0003795 * d * d)
    g = Graph(330, 196, (0, 64), (0, 10.4), '온도(°C)', sb('K', 'w') + ' (×' + _exp10(-14, 11.5) + ')',
              L=34, R=12, Tm=24, B=26)
    g.plot([(t, kw(t)) for t in [k * 0.5 for k in range(0, 125)]], GREEN, 2.4)
    for t, v in ((25, 1.0), (50, 5.5)):
        g.guide(t, v)
        g.front.append(circle(g.X(t), g.Y(v), 3.6, GREEN, '#fff', 1.2))
    g.note(3, 8.2, '온도가 높을수록', 10.5, GREEN, 'start', 700)
    g.note(3, 7.0, sb('K', 'w') + '가 커진다', 10.5, GREEN, 'start', 700)
    for t in (25, 50):
        g.xtick(t)
    g.ytick(1.0, '1.0').ytick(5.5, '5.5')
    return svg(330, 196, g.render())


# ── 4. pH ───────────────────────────────────────────────
def _ph_bar(x0, y0, w, h, uid):
    stops = ''.join(f'<stop offset="{k / 14:.4f}" stop-color="{c}"/>' for k, c in enumerate(PH))
    return (f'<defs><linearGradient id="{uid}" x1="0" y1="0" x2="1" y2="0">{stops}</linearGradient></defs>'
            + rect(x0, y0, w, h, f'url(#{uid})', '#5b6578', 3, 1))


def fig_ph_scale():
    """pH 띠와 생활 속 물질 (값은 대략의 값)"""
    x0, ux, yb, hb = 80, 38, 84, 24

    def X(p):
        return x0 + ux * p
    b = _ph_bar(x0, yb, 14 * ux, hb, _gid('pg'))
    for p in range(15):
        b += line(X(p), yb + hb, X(p), yb + hb + 4, INK, 1) + T(X(p), yb + hb + 16, str(p), 10.5, INK, weight=700)
        if p % 2 == 0:
            b += T(X(p), yb - 8, _exp10(-p, 10), 10, MUTED)
    b += T(x0 - 16, yb - 8, '[' + H3O(10) + '](M)', 10, MUTED, 'end')
    b += T(x0 - 16, yb + hb + 16, 'pH', 10.5, INK, 'end', 700)
    b += arrow(X(6.6), 34, X(0.2), 34, H3O_C, 2.2, 9) + T(X(3.4), 26, '산성이 강해진다', 10.5, H3O_C, weight=700)
    b += arrow(X(7.4), 34, X(13.8), 34, OH_C, 2.2, 9) + T(X(10.6), 26, '염기성이 강해진다', 10.5, OH_C, weight=700)
    b += T(X(7), 38, '중성', 10.5, GREEN, weight=700)
    items = ((1.5, '위액', 0), (3.0, '식초', 0), (5.0, '커피', 0), (6.5, '우유', 0), (8.1, '바닷물', 0),
             (10.0, '비눗물', 0), (13.5, '하수구 세정제', 0),
             (2.3, '레몬즙', 1), (5.6, '빗물', 1), (7.4, '혈액', 1, 6), (11.5, '암모니아수', 1),
             (7.0, '순수한 물(25 °C)', 2))
    for p, name, row, *dx in items:
        y = 154 + row * 22
        b += line(X(p), yb + hb + 25, X(p), y - 12, '#aab2c0', 1)
        b += circle(X(p), yb + hb + 25, 2.2, INK, INK, 0.5)
        b += T(X(p) + (dx[0] if dx else 0), y, name, 10.5, INK)
    return svg(640, 206, b)


def fig_indicators():
    """지시약의 색 변화 범위 (pH)"""
    x0, ux = 120, 34

    def X(p):
        return x0 + ux * p
    rows = (('리트머스', [(0, 4.5, '#d9534f', '붉은색'), (4.5, 8.3, '#8e5aa8', ''), (8.3, 14, '#4a6fc1', '푸른색')]),
            ('메틸 오렌지', [(0, 3.1, '#e04b3a', '붉은색'), (3.1, 4.4, '#f08c32', ''), (4.4, 14, '#f3cf45', '노란색')]),
            ('BTB', [(0, 6.0, '#f1d348', '노란색'), (6.0, 7.6, '#5fb35a', '초록색'), (7.6, 14, '#3c6fc4', '파란색')]),
            ('페놀프탈레인', [(0, 8.2, '#ffffff', '무색'), (8.2, 10.0, '#f4a3c8', ''), (10.0, 14, '#d8317f', '붉은색')]))
    b = ''
    for k, (name, segs) in enumerate(rows):
        y = 10 + k * 30
        b += T(x0 - 8, y + 15, name, 11, INK, 'end', 700)
        for a, c, col, lab in segs:
            b += rect(round(X(a), 1), y, round(X(c) - X(a), 1), 20, col, 'none', 0, 0)
            if lab:
                light = col in ('#ffffff', '#f3cf45', '#f1d348')
                b += T((X(a) + X(c)) / 2, y + 14, lab, 10.5, INK if light else '#fff', weight=700)
        b += rect(X(0), y, 14 * ux, 20, 'none', '#7d8698', 2, 1)
    yt = 10 + 4 * 30
    for p in range(15):
        b += line(X(p), yt - 6, X(p), yt - 2, INK, 1) + T(X(p), yt + 10, str(p), 10, INK)
    b += T(x0 - 8, yt + 10, 'pH', 10.5, INK, 'end', 700)
    return svg(640, 146, b)


def fig_dilution():
    """0.1 M 염산과 0.1 M 수산화 나트륨 수용액을 10배씩 묽힐 때 pH (25 °C)"""
    def ph_acid(n):
        c = 10 ** -(n + 1)
        h = c / 2 + math.sqrt(c * c / 4 + 1e-14)
        return -math.log10(h)
    g = Graph(330, 214, (0, 8.6), (0, 14.6), '', 'pH', L=30, R=12, Tm=24, B=36)
    g.back.append(line(g.X(0), g.Y(7), g.X(8.6), g.Y(7), GRAY, 1.1, '5 4'))
    acid = [(n, ph_acid(n)) for n in range(9)]
    base = [(n, 14 - v) for n, v in acid]
    for pts, col in ((acid, H3O_C), (base, OH_C)):
        g.plot(pts, col, 2.2)
        for x, y in pts:
            g.front.append(circle(g.X(x), g.Y(y), 3.2, col, '#fff', 1))
    for n in range(2, 9, 2):
        g.xtick(n, str(n))
    for v in (1, 7, 13):
        g.ytick(v, str(v))
    g.note(2.3, 2.1, '염산', 10.5, H3O_C, 'start', 700)
    g.note(2.3, 12.3, '수산화 나트륨 수용액', 10.5, OH_C, 'start', 700)
    g.note(8.5, 4.3, '7에 가까워질 뿐 넘지 않는다', 10, MUTED, 'end', 700)
    g.front.append(T(g.X(4.3), g.Y(0) + 30, '10배씩 묽힌 횟수', 11, INK))
    return svg(330, 214, g.render())


def fig_dilute_steps():
    """탐구: 앞 비커의 용액 10 mL를 증류수 90 mL에 넣어 10배로 묽힌다"""
    b = T(150, 16, '앞 비커의 용액 10 mL를 증류수 90 mL에', 10, INK, weight=700)
    b += T(150, 31, '넣어 섞는다 (10배로 묽어진다)', 10, INK, weight=700)
    labels = ('0.1 M', '0.01 M', '0.001 M', '0.0001 M')
    for k, lab in enumerate(labels):
        cx = 36 + k * 76
        bk, ys = _beaker(cx, 66, 50, 58, 0.62)
        b += bk
        b += T(cx, 140, lab, 10, INK, weight=700)
        b += T(cx, 155, '(' + 'ABCD'[k] + ')', 10, MUTED)
        if k < 3:
            x1, x2 = cx + 8, cx + 68
            b += f'<path d="M{x1},{ys - 4:.1f} Q{(x1 + x2) / 2},{ys - 40:.1f} {x2 - 3},{ys - 8:.1f}" fill="none" stroke="{MUTED}" stroke-width="1.4"/>'
            b += poly([(x2, ys - 4), (x2 - 9, ys - 9), (x2 - 2, ys - 14)], MUTED)
            b += T((x1 + x2) / 2, ys - 26, '10 mL', 9.5, MUTED, weight=700)
    b += T(150, 174, '염산과 수산화 나트륨 수용액으로 각각 한다', 10, MUTED)
    return svg(300, 182, b)


# ── 문제 그림 ────────────────────────────────────────────
def fig_q_scale():
    """문제: 수용액 A~C의 pH (색 없이)"""
    x0, ux, yb = 20, 18.6, 44

    def X(p):
        return x0 + ux * p
    b = rect(X(0), yb, 14 * ux, 12, '#f3f4f7', '#7d8698', 2, 1)
    for p in range(15):
        b += line(X(p), yb + 12, X(p), yb + 16, INK, 1)
        b += T(X(p), yb + 28, str(p), 9.5, INK)
    b += T(X(14) + 4, yb + 9, '', 10, INK)
    for p, lab in ((2, 'A'), (6, 'B'), (11, 'C')):
        b += poly([(X(p), yb - 2), (X(p) - 6, yb - 12), (X(p) + 6, yb - 12)], INK)
        b += T(X(p), yb - 18, lab, 12, INK, weight=700)
    b += T(X(7), yb + 44, 'pH (25 °C)', 10, MUTED)
    return svg(300, 96, b)


def fig_q_dilute():
    """문제: pH 2인 염산 10 mL에 물을 넣어 100 mL, 1 L로 묽힌다"""
    b = ''
    for k, (cx, w, h, lab, vol) in enumerate(((40, 40, 46, '(가)', '10 mL'), (140, 56, 64, '(나)', '100 mL'),
                                              (250, 84, 84, '(다)', '1 L'))):
        bk, ys = _beaker(cx, 100 - h, w, h, 0.62)
        b += bk
        b += T(cx, 118, lab, 11, INK, weight=700) + T(cx, 133, vol, 10, INK)
        if k < 2:
            x1 = cx + w / 2 + 8
            b += arrow(x1, 74, x1 + (34 if k == 0 else 30), 74, MUTED, 1.4, 6)
            b += T(x1 + 16, 66, '물', 9.5, MUTED)
    b += T(40, 40, 'pH 2', 10, INK, weight=700)
    return svg(300, 140, b)
