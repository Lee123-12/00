"""통합과학1 Ⅱ-2-04 물질의 전기적 성질과 활용 그림

색 약속: 도체 = 주황, 반도체 = 초록, 부도체 = 푸른 회색 (이름표, 눈금 띠, 부품 그림에서 모두 같다).
전자 = 파란 점(자유 전자는 (−)를 쓴 큰 점), 규소 = 회색 원, 인 = 초록 원, 붕소 = 주황 원, 전자의 빈자리 = 빨간 점선 동그라미.
마무리 문제 그림은 시험지처럼 단색으로 그린다.
"""
import math

from draw import *  # noqa: F401,F403
from draw import _gid
from icons import bulb, p10, sun

CARD_LN = '#c9d2e3'
COND, COND_F = '#c8701a', '#fdebd6'
SEMI, SEMI_F = '#2b8a57', '#def3e6'
INSU, INSU_F = '#5673a8', '#e4eaf6'
SI, SI_LN, P_, P_LN, B_, B_LN = '#e3e6ec', '#7d8799', '#cfeed6', '#3f9a5c', '#fddcb5', '#c4832f'
E_P, E_B = '#2b8a57', '#c8701a'


def _card(x, y, w, h, fill='#ffffff', ln=CARD_LN, rx=7):
    return rect(x, y, w, h, fill, ln, rx, 1.2)


def _next(x, y, color=GRAY):
    return poly([(x, y - 6.5), (x + 9.5, y), (x, y + 6.5)], color)


def _tag(cx, cy, s, c, w=46, size=10.5):
    return rect(cx - w / 2, cy - 9, w, 17, c, 'none', 8, 0) + T(cx, cy + 3.6, s, size, '#ffffff', weight=700)


def _free(x, y, r=5.4, plain=False):
    """자유 전자: (−)를 쓴 점"""
    return circle(x, y, r, '#ffffff' if plain else BLUE, INK if plain else '#1d3f8f', 1) + line(x - r * 0.5, y, x + r * 0.5, y, INK if plain else '#ffffff', 1.3)


# ── 첫머리: 전자 제품 속 세 가지 물질 ─────────────────────
def _cable(cx, cy, s=1.0):
    """피복을 벗긴 전선"""
    b = rect(-62, -13, 74, 26, '#5b6f9d', '#33425f', 6, 1.2) + rect(-62, -8, 74, 5, '#7f92bd', 'none', 2, 0)
    for k, dy in enumerate((-7, -2.4, 2.4, 7)):
        b += path(f'M12,{dy} C30,{dy} 40,{dy * 1.6:.1f} 60,{dy * 2.1 + (k % 2) * 1.5:.1f}', 'none', '#8f4a12', 4.6) \
            + path(f'M12,{dy} C30,{dy} 40,{dy * 1.6:.1f} 60,{dy * 2.1 + (k % 2) * 1.5:.1f}', 'none', '#e0914a', 3)
    return group(b, cx, cy, s)


def _plug(cx, cy, s=1.0):
    b = rect(-34, -22, 46, 44, '#eef0f5', '#5b6578', 9, 1.4) + path('M-34,0 C-50,0 -52,16 -70,16', 'none', '#5b6578', 7) + path('M-34,0 C-50,0 -52,16 -70,16', 'none', '#eef0f5', 4.4)
    for dy in (-10, 10):
        b += rect(12, dy - 3.4, 30, 6.8, '#d8b15a', '#8a6a1f', 3, 1.1) + rect(12, dy - 3.4, 9, 6.8, '#eef0f5', '#5b6578', 1, 1)
    return group(b, cx, cy, s)


def _chip(cx, cy, s=1.0, label='', n=6):
    b = ''
    for k in range(n):
        p = -26 + k * 52 / (n - 1)
        b += rect(p - 2.4, -39, 4.8, 9, '#c9ced8', '#7d8799', 1, 0.8) + rect(p - 2.4, 30, 4.8, 9, '#c9ced8', '#7d8799', 1, 0.8)
        b += rect(-39, p - 2.4, 9, 4.8, '#c9ced8', '#7d8799', 1, 0.8) + rect(30, p - 2.4, 9, 4.8, '#c9ced8', '#7d8799', 1, 0.8)
    b += rect(-31, -31, 62, 62, '#2f3644', '#171c26', 4, 1.3) + rect(-17, -17, 34, 34, '#5a9a78', '#dff3e7', 2, 1)
    for k in range(3):
        b += line(-17 + 8.5 * (k + 1), -17, -17 + 8.5 * (k + 1), 17, '#a9d9bd', 0.8) + line(-17, -17 + 8.5 * (k + 1), 17, -17 + 8.5 * (k + 1), '#a9d9bd', 0.8)
    return group(b, cx, cy, s) + (T(cx, cy + 4, label, 11, '#fff', weight=700) if label else '')


