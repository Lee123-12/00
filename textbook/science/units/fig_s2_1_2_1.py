"""통합과학2 Ⅰ-2-01 산화와 환원 그림"""
import math
import random

from chem import METAL as MC
from chem import OX, RE, aq, atom, eq, electron, fire, lamp, mids, oxide, plate, redox
from draw import BLUE, GRAY, INK, MOVED_E, MUTED, RED, T, arrow, ball, chs, circle, ellipse, group, ion_bracket, leaf_icon, line, model, path, poly, rect, shell_atom, svg
from geo import broadleaf, clip, grad, grass
from icons import sun
from lab import GLASS, beaker, bubbles, tube

BLACK = ('#3f424b', '#1f2128')
DIV = '#d5dbe7'


# ── 첫머리 ────────────────────────────────────────────────
def _loco(x, y, s=1.0):
    """증기 기관차. (x, y) = 선로 위 가운데"""
    b = ''.join(ellipse(cx, cy, rx, ry, '#c9ced8', 'none', 0) for cx, cy, rx, ry in ((44, -66, 13, 9), (26, -76, 17, 11), (0, -84, 20, 12), (-30, -88, 18, 10)))
    b += rect(-52, -42, 34, 32, '#8b3a35', INK, 2, 1.3) + rect(-45, -36, 20, 13, '#dcebf8', INK, 1, 1) + rect(-57, -47, 44, 6, '#5a2a27', INK, 2, 1.2)
    b += rect(-18, -34, 68, 24, '#4a5568', INK, 6, 1.3) + rect(40, -50, 11, 17, '#3a4252', INK, 1, 1.2) + rect(37, -55, 17, 6, '#3a4252', INK, 1.5, 1.2) + path('M4,-34 q6,-11 12,0Z', '#c9a13a', INK, 1.1)
    b += rect(-56, -11, 110, 5, '#2f3644', INK, 1, 1) + poly([(54, -11), (66, 0), (52, 0)], '#8b3a35', INK, 1)
    b += ''.join(circle(cx, -r, r, '#d9dee8', INK, 1.6) + circle(cx, -r, 2.2, INK, 'none', 0) for cx, r in ((-38, 11), (-10, 9), (12, 9), (34, 9)))
    return group(b, x, y, s)


def _forge(x, y):
    """옛날 용광로와 흘러나오는 쇳물. (x, y) = 바닥 가운데"""
    b = path('M-34,0 L-22,-62 H22 L34,0Z', '#c98a63', '#7a4526', 1.4)
    for k in range(5):
        yy = -10 - 11 * k
        w = 33 - 2.1 * (k + 0.9)
        b += line(-w, yy, w, yy, '#a5673f', 0.9) + ''.join(line(u + (6 if k % 2 else 0), yy, u + (6 if k % 2 else 0), yy + 11, '#a5673f', 0.9) for u in (-16, -3, 10))
    b += ''.join(fire(u, -60, h) for u, h in ((-9, 20), (9, 18), (0, 27))) + path('M-10,0 v-13 a10,10 0 0 1 20,0 v13Z', '#ffcf5c', '#b8501c', 1.4)
    b += path('M-7,0 C2,5 24,2 34,6 L70,9 V14 L30,13 C14,12 0,10 -9,6Z', '#ff8a2a', '#c4501a', 1)
    return group(b, x, y)


def _hoe(x, y):
    return line(x - 16, y, x + 18, y - 40, '#a8793f', 4) + path(f'M{x + 14},{y - 44} l18,6 l-7,17 l-13,-13Z', '#b9c1cd', '#55607a', 1.3)