def fig_open():
    b = ''
    for k, (nm, sb1, c, f) in enumerate([('구리선', '전류가 흐르는 길이 된다', COND, COND_F),
                                         ('플라스틱 손잡이', '전류가 새지 않게 막는다', INSU, INSU_F),
                                         ('규소로 만든 칩', '전류를 조절하며 정보를 처리한다', SEMI, SEMI_F)]):
        x = 2 + k * 228
        b += _card(x, 2, 220, 104, f, CARD_LN)
        b += [_cable(x + 110, 54, 1.0), _plug(x + 122, 54, 1.05), _chip(x + 110, 54, 1.05)][k]
        b += T(x + 110, 126, nm, 13, c, weight=700) + T(x + 110, 144, sb1, 11.5, MUTED)
    return svg(680, 150, b)


# ── 1. 자유 전자 ─────────────────────────────────────────
def _cell(cx, y, plus_left=True, plain=False):
    """전지 기호 (긴 선이 (+)극)"""
    s = -1 if plus_left else 1
    b = rect(cx - 5, y - 2, 10, 4, '#ffffff', 'none', 0, 0)
    b += line(cx + s * 5, y - 12, cx + s * 5, y + 12, INK, 1.8) + line(cx - s * 5, y - 6.5, cx - s * 5, y + 6.5, INK, 3.4)
    return b + T(cx + s * 14, y - 6, '+', 13, INK if plain else RED, weight=700) + T(cx - s * 14, y - 6, '−', 13, INK if plain else BLUE, weight=700)


def _circuit(x, y, w, h, on, body, plain=False):
    """물질 덩어리(위)와 전지·전구(아래)를 이은 회로. (x, y) = 덩어리 왼쪽 위"""
    yb = y + h + 44
    b = path(f'M{x},{y + h / 2} H{x - 26} V{yb} H{x + w + 26} V{y + h / 2} H{x + w}', 'none', INK, 1.5)
    b += rect(x - 6, y + 8, 6, h - 16, '#aab3c2', INK, 1, 1) + rect(x + w, y + 8, 6, h - 16, '#aab3c2', INK, 1, 1)
    b += _cell(x + w * 0.3, yb, True, plain)
    if plain:
        bx = x + w * 0.74
        b += circle(bx, yb, 11, '#ffffff', INK, 1.4) + line(bx - 7.5, yb - 7.5, bx + 7.5, yb + 7.5, INK, 1.2) + line(bx - 7.5, yb + 7.5, bx + 7.5, yb - 7.5, INK, 1.2)
    else:
        b += bulb(x + w * 0.74, yb - 11, 11, on)
    return b + body


def _metal(x, y, w, h, plain=False, nx=5, ny=3, seed=((0.42, 0.5), (1.5, 0.49), (2.45, 0.51), (3.55, 0.5), (0.62, 1.5), (1.56, 1.51), (2.66, 1.49), (3.6, 1.5)), arrows=True):
    """금속: (+)전하를 띤 원자와 그 사이의 자유 전자"""
    f, ln = ('#ffffff', INK) if plain else ('#fdf3e6', '#c98a45')
    b = rect(x, y, w, h, f, INK, 3, 1.4)
    dx, dy = w / nx, h / ny
    for j in range(ny):
        for i in range(nx):
            cx, cy = x + dx * (i + 0.5), y + dy * (j + 0.5)
            b += circle(cx, cy, 9.5, '#dfe3ea' if plain else '#f4c792', INK if plain else '#b06a1e', 1.1) + T(cx, cy + 4.4, '+', 12.5, INK if plain else '#7c4408', weight=700)
    for u, v in seed:
        ex, ey = x + dx * (u + 0.5), y + dy * (v + 0.5)
        if arrows:
            b += arrow(ex - 5, ey, ex - 19, ey, INK if plain else BLUE, 1.3, 5)
        b += _free(ex, ey, 5, plain)
    return b