def fig_open():
    """역사를 바꾼 세 가지 변화"""
    w, h, gap = 216, 108, 16
    b = ''
    d1, g1 = grad([(0, '#d8edfd'), (1, '#f6fbff')])
    p = d1 + rect(0, 0, w, h, g1, 'none', 0, 0) + sun(26, 24, 11) + rect(0, 84, w, 24, '#cfe6c3', 'none', 0, 0)
    p += broadleaf(62, 96, 58) + broadleaf(104, 99, 46) + ''.join(grass(u, 100, 0.8) for u in (22, 84, 134, 196))
    p += ''.join(circle(u, v, 11, '#ffffff', BLUE, 1.3) + T(u, v + 4, chs('O2', 10.5), 10.5, BLUE, weight=700) for u, v in ((146, 60), (172, 36), (196, 62), (142, 24)))
    b += clip(0, 0, w, h, p)
    x = w + gap
    d2, g2 = grad([(0, '#ffe9d2'), (1, '#fff8ef')])
    p = d2 + rect(x, 0, w, h, g2, 'none', 0, 0) + rect(x, 90, w, 18, '#dccbb6', 'none', 0, 0) + _forge(x + 62, 92) + _hoe(x + 172, 92)
    b += clip(x, 0, w, h, p)
    x = 2 * (w + gap)
    d3, g3 = grad([(0, '#e3e9f2'), (1, '#f8fafc')])
    p = d3 + rect(x, 0, w, h, g3, 'none', 0, 0) + rect(x, 92, w, 16, '#cfc8bd', 'none', 0, 0) + line(x, 92, x + w, 92, '#6b7385', 2.4) + _loco(x + 104, 91)
    b += clip(x, 0, w, h, p)
    for k, (t, u) in enumerate((('광합성', '대기에 산소가 쌓였다'), ('철의 제련', '단단한 철로 농기구와 무기를 만들었다'), ('화석 연료의 사용', '증기 기관으로 기계와 탈것을 움직였다'))):
        cx = k * (w + gap) + w / 2
        b += T(cx, h + 19, t, 13, INK, weight=700) + T(cx, h + 36, u, 11.5, MUTED)
    return svg(680, h + 42, b)


# ── 1절 산소의 이동 ───────────────────────────────────────
def fig_copper():
    """구리의 산화: 실험과 입자 모형"""
    b = plate(50, 58, 58, 26, MC['Cu']) + T(50, 98, '구리', 12, INK, weight=700) + T(50, 114, '붉은색', 11.5, MC['Cu'][1])
    b += arrow(92, 58, 116, 58, MUTED, 2.2, 9)
    b += lamp(162, 128) + plate(162, 48, 58, 24, ('#8d6047', '#4c2c1c')) + T(162, 145, '공기 중에서 가열', 11.5, MUTED)
    b += arrow(208, 58, 232, 58, MUTED, 2.2, 9)
    b += plate(274, 58, 58, 26, BLACK) + T(274, 98, '산화 구리(Ⅱ)', 12, INK, weight=700) + T(274, 114, '검은색', 11.5, INK)
    b += line(334, 8, 334, 142, DIV, 1.2)
    s, cx = '2Cu + O2 -> 2CuO', 510
    m = mids(cx, s, 17, 56)
    b += redox(cx, 60, s, (0, 2, '산소를 얻음: 산화'), size=17, arrow_w=56, ts=12)
    b += atom(m[0] + 2, 92, 'Cu', 13) + atom(m[0] + 2, 122, 'Cu', 13) + model('O2', m[1], 107, 20, label=True) + arrow(m[1] + 38, 107, m[2] - 40, 107, MUTED, 2.2, 9)
    b += oxide(m[2], 92, 'Cu', 13) + oxide(m[2], 122, 'Cu', 13)
    return svg(680, 150, b)


def _tubeset(x, y, s=1.0, cloudy=True):
    """가루를 넣은 시험관을 가열하고, 나오는 기체를 석회수에 통과시키는 장치. (x, y) = 시험관 입구"""
    inner = tube(0, 0, 26, 112, 0) + ellipse(7, 82, 4.6, 24, '#2c2e36', 'none', 0) + ''.join(circle(u, v, 1.5, '#2c2e36', 'none', 0) for u, v in ((2, 62), (3, 70), (1, 90), (3, 98)))
    inner += path('M-10,-7 L10,-7 L8.5,9 H-8.5Z', '#b98a5a', '#6b4a2a', 1.2)
    b = group(inner, 0, 0, 1, 97)
    b += lamp(-80, 82)
    # 유리관
    bx = 70
    b += path(f'M4,0 H{bx - 6} q6,0 6,6 V58', 'none', GLASS, 5.4) + path(f'M4,0 H{bx - 6} q6,0 6,6 V58', 'none', '#f4f8fc', 2.8)
    g, ly = beaker(bx + 6, 22, 66, 60, 0.72, '#e9e7df' if cloudy else '#eaf4fc')
    b += g + bubbles(bx - 6, ly + 10, 14, 24, 7, 4)
    return group(b, x, y, s)


def fig_cuo():
    """산화 구리(Ⅱ)의 환원: 실험 장치와 반응식"""
    b = _tubeset(150, 66)
    b += T(80, 12, '산화 구리(Ⅱ) + 탄소', 12, INK, weight=700) + T(80, 28, '(검은색 가루)', 11.5, MUTED) + line(72, 33, 72, 54, GRAY, 1.1)
    b += T(82, 164, '붉은색 구리가 생긴다', 11.5, MC['Cu'][1], weight=700) + T(226, 164, '석회수가 흐려진다', 11.5, INK, weight=700)
    b += line(334, 8, 334, 164, DIV, 1.2)
    s, cx = '2CuO + C -> 2Cu + CO2', 510
    b += redox(cx, 52, s, (1, 3, '산소를 얻음: 산화'), (0, 2, '산소를 잃음: 환원'), size=17, arrow_w=44, ts=12)
    m = mids(cx, s, 17, 44)
    y = 120
    b += oxide(m[0], y, 'Cu', 12) + oxide(m[0], y + 28, 'Cu', 12) + ball(m[1], y + 14, 11, 'C') + arrow((m[1] + m[2]) / 2 - 17, y + 14, (m[1] + m[2]) / 2 + 15, y + 14, MUTED, 2.2, 9)
    b += atom(m[2] + 2, y, 'Cu', 12) + atom(m[2] + 2, y + 28, 'Cu', 12) + model('CO2', m[3] + 4, y + 14, 17)
    return svg(680, 170, b)


# ── 2절 전자의 이동 ───────────────────────────────────────
def _burning(x, y):
    """공기 중에서 타는 마그네슘 리본"""
    b = ''.join(line(x + 15 * math.cos(math.radians(t)), y + 15 * math.sin(math.radians(t)), x + (27 if k % 2 else 34) * math.cos(math.radians(t)), y + (27 if k % 2 else 34) * math.sin(math.radians(t)), '#f3c33a', 1.7) for k, t in enumerate(range(0, 360, 20)))
    b += circle(x, y, 17, '#fff6cf', '#f0c23a', 1) + circle(x, y, 9, '#ffffff', 'none', 0)
    return b + path(f'M{x - 2},{y - 2} C{x - 12},{y - 22} {x + 8},{y - 34} {x - 2},{y - 56}', 'none', '#9aa4b5', 5) + path(f'M{x - 10},{y - 66} L{x - 3},{y - 46} M{x + 8},{y - 66} L{x + 1},{y - 46}', 'none', INK, 2)


def fig_mg():
    """마그네슘의 연소: 전자의 이동"""
    y = 76
    b = _burning(56, 90) + T(56, 146, '마그네슘의 연소', 12, INK, weight=700) + T(56, 162, '밝은 빛을 내며 탄다', 11, MUTED)
    b += line(124, 8, 124, 160, DIV, 1.2)
    mg, ox, mi, oi = 184, 318, 474, 610
    b += shell_atom(mg, y, 'Mg', spec=[(-24, 1), (24, 1)]) + shell_atom(ox, y, 'O', spec=[(-90, 2), (0, 2), (90, 2)])
    for t in (170, 190):
        b += circle(ox + 33 * math.cos(math.radians(t)), y - 33 * math.sin(math.radians(t)), 3, '#ffffff', MOVED_E, 1.2, '2 1.5')
    b += path(f'M{mg + 48},{y - 20} Q{(mg + ox) / 2 + 4},{y - 46} {ox - 41},{y - 15}', 'none', MOVED_E, 2.3) + arrow(ox - 46, y - 19, ox - 37, y - 11, MOVED_E, 2.3, 9)
    b += T((mg + ox) / 2 + 4, y - 40, '전자 2개', 11.5, MOVED_E, weight=700)
    b += arrow(366, y, 398, y, MUTED, 2.4, 11)
    b += shell_atom(mi, y, 'Mg', 10) + ion_bracket(mi, y, 33, '2+', RED) + shell_atom(oi, y, 'O', 10, spec=[(-90, 2), (0, 2), (90, 2)], moved=[170, 190]) + ion_bracket(oi, y, 33, '2−', BLUE)
    b += T(mg, 146, '마그네슘 원자(Mg)', 12, INK, weight=700) + T(ox, 146, '산소 원자(O)', 12, INK, weight=700)
    b += T(mi, 146, '마그네슘 이온(' + chs('Mg^2+', 12) + ')', 12, INK, weight=700) + T(oi, 146, '산화 이온(' + chs('O^2-', 12) + ')', 12, INK, weight=700)
    b += T(mi, 163, '전자를 잃음: 산화', 12, OX, weight=700) + T(oi, 163, '전자를 얻음: 환원', 12, RE, weight=700)
    return svg(680, 170, b)


def _wire(x, y0, y1, silver=False, seed=4):
    """구리 선. silver면 은이 달라붙은 모습"""
    b = line(x, y0, x, y1, MC['Cu'][1], 6.4) + line(x, y0, x, y1, MC['Cu'][0], 4)
    if silver:
        rnd = random.Random(seed)
        for k in range(34):
            yy = y1 + 2 - 1.75 * k
            s = 1 if k % 2 else -1
            L = rnd.uniform(6, 13)
            a = rnd.uniform(-0.5, 0.7)
            b += line(x + s * 2.5, yy, x + s * L, yy + L * a, '#8b94a5', 2.2) + line(x + s * 2.5, yy, x + s * L, yy + L * a, '#eef1f6', 1.1)
    return b