def _insul(x, y, w, h, plain=False, nx=5, ny=3):
    """부도체: 전자가 원자 둘레에 붙잡혀 있다"""
    f = '#ffffff' if plain else '#eef2fa'
    b = rect(x, y, w, h, f, INK, 3, 1.4)
    dx, dy = w / nx, h / ny
    for j in range(ny):
        for i in range(nx):
            cx, cy = x + dx * (i + 0.5), y + dy * (j + 0.5)
            b += circle(cx, cy, 11.6, 'none', GRAY, 0.9, '3 2') + circle(cx, cy, 6.8, '#dfe3ea' if plain else '#c4d0e6', INK if plain else '#5673a8', 1.1) + T(cx, cy + 3.8, '+', 10.5, INK if plain else '#2f4877', weight=700)
            for a in (35 + 40 * i + 25 * j, 215 + 40 * i + 25 * j):
                r = math.radians(a)
                b += circle(cx + 11.6 * math.cos(r), cy + 11.6 * math.sin(r), 2.7, INK if plain else BLUE, 'none', 0)
    return b


def fig_free():
    b = ''
    for k in (0, 1):
        x = 2 + k * 343
        b += _card(x, 2, 333, 190)
        bx, by, w, h = x + 58, 32, 217, 86
        body = _metal(bx, by, w, h) if k == 0 else _insul(bx, by, w, h)
        b += _circuit(bx, by, w, h, k == 0, body)
        b += T(x + 166, 22, '자유 전자가 (+)극 쪽으로 움직인다' if k == 0 else '전자가 원자에 붙잡혀 있다', 11.5, BLUE if k == 0 else INK, weight=700)
        b += T(x + 166, 210, '(가) 도체(구리)' if k == 0 else '(나) 부도체(유리)', 12.5, COND if k == 0 else INSU, weight=700)
    return svg(680, 216, b)


def _scale(x0, y, per, lo, hi, step, plain=False, size=10.5):
    """전기 전도도 눈금: 10의 거듭제곱 축"""
    X = lambda e: x0 + (e - lo) * per
    b = arrow(X(lo) - 8, y, X(hi) + 22, y, INK, 1.4, 8)
    for e in range(lo, hi + 1, step):
        b += line(X(e), y - 4, X(e), y + 4, INK, 1.2) + T(X(e), y + 19, '1' if e == 0 else p10(e, size), size, INK)
    return X, b


def fig_scale():
    x0, per, y = 44, 24.6, 92
    X, ax = _scale(x0, y, per, -16, 8, 4)
    b = ''
    for lo, hi, c, f, nm in ((-16, -8.2, INSU, INSU_F, '부도체'), (-6.2, 3.4, SEMI, SEMI_F, '반도체'), (4.6, 8, COND, COND_F, '도체')):
        b += rect(X(lo), 28, X(hi) - X(lo), y - 28, f, 'none', 5, 0) + _tag((X(lo) + X(hi)) / 2, 15, nm, c, 50)
    b += ax
    b += line(X(-15), 74, X(-11), 74, INSU, 6) + T(X(-13), 64, '유리', 11.5, INK, weight=700)
    for e, nm, dy, c in ((-3.36, '규소', 0, SEMI), (0.34, '저마늄', 0, SEMI), (5.4, '흑연', 0, COND), (7.01, '철', 17, COND), (7.78, '구리', 0, COND)):
        b += line(X(e), 78 - dy, X(e), y - 1, c, 1.1) + circle(X(e), 75 - dy, 4.4, c, '#ffffff', 1) + T(X(e), 64 - dy, nm, 11.5, INK, weight=700)
    b += T(X(8) + 26, y + 35, '전기 전도도(S/m)', 10.5, MUTED, 'end') + T(X(-16) - 6, y + 35, '눈금 한 칸마다 1만 배', 10.5, MUTED, 'start')
    b += T(X(-3.9), y + 35, '오른쪽으로 갈수록 전류가 잘 흐른다', 10.8, COND, weight=700) + arrow(X(-3.9) + 98, y + 31.5, X(-3.9) + 136, y + 31.5, COND, 2, 8)
    return svg(680, 134, b)