def fig_silver():
    """구리와 질산 은 수용액"""
    b = ''
    for cx, fill, sil, t, u in ((66, '#f0f5fa', False, '넣은 직후', '무색 수용액'), (206, '#b5dcf8', True, '시간이 지난 뒤', '푸른색 수용액')):
        g, ly = beaker(cx, 34, 96, 92, 0.76, fill)
        b += g + _wire(cx, 12, 112, sil)
        b += T(cx, 146, t, 12, INK, weight=700) + T(cx, 162, u, 11.5, MUTED)
    b += arrow(122, 84, 148, 84, MUTED, 2.2, 9)
    b += T(24, 22, '구리 선', 11.5, MC['Cu'][1], weight=700) + line(46, 19, 61, 20, GRAY, 1.1)
    b += T(259, 22, '은', 11.5, '#55607a', weight=700) + line(250, 25, 216, 64, GRAY, 1.1)
    # 입자 모형
    x0, w, h = 296, 384, 104
    p = rect(x0, 0, w, h, '#eef6fd', 'none', 0, 0) + rect(x0, 0, 46, h, '#f3d3c0', 'none', 0, 0)
    for r in range(4):
        for c in range(2):
            if (r, c) != (1, 1):
                p += atom(x0 + 12 + 24 * c, 15 + 25 * r, 'Cu', 11.5)
    p += circle(x0 + 36, 40, 11.5, 'none', MC['Cu'][1], 1, '3 2')
    p += arrow(x0 + 50, 38, x0 + 96, 30, OX, 2.2, 9) + aq(x0 + 114, 27, 'Cu^2+', 14)
    p += T(x0 + 136, 24, '구리 원자는 전자를 잃고', 11.5, OX, 'start', 700) + T(x0 + 136, 40, '구리 이온이 되어 녹아 나온다', 11.5, OX, 'start', 700)
    p += electron(x0 + 59, 56) + electron(x0 + 73, 56) + T(x0 + 84, 60, '전자 2개', 11, MOVED_E, 'start', 700)
    p += arrow(x0 + 100, 78, x0 + 80, 78, RE, 2.2, 9) + aq(x0 + 116, 78, 'Ag+', 12) + aq(x0 + 144, 78, 'Ag+', 12)
    p += atom(x0 + 59, 78, 'Ag', 11.5)
    p += T(x0 + 164, 74, '은 이온은 전자를 얻고', 11.5, RE, 'start', 700) + T(x0 + 164, 90, '은 원자가 되어 달라붙는다', 11.5, RE, 'start', 700)
    b += clip(x0, 0, w, h, p, 8, '#b7c4d8')
    b += redox(x0 + w / 2, 150, 'Cu + 2Ag+ -> Cu^2+ + 2Ag', (0, 2, '전자를 잃음: 산화'), (1, 3, '전자를 얻음: 환원'), size=16, arrow_w=44, h=10, ts=11.5)
    return svg(680, 182, b)


# ── 3절 자연과 역사를 바꾼 산화·환원 ─────────────────────
def fig_equations():
    """광합성과 메테인의 연소"""
    b = ''
    for x, c, ln, t, s, ox, red in (
            (0, '#f3faf0', '#a9d0a0', '광합성', '6CO2 + 6H2O -> C6H12O6 + 6O2', (1, 3, '산화'), (0, 2, '환원')),
            (348, '#fff7ec', '#ecc894', '메테인의 연소', 'CH4 + 2O2 -> CO2 + 2H2O', (0, 2, '산화'), (1, 3, '환원'))):
        b += rect(x + 0.7, 0.7, 330.6, 128, c, ln, 8, 1.3) + T(x + 44, 24, t, 13, INK, 'start', 700)
        b += redox(x + 166, 78, s, ox, red, size=16, arrow_w=36, h=11, ts=12)
    b += group(leaf_icon(0, 0, 0.3), 14, 24) + fire(370, 28, 22, '#7fb2f0', '#d6eaff', '#3d74c0')
    return svg(680, 130, b)


def fig_furnace():
    """용광로에서 철을 얻는 과정"""
    cx, b = 128, ''
    d, g = grad([(0, '#8a6a55'), (0.45, '#c9733a'), (0.8, '#f59a34'), (1, '#ffd35e')])
    wall = 'M-34,42 L-34,60 L-62,150 L-50,184 L-50,226 H50 V184 L62,150 L34,60 V42Z'
    body = 'M-24,44 L-24,62 L-50,150 L-39,182 L-39,216 H39 V182 L50,150 L24,62 V44Z'
    b += d + group(path(wall, '#b9a99c', '#5f4c40', 1.6) + path(body, g, '#5f4c40', 1.2), cx, 0)
    rnd = random.Random(8)
    for k in range(5):                      # 철광석(붉은 갈색)과 코크스(검정)와 석회석(흰색)이 층층이 쌓인다
        yy = 62 + 17 * k
        half = 22 + (yy - 62) * 0.29
        n = int(half * 2 / 9)
        for i in range(n):
            u = -half + 6 + i * (2 * half - 12) / max(1, n - 1)
            r = rnd.uniform(3.6, 5)
            c, ln = (('#9b4a35', '#5f2a1c') if (i * 7 + k) % 9 else ('#f1efe8', '#9a958a')) if k % 2 == 0 else ('#33363f', '#15161a')
            b += circle(cx + u, yy + rnd.uniform(-2.5, 2.5), r, c, ln, 0.8)
    b += rect(cx - 38.4, 196, 76.8, 20, '#ff7a2a', '#c4501a', 0, 1) + rect(cx - 38.4, 188, 76.8, 8, '#e9d9b8', '#a08c62', 0, 1)
    b += rect(cx + 38, 207, 30, 8, '#ff7a2a', '#c4501a', 1, 1) + rect(cx - 68, 189, 30, 7, '#e9d9b8', '#a08c62', 1, 1)
    b += arrow(cx, 14, cx, 40, MUTED, 2.6, 10) + T(cx, 9, '철광석, 코크스, 석회석', 12, INK, weight=700)
    for s in (-1, 1):
        b += arrow(cx + s * 92, 168, cx + s * 58, 168, '#d9762a', 3, 11)
    b += T(cx + 97, 158, '뜨거운', 11.5, '#a8541a', 'middle', 700) + T(cx + 112, 172, '공기', 11.5, '#a8541a', 'middle', 700)
    b += T(cx + 73, 215, '쇳물(철)', 12, '#a83a12', 'start', 700) + T(cx - 72, 196, '슬래그', 12, '#7a6538', 'end', 700)
    x = 268
    b += line(x - 8, 10, x - 8, 222, DIV, 1.2)
    b += T(x + 8, 16, '① 코크스(탄소)가 산소와 만나 일산화 탄소가 된다.', 12.5, INK, 'start', 700)
    b += redox(x + 206, 66, '2C + O2 -> 2CO', (0, 2, '산소를 얻음: 산화'), size=16, arrow_w=44, h=11)
    b += T(x + 8, 100, '② 일산화 탄소가 산화 철(Ⅲ)에서 산소를 떼어 낸다.', 12.5, INK, 'start', 700)
    b += redox(x + 206, 150, 'Fe2O3 + 3CO -> 2Fe + 3CO2', (1, 3, '산소를 얻음: 산화'), (0, 2, '산소를 잃음: 환원'), size=16, arrow_w=44, h=11)
    b += T(x + 8, 212, '③ 석회석은 불순물과 결합해 슬래그가 된다.', 12.5, INK, 'start', 700)
    return svg(680, 234, group(b, 0, 5))


def _apple(x, y):
    b = path('M0,-24 C-30,-38 -42,-6 -30,14 C-22,30 -8,30 0,24 C8,30 22,30 30,14 C42,-6 30,-38 0,-24Z', '#fbf1cf', '#b83a30', 3)
    b += path('M0,-14 C-20,-26 -29,-4 -21,10 C-15,20 -6,20 0,15 C8,20 17,18 22,8 C28,-6 18,-24 0,-14Z', '#d6a866', 'none', 0, extra='opacity="0.75"')
    b += ellipse(-5, 2, 2.4, 5, '#5a3218', 'none', 0, 12) + ellipse(5, 2, 2.4, 5, '#5a3218', 'none', 0, -12) + path('M0,-24 q2,-10 8,-13', 'none', '#6b4a2a', 2.6)
    return group(b, x, y)


def _nail(x, y):
    b = path('M-40,-4 H26 L42,0 L26,4 H-40Z', '#aab3c0', '#55607a', 1.2) + rect(-47, -10, 7, 20, '#aab3c0', '#55607a', 1.5, 1.2)
    rnd = random.Random(3)
    b += ''.join(ellipse(rnd.uniform(-34, 24), rnd.uniform(-2, 2.4), rnd.uniform(3, 7), rnd.uniform(1.6, 3), '#b5562a', '#7d3515', 0.6, 0, None) for _ in range(13)) + ellipse(-43, 4, 3, 5, '#b5562a', '#7d3515', 0.6)
    return group(b, x, y, 1, -16)