# ── 2. 반도체와 불순물 ────────────────────────────────────
def _lattice(cx, cy, sp=50, center='Si', r=12.5, stub=11, plain=False, show='', er=3):
    """규소 결정의 평면 그림 3×3. 결합마다 두 원자가 전자를 1개씩 내놓는다.
    center: 'Si' / 'P'(남는 전자 1개) / 'B'(오른쪽 결합에 전자의 빈자리 1개). show: 가운데 원자에 쓸 글자"""
    b, dots = '', ''
    P = {(i, j): (cx + (i - 1) * sp, cy + (j - 1) * sp) for i in range(3) for j in range(3)}
    own = {'Si': BLUE, 'P': E_P, 'B': E_B}[center]
    pc = lambda c: INK if plain else c
    bond_c = '#8d96a6'

    def pair(x, y, hz, c1, c2, vac=False):
        ox, oy = (0, 4.4) if hz else (4.4, 0)
        out = circle(x - ox, y - oy, er, pc(c1), 'none', 0)
        if vac:
            return out + circle(x + ox * 1.25, y + oy * 1.25, er + 1.9, '#ffffff', INK if plain else RED, 1.4, '2.4 1.7')
        return out + circle(x + ox, y + oy, er, pc(c2), 'none', 0)

    for (i, j), (x, y) in P.items():
        mid = (i, j) == (1, 1)
        if i < 2:
            b += line(x, y, x + sp, y, bond_c, 1.5)
            c1, c2 = (BLUE, own if (mid or (i + 1, j) == (1, 1)) else BLUE)
            dots += pair(x + sp / 2, y, True, c1, c2, vac=center == 'B' and mid)
        if j < 2:
            b += line(x, y, x, y + sp, bond_c, 1.5)
            c1, c2 = (BLUE, own if (mid or (i, j + 1) == (1, 1)) else BLUE)
            dots += pair(x, y + sp / 2, False, c1, c2)
        for cond, hx, hy in ((i == 0, -1, 0), (i == 2, 1, 0), (j == 0, 0, -1), (j == 2, 0, 1)):
            if cond:
                b += line(x, y, x + hx * (r + stub), y + hy * (r + stub), bond_c, 1.5)
                dots += pair(x + hx * (r + stub * 0.55), y + hy * (r + stub * 0.55), hx != 0, BLUE, BLUE)
    for (i, j), (x, y) in P.items():
        k = center if (i, j) == (1, 1) else 'Si'
        f, ln = {'Si': (SI, SI_LN), 'P': (P_, P_LN), 'B': (B_, B_LN)}[k]
        if plain:
            f, ln = ('#ffffff' if k == 'Si' else '#c9ced8'), INK
        b += circle(x, y, r, f, ln, 1.4) + T(x, y + 4.2, (show or k) if k != 'Si' or (show and (i, j) == (1, 1)) else 'Si', 11.5, INK, weight=700)
    return b + dots


def fig_doping():
    b = ''
    dat = [('Si', '(가) 순수한 규소', '#f6f7fa', INK, '전자가 모두 결합에 묶여 있다', '전류가 잘 흐르지 않는다'),
           ('P', '(나) 인(P)을 넣은 규소', '#eefaf2', E_P, '전자 1개가 남아 자유롭게 움직인다', '전류가 잘 흐른다'),
           ('B', '(다) 붕소(B)를 넣은 규소', '#fef4e8', E_B, '전자가 빈자리를 채우며 옮겨 다닌다', '전류가 잘 흐른다')]
    for k, (c, nm, f, col, s1, s2) in enumerate(dat):
        x = 2 + k * 229
        cx, cy = x + (109 if c == 'Si' else 97), 90
        b += _card(x, 2, 218, 176, f)
        b += _lattice(cx, cy, 50, c)
        if c == 'P':
            b += _free(cx + 25, cy - 24, 5.4) + line(cx + 30, cy - 27, cx + 81, cy - 38.5, BLUE, 1) + T(cx + 97, cy - 43, '남는', 11, BLUE, weight=700) + T(cx + 97, cy - 29, '전자', 11, BLUE, weight=700)
        if c == 'B':
            b += line(cx + 29, cy + 9, cx + 79, cy + 25, RED, 1) + T(cx + 98, cy + 30, '빈자리', 11, RED, weight=700)
        b += T(x + 109, 197, nm, 12.5, col, weight=700) + T(x + 109, 215, s1, 11.2, INK) + T(x + 109, 231, s2, 11.2, MUTED)
    return svg(680, 238, b)