def _pack(x, y):
    b = rect(-26, -20, 52, 40, '#fdf3e7', '#a8743a', 7, 1.4) + rect(-20, -14, 40, 28, 'none', '#dcbf9a', 4, 1, 'stroke-dasharray="3 2"')
    rnd = random.Random(5)
    b += ''.join(circle(rnd.uniform(-15, 15), rnd.uniform(-9, 10), rnd.uniform(1.2, 2.3), '#5a5f6b', 'none', 0) for _ in range(34))
    b += ''.join(path(f'M{u},-25 q-5,-5 0,-10 q5,-5 0,-10', 'none', '#e8803a', 2.2) for u in (-14, 0, 14))
    return group(b, x, y + 8)


def _shirt(x, y):
    b = path('M-14,-26 q14,10 28,0 L34,-14 L26,0 L18,-5 V28 H-18 V-5 L-26,0 L-34,-14Z', '#ffffff', '#5b6578', 1.6)
    b += path('M-9,8 q-3,-8 5,-9 q9,-2 9,5 q1,8 -6,8 q-6,1 -8,-4Z', '#efd9a0', '#d9bd75', 1, '3 2')
    return group(b + ''.join(path(f'M{u},{v - 4} l1.2,2.8 l2.8,1.2 l-2.8,1.2 l-1.2,2.8 l-1.2,-2.8 l-2.8,-1.2 l2.8,-1.2Z', '#7fb2f0', 'none', 0) for u, v in ((12, -6), (9, 18), (-12, -12))), x, y)


def fig_life():
    """생활 속 산화·환원"""
    b, w, gap = '', 158, 16
    for k, (f, t, u, v) in enumerate(((_apple, '갈변한 사과', '깎은 면의 성분이', '산소와 반응해 산화된다'), (_nail, '녹슨 못', '철이 산소, 물과 반응해', '산화 철이 된다'),
                                      (_pack, '손난로', '철 가루가 산화되면서', '열을 내보낸다'), (_shirt, '표백', '색을 내는 물질이 산화되거나', '환원되어 색이 사라진다'))):
        x = k * (w + gap)
        b += rect(x + 0.6, 0.6, w - 1.2, 82, ('#fdf6ea', '#f1f4f9', '#fff3e8', '#eef6fd')[k], '#ccd5e3', 8, 1.2) + f(x + w / 2, 43)
        b += T(x + w / 2, 101, t, 12.5, INK, weight=700) + T(x + w / 2, 118, u, 11.5, MUTED) + T(x + w / 2, 133, v, 11.5, MUTED)
    return svg(680, 138, b)


def _bridge(x, y):
    b = rect(-62, 8, 124, 7, '#d0473b', '#7d251c', 1, 1.2) + ''.join(rect(u - 5, 15, 10, 22, '#c9ced8', '#6b7385', 1, 1.1) for u in (-38, 38))
    b += path('M-62,8 Q-38,-40 0,8 M0,8 Q38,-40 62,8', 'none', '#d0473b', 4) + ''.join(line(u, 8, u, v, '#d0473b', 1.8) for u, v in ((-48, -7), (-38, -14), (-28, -15), (-16, -9), (16, -9), (28, -15), (38, -14), (48, -7)))
    b += path('M-66,34 q8,-5 16,0 t16,0 t16,0 t16,0 t16,0 t16,0 t16,0 t16,0', 'none', '#7fb2e0', 1.6)
    return group(b, x, y)


def _chain(x, y):
    """자전거 체인: 마디 다섯 개를 핀으로 잇는다."""
    b = ''.join(rect(u - 18, -7, 36, 14, '#c7cedb', '#4c5568', 7, 1.3) for u in (-24, 24)) + ''.join(rect(u - 19, -8.5, 38, 17, '#9da8ba', '#4c5568', 8.5, 1.3) for u in (-48, 0, 48))
    b += ''.join(circle(u, 0, 3.6, '#eef1f6', '#4c5568', 1.2) for u in (-58, -37, -11, 11, 37, 58))
    return group(b, x, y + 15, 1, -7) + path(f'M{x},{y - 34} l9,15 a8.5,8.5 0 1 1 -18,0Z', '#f6cf66', '#a87a1c', 1.3)


def _can(x, y):
    d, g = grad([(0, '#9aa4b5'), (0.3, '#f4f6fa'), (0.65, '#c3cbd8'), (1, '#8791a3')], 0, 0, 1, 0)
    b = d + path('M-22,-24 V22 a22,6 0 0 0 44,0 V-24Z', g, '#55607a', 1.3) + ellipse(0, -24, 22, 6, '#e6eaf1', '#55607a', 1.3) + ellipse(0, -24, 16, 4, 'none', '#8a94a6', 1)
    return group(b + ''.join(path(f'M-22,{v} a22,6 0 0 0 44,0', 'none', '#7c879a', 0.9) for v in (-10, 0, 10)), x, y + 2)


def _spoon(x, y):
    b = path('M-4,-6 C-8,-14 -14,-22 -10,-32 C-6,-40 6,-40 10,-32 C14,-22 8,-14 4,-6 L5,34 H-5Z', '#dfe4ec', '#55607a', 1.3) + ellipse(0, -24, 6, 9, '#f6f8fb', '#aab3c0', 1)
    f = path('M-3,-4 L-9,-14 V-36 M-3,-14 V-36 M3,-14 V-36 M3,-4 L9,-14 V-36', 'none', '#55607a', 2.4) + path('M-9,-15 q9,10 18,0', 'none', '#55607a', 2.4) + rect(-3, -8, 6, 42, '#dfe4ec', '#55607a', 2, 1.2)
    return group(b, x - 16, y, 1, -8) + group(f, x + 18, y, 1, 8)


def fig_rust():
    """철이 녹스는 것을 막는 방법"""
    b, w, gap = '', 158, 16
    for k, (f, t, u, v) in enumerate(((_bridge, '페인트칠', '다리에 페인트를 칠해', '산소와 물을 막는다'), (_chain, '기름칠', '자전거 체인에 기름을 발라', '산소와 물을 막는다'),
                                      (_can, '도금', '통조림 캔의 철 표면에', '주석을 얇게 입힌다'), (_spoon, '합금', '철에 크로뮴 등을 섞어', '잘 녹슬지 않게 한다'))):
        x = k * (w + gap)
        b += clip(x + 0.6, 0.6, w - 1.2, 82, rect(x, 0, w, 84, ('#eef6fd', '#f7f3ea', '#f1f4f9', '#f3f7f2')[k], 'none', 0, 0) + f(x + w / 2, 41), 8, '#ccd5e3')
        b += T(x + w / 2, 101, t, 12.5, INK, weight=700) + T(x + w / 2, 118, u, 11.5, MUTED) + T(x + w / 2, 133, v, 11.5, MUTED)
    return svg(680, 138, b)


# ── 예제 ──────────────────────────────────────────────────
def fig_ex_dryice():
    """드라이아이스 속에서 타는 마그네슘"""
    b = ''
    for x, on in ((6, True), (150, False)):
        b += path(f'M{x},40 H{x + 118} V104 H{x}Z', '#f3f8fd', '#8fa3bf', 1.4) + path(f'M{x},40 l8,-12 H{x + 126} L{x + 118},40 M{x + 126},28 V92 L{x + 118},104', '#e6eef8', '#8fa3bf', 1.4)
        b += path(f'M{x + 30},40 q29,44 58,0Z', '#dbe6f2', '#8fa3bf', 1.3)
        if on:
            b += ''.join(line(x + 59 + 13 * math.cos(math.radians(t)), 46 + 13 * math.sin(math.radians(t)), x + 59 + 26 * math.cos(math.radians(t)), 46 + 26 * math.sin(math.radians(t)), '#f0b92e', 1.7) for t in range(-180, 1, 20)) + circle(x + 59, 47, 12, '#fff3bf', '#f0c23a', 1) + circle(x + 59, 47, 6, '#ffffff', 'none', 0)
        else:
            rnd = random.Random(2)
            b += ''.join(circle(x + 59 + rnd.uniform(-1, 1) * (17 - v * 0.9), 45 + v, rnd.uniform(1.5, 2.6), c, ln, 0.6) for v in (0, 2, 4, 6, 8, 10) for c, ln in (('#ffffff', '#8a94a6'), ('#2c2e36', '#15161a')) for _ in range(3))
    b += T(65, 122, '마그네슘이 밝게 탄다', 11.5, INK) + T(209, 122, '흰색과 검은색 가루', 11.5, INK)
    b += T(65, 90, '드라이아이스', 11, MUTED) + T(209, 90, '드라이아이스', 11, MUTED)
    return svg(278, 128, b)


SPOT = ((17, 36), (17, 63), (40, 79), (76, 79), (99, 63), (99, 36))      # 비커(폭 116) 안 이온 여섯 개의 자리