def _temp_graph(w, h, la, lb, ca, cb, wd=2.6):
    g = Graph(w, h, (0, 10), (0, 5), '온도', '전기 전도도(상댓값)', L=26, R=22, Tm=26, B=24)
    a = [(1.2 + 7 * k / 30, 1 + 3.4 * (math.exp(2.1 * k / 30) - 1) / (math.exp(2.1) - 1)) for k in range(31)]
    c = [(1.2 + 7 * k / 30, 1 / (1 + 0.62 * k / 30)) for k in range(31)]
    g.plot(a, ca, wd).plot(c, cb, wd)
    g.guide(1.2, 1).ytick(1)
    return g.render() + T(g.X(8.35), g.Y(4.4) + 4, la, 12, ca, 'start', 700) + T(g.X(8.35), g.Y(0.62) + 4, lb, 12, cb, 'start', 700)


def fig_ex_temp():
    return svg(262, 164, _temp_graph(262, 160, 'A', 'B', SEMI, COND))


def fig_ex_dope():
    b = ''
    for k, (c, s) in enumerate([('P', 'X'), ('B', 'Y')]):
        cx = 66 + k * 142
        b += _lattice(cx, 68, 39, c, 10.5, 9, show=s, er=2.7)
        if c == 'P':
            b += _free(cx + 19.5, 68 - 19, 4.6)
        b += T(cx, 154, ['(가)', '(나)'][k], 12, INK, weight=700)
    return svg(276, 160, b)


def _tester(plain=False):
    """간이 전기 전도계: 두 집게를 물체에 대면 전류가 흐를 때 불이 켜진다"""
    b = rect(66, 12, 112, 50, '#ffffff' if plain else '#f4e9c8', INK, 6, 1.4) + T(110, 33, '간이 전기', 10.5, INK, weight=700) + T(110, 48, '전도계', 10.5, INK, weight=700)
    b += bulb(157, 35, 8, True)
    b += path('M66,37 H40 V92', 'none', RED, 1.8) + path('M178,37 H204 V92', 'none', INK, 1.8)
    for x in (40, 204):
        b += poly([(x - 4, 90), (x + 4, 90), (x + 2.6, 112), (x, 118), (x - 2.6, 112)], '#aeb8ca', INK, 1.1)
    b += rect(22, 118, 200, 13, '#e8b27a', '#8f4a12', 3, 1.3) + T(122, 147, '여러 가지 물체', 11, MUTED)
    return b


def fig_ex_test():
    return svg(244, 152, _tester())


# ── 3. 활용 ──────────────────────────────────────────────
def fig_uses():
    b = ''
    cx, top, w, h = 340, 8, 118, 224
    b += rect(cx - w / 2, top, w, h, '#2b3242', '#141923', 16, 1.6) + rect(cx - w / 2 + 6, top + 8, w - 12, h - 16, '#dfeafc', '#141923', 9, 1)
    # 화면의 색점, 카메라, 안쪽이 보이는 창
    b += circle(cx, top + 20, 5.4, '#20283a', '#8ea0c0', 1.2) + circle(cx, top + 20, 2.2, '#5d83c8', 'none', 0)
    for j in range(5):
        for i in range(9):
            c = ['#e2574c', '#3aa566', '#3a6fd8'][(i + j) % 3]
            b += rect(cx - 45 + i * 10.4, top + 37 + j * 8.6, 7.2, 5.6, c, 'none', 1.4, 0)
    b += rect(cx - 46, top + 90, 92, 110, '#f8f1dc', '#8a6a1f', 5, 1.3)
    b += _chip(cx - 12, top + 122, 0.52, n=5) + _chip(cx + 24, top + 116, 0.3, n=4)
    for pts in ('M{0},150 V170 H{1}', 'M{0},154 V180 H{2}', 'M{3},140 V190 H{4}'):
        d = pts.format(cx - 18, cx + 36, cx + 10, cx + 26, cx - 36)
        b += path(d, 'none', '#c8701a', 2)
    for x, y in ((cx + 36, 170), (cx + 10, 180), (cx - 36, 190)):
        b += circle(x, y, 2.8, '#e0914a', '#8f4a12', 0.9)
    rows_l = [(36, '터치 화면의 투명 전극', '투명하면서 전류가 흐른다', '도체', COND, (cx - 40, 28)),
              (110, '유기 발광 다이오드(OLED)', '전류가 흐르면 스스로 빛을 낸다', '반도체', SEMI, (cx - 42, 76)),
              (184, '회로 기판과 겉유리', '전류가 새지 않게 막는다', '부도체', INSU, (cx - 45, 186))]
    rows_r = [(36, '카메라의 이미지 센서', '빛을 전기 신호로 바꾼다', '반도체', SEMI, (cx + 6, 28)),
              (110, '집적 회로(칩)', '정보를 처리하고 저장한다', '반도체', SEMI, (cx + 34, 124)),
              (184, '구리 배선', '부품 사이로 전류를 보낸다', '도체', COND, (cx + 27, 172))]
    for rows, x, side_ in ((rows_l, 4, 1), (rows_r, 462, -1)):
        for y, nm, ds, kd, c, (px, py) in rows:
            b += rect(x, y - 24, 214, 56, '#ffffff', c, 7, 1.3) + _tag(x + 34, y - 8, kd, c, 46) + T(x + 64, y - 4, nm, 11.8, INK, 'start', 700) + T(x + 12, y + 20, ds, 11.2, MUTED, 'start')
            ex = x + 214 if side_ == 1 else x
            b += line(ex, y + 4, px, py, c, 1.3) + circle(px, py, 2.6, c, '#ffffff', 0.8)
    return svg(680, 240, b)


def _wave(x, y, w, amp, n=2, color=BLUE, sw=2):
    pts = ' '.join(f'{x + w * k / 40:.1f},{y - amp * math.sin(2 * math.pi * n * k / 40):.1f}' for k in range(41))
    return f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>'


def _diode_icon(cx, cy):
    b = ''
    for dy, ok in ((-20, True), (20, False)):
        y = cy + dy
        b += line(cx - 44, y, cx + 44, y, INK, 1.5)
        s = 1 if ok else -1
        b += poly([(cx - 10 * s, y - 10), (cx - 10 * s, y + 10), (cx + 9 * s, y)], SEMI, '#1c5f3b', 1) + line(cx + 9 * s, y - 11, cx + 9 * s, y + 11, '#1c5f3b', 2.6)
        if ok:
            b += arrow(cx - 42, y - 9, cx - 18, y - 9, RED, 2, 7) + arrow(cx + 18, y - 9, cx + 42, y - 9, RED, 2, 7)
        else:
            b += arrow(cx - 42, y - 9, cx - 18, y - 9, RED, 2, 7) + line(cx + 22, y - 14, cx + 32, y - 4, INK, 2) + line(cx + 32, y - 14, cx + 22, y - 4, INK, 2)
    return b


def _led_icon(cx, cy):
    b = path(f'M{cx - 13},{cy + 16} V{cy - 6} A13,13 0 0 1 {cx + 13},{cy - 6} V{cy + 16}Z', '#bff0cf', '#1c5f3b', 1.5) + rect(cx - 16, cy + 15, 32, 6, '#8fd0a8', '#1c5f3b', 1.5, 1.2)
    b += line(cx - 6, cy + 21, cx - 6, cy + 38, INK, 2) + line(cx + 6, cy + 21, cx + 6, cy + 34, INK, 2) + poly([(cx - 5, cy - 4), (cx - 5, cy + 6), (cx + 5, cy + 1)], '#1c5f3b')
    for k in range(-2, 3):
        a = math.radians(-90 + 34 * k)
        b += line(cx + 21 * math.cos(a), cy - 6 + 21 * math.sin(a), cx + 31 * math.cos(a), cy - 6 + 31 * math.sin(a), '#e59a1a', 2)
    return b