def _solution(cx, top, metal, ions, fill, coat=None, plain=False, label=''):
    """금속판을 담근 수용액. ions = 이온 이름 여섯 개(없는 자리는 None)"""
    g, ly = beaker(cx, top, 116, 92, 0.8, fill)
    b = g + rect(cx - 10, top - 15, 20, 78, metal[0], metal[1], 1.5, 1.3) + (T(cx, top + 32, label, 12, INK, weight=700) if label else '')
    if coat:
        rnd = random.Random(6)
        b += ''.join(circle(cx + s * 10 + rnd.uniform(-1.4, 1.4), ly + 4 + 5.2 * k, rnd.uniform(2.1, 3.2), coat[0], coat[1], 0.7) for s in (-1, 1) for k in range(8))
    return b + ''.join(aq(cx - 58 + dx, top + dy, f, 11.5, plain=plain) for f, (dx, dy) in zip(ions, SPOT) if f)


def fig_ex_zinc():
    """아연판과 황산 구리(Ⅱ) 수용액"""
    s = 'SO4^2-'
    b = _solution(66, 26, MC['Zn'], ('Cu^2+', s, 'Cu^2+', s, 'Cu^2+', s), '#a9d6f7')
    b += _solution(212, 26, MC['Zn'], ('Zn^2+', s, 'Cu^2+', s, 'Zn^2+', s), '#dceefb', METAL_COAT)
    b += arrow(130, 74, 149, 74, MUTED, 2.2, 9) + T(66, 134, '넣은 직후', 11.5, INK) + T(212, 134, '시간이 지난 뒤', 11.5, INK) + T(82, 18, '아연판', 11.5, '#55607a', 'start', 700)
    return svg(278, 140, b)


METAL_COAT = ('#d9824f', '#8a4520')


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_flame():
    """겉불꽃과 속불꽃에서 가열한 구리판"""
    b = ''
    for x, c, t, u in ((38, MC['Cu'], '(가)', '붉은색'), (138, BLACK, '(나)', '검은색'), (238, MC['Cu'], '(다)', '붉은색')):
        b += plate(x, 44, 54, 26, c) + T(x, 20, t, 12, INK, weight=700) + T(x, 78, u, 11.5, INK)
    b += arrow(76, 44, 101, 44, INK, 1.8, 8) + arrow(176, 44, 201, 44, INK, 1.8, 8)
    for x, t, u in ((88, '겉불꽃', '산소 공급'), (188, '속불꽃', '산소 부족')):
        b += lamp(x, 134, 0.62) + T(x + 18, 122, t, 11.5, INK, 'start', 700) + T(x + 18, 136, u, 11, MUTED, 'start')
    return svg(276, 142, b)


def fig_q_acid():
    """마그네슘과 묽은 염산"""
    b = _solution(66, 26, MC['Mg'], ('H+', 'Cl-', 'H+', 'Cl-', 'H+', 'Cl-'), '#f4f7fb', plain=True)
    b += _solution(212, 26, MC['Mg'], ('Mg^2+', 'Cl-', None, 'Cl-', 'H+', 'Cl-'), '#f4f7fb', plain=True)
    b += bubbles(193, 50, 7, 34, 7, 3) + bubbles(225, 48, 7, 36, 7, 6)
    b += arrow(130, 74, 149, 74, INK, 1.8, 8) + T(66, 134, '넣은 직후', 11.5, INK) + T(212, 134, '시간이 지난 뒤', 11.5, INK)
    b += T(82, 18, '마그네슘', 11.5, INK, 'start') + T(276, 18, '수소 기체', 11.5, INK, 'end') + line(242, 23, 230, 50, GRAY, 1)
    return svg(278, 140, b)


def fig_q_furnace():
    """제철소에서 일어나는 두 반응"""
    b = ''
    for y, t, s in ((0, '(가)', '2C + O2 -> 2CO'), (52, '(나)', 'Fe2O3 + 3CO -> 2Fe + 3CO2')):
        b += rect(0.7, y + 0.7, 274, 42, '#f7f9fc', '#b7c4d8', 6, 1.2) + T(20, y + 27, t, 12.5, INK, weight=700) + eq(48 if y else 78, y + 27, s, 15, arrow_w=36)[0]
    return svg(276, 96, b)


def fig_q_ions():
    """금속 A와 B 이온"""
    A, B = 'A^2+', 'B+'
    m = ('#d9dee6', '#66718a')
    b = _solution(66, 26, m, (B, B, B, B, B, B), '#f4f7fb', plain=True, label='A') + _solution(212, 26, m, (A, None, B, B, None, A), '#f4f7fb', ('#8b94a5', '#4c5568'), True, 'A')
    b += arrow(130, 74, 149, 74, INK, 1.8, 8) + T(66, 134, '반응 전', 11.5, INK) + T(212, 134, '반응 후', 11.5, INK) + T(276, 18, '금속 B', 11.5, INK, 'end') + line(248, 23, 224, 54, GRAY, 1)
    return svg(278, 140, b)