def _tr_icon(cx, cy):
    b = path(f'M{cx - 15},{cy - 12} H{cx + 15} V{cy + 10} H{cx - 15}Z', '#2f3644', '#141923', 1.3)
    for dx in (-9, 0, 9):
        b += line(cx + dx, cy + 10, cx + dx, cy + 32, '#8a94a6', 2.6)
    b += _wave(cx - 62, cy, 34, 4, 2, BLUE) + _next(cx - 25, cy, GRAY) + _next(cx + 18, cy, GRAY) + _wave(cx + 31, cy, 34, 20, 2, RED, 2.2)
    return b


def _pv_icon(cx, cy):
    b = poly([(cx - 40, cy + 26), (cx - 20, cy - 12), (cx + 34, cy - 12), (cx + 14, cy + 26)], '#2f5fae', '#16305f', 1.5)
    for t in (0.25, 0.5, 0.75):
        b += line(cx - 40 + 54 * t, cy + 26, cx - 20 + 54 * t, cy - 12, '#cfe0fb', 0.9)
    for t in (0.33, 0.67):
        b += line(cx - 40 + 20 * t, cy + 26 - 38 * t, cx + 14 + 20 * t, cy + 26 - 38 * t, '#cfe0fb', 0.9)
    b += sun(cx - 46, cy - 30, 9)
    b += arrow(cx - 30, cy - 24, cx - 8, cy - 4, '#e59a1a', 2.2, 8)
    b += path(f'M{cx + 22},{cy + 12} H{cx + 48}', 'none', INK, 1.5) + arrow(cx + 30, cy + 4, cx + 54, cy + 4, RED, 2, 7)
    return b


def fig_devices():
    b = ''
    dat = [(_diode_icon, '다이오드', '전류를 한 방향으로만', '흐르게 한다'), (_led_icon, '발광 다이오드(LED)', '전류가 흐르면', '빛을 낸다'),
           (_tr_icon, '트랜지스터', '신호를 크게 키우거나', '전류를 켜고 끈다'), (_pv_icon, '태양 전지', '빛을 받으면', '전류를 만든다')]
    for k, (ic, nm, s1, s2) in enumerate(dat):
        x = 2 + k * 171
        b += _card(x, 2, 163, 98, '#fbfcfe') + ic(x + 81.5, 51) + T(x + 81.5, 119, nm, 12.3, SEMI, weight=700) + T(x + 81.5, 136, s1, 11.2, INK) + T(x + 81.5, 151, s2, 11.2, INK)
    return svg(680, 157, b)


def _sand(cx, cy):
    b = path(f'M{cx - 44},{cy + 26} Q{cx - 16},{cy - 30} {cx},{cy - 26} Q{cx + 18},{cy - 28} {cx + 44},{cy + 26}Z', '#ecd3a0', '#a8812f', 1.4)
    for k in range(26):
        x = cx - 30 + (k * 37 % 61)
        y = cy + 20 - (k * 23 % 36) * (1 - abs(x - cx) / 40)
        b += circle(x, y, 1.3, ['#b98f3e', '#ffffff', '#8a6a1f'][k % 3], 'none', 0)
    return b


def _ingot(cx, cy):
    g = _gid('ig')
    b = (f'<defs><linearGradient id="{g}" x1="0" x2="1"><stop offset="0" stop-color="#79849a"/><stop offset="0.35" stop-color="#e6eaf2"/><stop offset="1" stop-color="#5f6a80"/></linearGradient></defs>')
    b += path(f'M{cx - 17},{cy + 28} V{cy - 8} L{cx - 4},{cy - 28} H{cx + 4} L{cx + 17},{cy - 8} V{cy + 28} Q{cx},{cy + 37} {cx - 17},{cy + 28}Z', f'url(#{g})', '#4b5568', 1.3)
    return b


def _wafer(cx, cy, r=29, grid=False):
    g = _gid('wf')
    b = (f'<defs><linearGradient id="{g}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#eef2f9"/><stop offset="1" stop-color="#98a5bd"/></linearGradient>'
         f'<clipPath id="{g}c"><circle cx="{cx}" cy="{cy}" r="{r - 2}"/></clipPath></defs>')
    b += circle(cx, cy, r, f'url(#{g})', '#4b5568', 1.4)
    if grid:
        s = 9.5
        b += f'<g clip-path="url(#{g}c)">'
        for i in range(-3, 4):
            for j in range(-3, 4):
                if (i * s) ** 2 + (j * s) ** 2 < (r - 3) ** 2:
                    b += rect(cx + i * s - 4, cy + j * s - 4, 8, 8, ['#8fcfac', '#a7c4f0', '#f0d59a'][(i + 2 * j) % 3], '#4b5568', 0.8, 0.6)
        b += '</g>'
    return b


def fig_chip():
    b = ''
    dat = [(lambda x, y: _sand(x, y), '모래', '규소와 산소의 화합물'), (lambda x, y: _ingot(x, y), '규소 덩어리', '순도를 매우 높인다'),
           (lambda x, y: _wafer(x, y), '웨이퍼', '얇은 원판으로 자른다'), (lambda x, y: _wafer(x, y, grid=True), '회로 새기기', '불순물을 넣고 배선한다'),
           (lambda x, y: _chip(x, y, 0.74), '집적 회로', '조각으로 잘라 완성한다')]
    for k, (ic, nm, s) in enumerate(dat):
        cx = 66 + k * 137
        b += ic(cx, 38) + T(cx, 90, nm, 12.3, INK, weight=700) + T(cx, 107, s, 10.8, MUTED)
        if k < 4:
            b += _next(cx + 63, 38)
    return svg(680, 113, b)


# ── 예제·문제 그림 ───────────────────────────────────────
def fig_q_free():
    b = ''
    for k in (0, 1):
        y = 6 + k * 84
        b += (_metal if k == 0 else _insul)(52, y, 206, 66, True, 6, 2,
                                            **({'seed': ((0.5, -0.1), (0.1, 0.5), (1.5, 0.55), (2.5, 1.12), (3.0, 0.48), (3.5, -0.05), (4.5, 1.05), (4.6, 0.42)), 'arrows': False} if k == 0 else {}))
        b += T(24, y + 38, ['(가)', '(나)'][k], 12, INK, weight=700)
    b += _free(74, 178, 5, True) + T(84, 182, '자유 전자', 10.5, INK, 'start') + circle(164, 178, 2.8, INK, 'none', 0) + T(172, 182, '원자에 묶인 전자', 10.5, INK, 'start')
    return svg(268, 188, b)


def fig_q_pt():
    """주기율표의 13~15족, 2·3주기: 원소 ㉠~㉣과 규소"""
    b = ''
    x0, y0, w, h = 62, 34, 62, 48
    for i, g in enumerate(('13족', '14족', '15족')):
        b += T(x0 + w * (i + 0.5), 24, g, 11, INK)
    for j, p in enumerate(('2주기', '3주기')):
        b += T(x0 - 8, y0 + h * (j + 0.5) + 4, p, 11, INK, 'end')
    for (i, j), s in {(0, 0): '㉠', (1, 0): '㉡', (2, 0): '', (0, 1): '', (1, 1): 'Si', (2, 1): '㉢'}.items():
        b += rect(x0 + w * i, y0 + h * j, w, h, '#eceff4' if s == 'Si' else '#ffffff', INK, 0, 1.1) + T(x0 + w * (i + 0.5), y0 + h * (j + 0.5) + 5, s, 14, INK, weight=700)
    return svg(258, 138, b)


def fig_q_scale():
    X, ax = _scale(26, 62, 9.2, -16, 8, 8, True, 10.5)
    b = ax
    for e, s in ((-13, 'A'), (-3.36, 'B'), (7.6, 'C')):
        b += line(X(e), 34, X(e), 61, INK, 1.1) + circle(X(e), 31, 4.4, INK, '#ffffff', 1) + T(X(e), 21, s, 12.5, INK, weight=700)
    b += T(X(8) + 24, 98, '전기 전도도(S/m)', 10.5, INK, 'end')
    return svg(276, 106, b)


def fig_q_light():
    """빛의 밝기에 따른 전류"""
    g = Graph(262, 156, (0, 5.4), (0, 5.2), '빛의 밝기', '전류', L=26, R=22, Tm=24, B=24)
    g.plot([(0.0, 0.15), (1, 0.62), (2, 1.45), (3, 2.5), (4, 3.6), (4.7, 4.3)], INK, 2.2)
    return svg(262, 158, g.render())
