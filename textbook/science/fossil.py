"""지질시대의 생물과 화석 그림 도구 (통합과학2 Ⅰ-1에서 쓴다).

살아 있는 모습은 색을 넣고, 화석은 STONE 색으로 그린다(fossil=True). 모두 (x, y) = 가운데(발이 있는 동물은 발바닥), s = 배율이다.
시대 색 ERA: 선캄브리아시대 회갈색, 고생대 파랑, 중생대 초록, 신생대 주황. 그림·표·띠에서 같게 쓴다.

    python3 preview.py fossil      # 그림 도구를 한 장에 모아 보기
"""
import math

from draw import INK, T, arrow, circle, ellipse, group, line, path, poly, rect, smooth, svg
from geo import broadleaf, conifer

ERA = {'선캄브리아시대': ('#7a6a5a', '#ece6df'), '고생대': ('#2f6fb8', '#dfeafb'), '중생대': ('#2f8a57', '#dcf1e2'), '신생대': ('#d9742b', '#fdebd6')}
ERAS = tuple(ERA)
STONE = ('#cdbfa6', '#7a6a4e')          # 화석: 채우기, 선


def _c(fossil, f, d):
    return STONE if fossil else (f, d)


# ── 바다의 무척추동물 ─────────────────────────────────────
def trilobite(x, y, s=1.0, rot=0, fossil=False):
    """삼엽충 (위에서 본 모습). 길이 약 44"""
    f, d = _c(fossil, '#c99a63', '#6b4a30')
    m = '#b6a688' if fossil else '#b07f49'
    b = path('M-14,-7 C-15,-24 15,-24 14,-7 L15.5,3 L11.5,-5 H-11.5 L-15.5,3Z', f, d, 1.1)
    b += path('M-11.5,-5 H11.5 C11.5,4 9,11 6.5,14.5 H-6.5 C-9,11 -11.5,4 -11.5,-5Z', f, d, 1)
    for k in range(7):
        yy = -2.6 + 2.5 * k
        w = 11.3 - 0.13 * k * k
        b += path(f'M{-w:.1f},{yy + 1.2:.1f} Q0,{yy - 1.6:.1f} {w:.1f},{yy + 1.2:.1f}', 'none', d, 0.75)
    b += path('M-6.5,14.5 H6.5 C6,19.5 3,22 0,22 C-3,22 -6,19.5 -6.5,14.5Z', f, d, 1)
    b += path('M-4.4,-5 L-3,14.5 L-1.4,20 H1.4 L3,14.5 L4.4,-5Z', m, d, 0.7) + ellipse(0, -11.5, 5, 6.2, m, d, 0.8)
    for sx in (-1, 1):
        b += ellipse(9 * sx, -11.5, 2, 3, '#4a3a28', 'none', 0, 14 * sx)
    return group(b, x, y, s, rot)


def ammonite(x, y, s=1.0, fossil=False, rot=0, left=False):
    """암모나이트: 나선 껍데기(반지름 약 17). 살아 있는 모습은 입구에 다리와 눈을 그린다."""
    f, d = _c(fossil, '#e3b98a', '#8a5a2c')
    b = ''
    if not fossil:
        for k, (dx, dy) in enumerate(((24, 2), (26, 6), (25, 10), (22, 14))):
            b += path(f'M11,{6 + k * 2} Q{16 + k},{2 + k * 3} {dx},{dy}', 'none', '#c9736a', 2)
        b += path('M6,2 C12,0 18,2 18,7 C18,13 12,16 6,14Z', '#e9a49b', '#b0554c', 0.9) + circle(14, 6, 1.7, '#ffffff', INK, 0.8)
    # 로그 나선: 바깥 지름이 한 바퀴에 약 2.1배씩 커진다
    g = math.log(2.1) / (2 * math.pi)
    R = lambda t: 17 * math.exp(-g * t)
    P = lambda r, t: (r * math.cos(t + 0.55), r * math.sin(t + 0.55) * -1)
    outer = [P(R(t), -t) for t in [k * 0.16 for k in range(int(4 * math.pi / 0.16))]]
    b += path('M' + 'L'.join(f'{a:.1f},{c:.1f}' for a, c in [P(R(t), -t) for t in [k * 0.12 for k in range(53)]]) + 'Z', f, d, 1)
    b += path('M' + 'L'.join(f'{a:.1f},{c:.1f}' for a, c in outer), 'none', d, 1.1)
    for k in range(34):
        t = 0.05 + k * 0.29
        r1, r2 = R(t), R(t + 2 * math.pi)
        p, q = P(r1 * 0.97, -t), P(r2 + (r1 - r2) * 0.24, -t)
        b += line(round(p[0], 1), round(p[1], 1), round(q[0], 1), round(q[1], 1), d, 0.65)
    if left:
        b = f'<g transform="scale(-1 1)">{b}</g>'
    return group(b, x, y, s, rot)


def nummulite(x, y, s=1.0, fossil=False):
    """화폐석: 동전처럼 둥글고 납작한 껍데기 (반지름 약 9)"""
    f, d = _c(fossil, '#f3e2bd', '#9a7a3a')
    b = circle(0, 0, 9, f, d, 1.1)
    pts = []
    for k in range(120):
        t = k * 0.2
        r = 0.6 + 7.6 * k / 119
        pts.append((r * math.cos(t), r * math.sin(t)))
    b += path('M' + 'L'.join(f'{a:.1f},{c:.1f}' for a, c in pts), 'none', d, 0.7)
    for k in range(20):
        a = 2 * math.pi * k / 20
        b += line(round(5 * math.cos(a), 1), round(5 * math.sin(a), 1), round(8.8 * math.cos(a + 0.12), 1), round(8.8 * math.sin(a + 0.12), 1), d, 0.5)
    return group(b, x, y, s)


def fusulinid(x, y, s=1.0, rot=0, fossil=False):
    """방추충: 가운데가 볼록한 실패 모양 (길이 약 26)"""
    f, d = _c(fossil, '#eadfc6', '#8a7648')
    b = path('M-13,0 C-8,-7.5 8,-7.5 13,0 C8,7.5 -8,7.5 -13,0Z', f, d, 1.1)
    for q in (0.72, 0.42):
        b += path(f'M-13,0 C-8,{-7.5 * q:.1f} 8,{-7.5 * q:.1f} 13,0 C8,{7.5 * q:.1f} -8,{7.5 * q:.1f} -13,0', 'none', d, 0.6)
    for k in range(-3, 4):
        h = 5.4 - 0.33 * k * k
        b += path(f'M{k * 3},{-h:.1f} Q{k * 3 + 1.2},0 {k * 3},{h:.1f}', 'none', d, 0.5)
    return group(b, x, y, s, rot)


def clam(x, y, s=1.0, fossil=False, rot=0):
    """조개 (폭 약 26)"""
    f, d = _c(fossil, '#f0d3b2', '#9a6b3a')
    b = path('M0,9 C-6,9 -14,2 -13,-3 C-11,-11 11,-11 13,-3 C14,2 6,9 0,9Z', f, d, 1.1)
    for k in range(-3, 4):
        b += path(f'M0,8.4 Q{k * 2.6:.1f},0 {k * 3.7:.1f},{-8.2 + 0.42 * k * k:.1f}', 'none', d, 0.7)
    return group(b, x, y, s, rot)


def coral(x, y, s=1.0, c='#e58a86', d='#b0524e'):
    """산호 (x, y) = 밑동, 높이 약 30"""
    seg = ['M0,0 V-12', 'M0,-8 C-3,-14 -9,-14 -10,-22', 'M0,-10 C2,-18 9,-16 10,-26', 'M0,-12 C-1,-20 1,-24 0,-31', 'M-7,-15 C-11,-16 -14,-17 -15,-21', 'M7,-18 C11,-18 14,-20 15,-23']
    b = ''.join(path(q, 'none', d, 5.6, extra='stroke-linecap="round"') for q in seg)
    b += ''.join(path(q, 'none', c, 3.9, extra='stroke-linecap="round"') for q in seg)
    return group(b, x, y, s)


def stromatolite(x, y, s=1.0, fossil=False):
    """스트로마톨라이트: 남세균이 만든 층 모양의 구조. (x, y) = 밑바닥 가운데, 폭 약 44"""
    f = ('#b9ab92', '#d3c7b0') if not fossil else ('#cdbfa6', '#e0d6c2')
    d = '#6d5f48'
    b = ''
    for k in range(6):
        q = 1 - k * 0.15
        b += path(f'M{-22 * q:.1f},0 C{-23 * q:.1f},{-24 * q:.1f} {23 * q:.1f},{-24 * q:.1f} {22 * q:.1f},0Z', f[k % 2], d, 0.8)
    return group(b, x, y, s)


def ediacaran(x, y, s=1.0, kind='oval'):
    """에디아카라 생물. kind = 'oval'(납작한 타원), 'frond'(잎 모양), 'jelly'(해파리 모양)"""
    if kind == 'oval':
        f, d = '#c9a3c6', '#7d5580'
        b = ellipse(0, 0, 13, 9, f, d, 1.1) + line(-12, 0, 12, 0, d, 0.9)
        for k in range(-5, 6):
            xx = 2.2 * k
            h = 9 * math.sqrt(max(0, 1 - (xx / 13) ** 2))
            b += line(xx, 0, round(xx * 1.12, 1), round(-h * 0.95, 1), d, 0.6) + line(xx, 0, round(xx * 1.12, 1), round(h * 0.95, 1), d, 0.6)
    elif kind == 'frond':
        f, d = '#a9c3a0', '#5a7a52'
        b = line(0, 0, 0, -8, d, 2.2) + path('M0,-6 C-10,-12 -8,-30 0,-38 C8,-30 10,-12 0,-6Z', f, d, 1.1) + line(0, -7, 0, -36, d, 0.9)
        for k in range(6):
            yy = -11 - 4 * k
            w = (6.8, 7.4, 7.2, 6.2, 4.6, 2.8)[k]
            b += line(0, yy, -w, yy - 4, d, 0.7) + line(0, yy, w, yy - 4, d, 0.7)
    else:
        f, d = '#d7e3f7', '#6f86b8'
        b = ''.join(path(f'M{k * 3},1 q{(-2, 2)[k % 2]},5 0,10 q{(2, -2)[k % 2]},4 0,7', 'none', d, 0.9) for k in range(-2, 3))
        b += path('M-11,2 C-11,-12 11,-12 11,2 Q0,5.5 -11,2Z', f, d, 1.1)
    return group(b, x, y, s)


def armored_fish(x, y, s=1.0, left=False):
    """갑주어: 머리와 앞몸이 딱딱한 판으로 덮인 물고기 (길이 약 60)"""
    b = path('M-10,-7 C-20,-6 -26,-3 -33,-1 L-40,-11 L-38,0 L-40,8 L-31,3 C-24,6 -18,8 -10,8Z', '#a9bccd', '#4d6478', 1)
    b += path('M-22,-6 L-14,-14 L-6,-8Z', '#8ea5ba', '#4d6478', 0.9)
    b += path('M-12,-9 C-4,-14 10,-13 18,-7 C22,-3 22,3 18,6 C10,11 -4,12 -12,9 Q-8,0 -12,-9Z', '#8a93a3', '#474f5e', 1.2)
    b += path('M4,-11.6 Q0,0 4,10.6 M4,-1 Q12,0 21,-1', 'none', '#474f5e', 0.9) + circle(12.5, -4.5, 2.2, '#ffffff', INK, 0.8) + circle(13, -4.5, 1, INK, 'none', 0)
    b += path('M-2,8 L-10,16 L4,10Z', '#8ea5ba', '#4d6478', 0.9)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


# ── 식물 ──────────────────────────────────────────────────
def frond(x, y, L=40, a=-60, bend=30, c='#4f9a54', w=1.6, leaf=6.0, n=9):
    """고사리 잎 하나: 휘어지는 줄기 양쪽에 작은 잎이 줄지어 달린다. a = 처음 방향(도), bend = 끝까지 휘는 각도"""
    b, px, py = '', x, y
    pts = [(px, py)]
    for k in range(n):
        t = math.radians(a + bend * k / (n - 1))
        px += L / n * math.cos(t)
        py += L / n * math.sin(t)
        pts.append((px, py))
        q = leaf * (1 - 0.75 * k / n)
        for sg in (-1, 1):
            u = t + sg * math.radians(62)
            b += line(round(px, 1), round(py, 1), round(px + q * math.cos(u), 1), round(py + q * math.sin(u), 1), c, round(w * 1.25, 2))
    return path('M' + 'L'.join(f'{p:.1f},{q:.1f}' for p, q in pts), 'none', c, w) + b


def fern(x, y, s=1.0, fossil=False):
    """고사리. (x, y) = 밑동"""
    c = STONE[1] if fossil else '#3f8a4a'
    b = frond(0, 0, 36, -100, -34, c) + frond(0, 0, 40, -84, 8, c) + frond(0, 0, 36, -66, 38, c)
    return group(b, x, y, s)


def tree_fern(x, y, h=80, f='#4f9a54'):
    """고생대의 숲을 이룬 커다란 양치식물. (x, y) = 밑동"""
    u = h / 80
    b = path('M-4,0 L-2.4,-58 H2.4 L4,0Z', '#8a6b4a', '#5e452c', 1)
    for k in range(8):
        yy = -6 - 6.5 * k
        b += path(f'M{-3.6 + 0.14 * k:.1f},{yy} l3.6,-3 l3.6,3', 'none', '#5e452c', 0.7)
    for a, bd, L in ((-172, -58, 30), (-150, -52, 33), (-120, -34, 32), (-90, 0, 28), (-60, 34, 32), (-30, 52, 33), (-8, 58, 30)):
        b += frond(0, -58, L, a, bd, f, 1.5, 5.4, 8)
    return group(b, x, y, u)


def flower(x, y, s=1.0, c='#f08bb0'):
    b = line(0, 0, 0, -12, '#4f9a54', 1.4) + path('M0,-4 q5,-5 7,-1 q-3,3 -7,1Z', '#79bd6d', '#4f9a54', 0.6)
    for k in range(5):
        a = math.radians(72 * k - 90)
        b += circle(round(3.2 * math.cos(a), 1), round(-14 + 3.2 * math.sin(a), 1), 2.4, c, '#c25a84', 0.5)
    return group(b + circle(0, -14, 1.8, '#f6d04a', 'none', 0), x, y, s)


# ── 곤충, 척추동물 ────────────────────────────────────────
def dragonfly(x, y, s=1.0, rot=0):
    """고생대의 커다란 잠자리 (날개 폭 약 50)"""
    b = ''
    for sx in (-1, 1):
        b += ellipse(13 * sx, -4, 13, 3.2, '#e3eefb', '#6f86b8', 0.8, -14 * sx, extra='opacity="0.9"') + ellipse(12 * sx, 3, 12, 3.2, '#e3eefb', '#6f86b8', 0.8, 12 * sx, extra='opacity="0.9"')
    b += ellipse(0, -3, 2.6, 6, '#8a6a3a', '#4f3a1c', 0.8) + rect(-1.3, 2, 2.6, 22, '#a8824a', '#4f3a1c', 1.3, 0.7) + circle(0, -10, 3, '#5f7a3a', '#33461c', 0.8)
    return group(b, x, y, s, rot)


def amphibian(x, y, s=1.0, left=False):
    """초기의 양서류 (길이 약 76, 발바닥이 y)"""
    f, d = '#8fae6a', '#4a6232'
    b = ''
    for lx in (-6, 20):
        b += path(f'M{lx},-9 q-4,5 -7,7 h-5 M{lx - 7},-2 h6', 'none', d, 3)
    b += path('M-42,-4 C-32,-9 -22,-15 -8,-17 C6,-19 14,-18 20,-18 C28,-20 38,-16 39,-11 C39,-7 30,-6 22,-6 C10,-4 -4,-4 -14,-5 C-26,-6 -34,-5 -42,-4Z', f, d, 1.2)
    for lx in (0, 27):
        b += path(f'M{lx},-9 q5,4 3,8 h6 M{lx + 3},-1 h-5', 'none', d, 3.2)
    b += circle(31, -15, 1.7, '#ffffff', INK, 0.8) + path('M39,-10.6 Q33,-9 28,-10', 'none', d, 0.9)
    for p, q in ((-20, -11), (-10, -13), (2, -14), (12, -14), (-3, -9), (9, -9)):
        b += circle(p, q, 1.5, '#6f8f4a', 'none', 0)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def sauropod(x, y, s=1.0, left=False, f='#8fb58a', d='#3f6645'):
    """목이 긴 공룡 (폭 약 118, 높이 약 62)"""
    b = ''
    for lx in (-12, 13):
        b += path(f'M{lx},-18 L{lx + 1},0 h7 L{lx + 9},-18Z', d, 'none', 0)
    b += path('M-64,-5 C-48,-11 -36,-22 -24,-29 C-12,-39 8,-39 18,-31 C27,-27 31,-40 36,-52 C38,-60 47,-62 51,-57 C54,-55 53,-51 50,-50.5 '
              'C46,-49.5 44,-49 42,-45 C38,-33 34,-18 23,-13 L23,0 H15 L14,-11 C6,-9 -4,-9 -10,-11 L-11,0 H-19 L-21,-14 C-32,-14 -48,-7 -64,-5Z', f, d, 1.3)
    b += circle(46, -56.5, 1.2, INK, 'none', 0) + path('M53,-52.6 Q50,-51.6 47,-52.6', 'none', d, 0.8)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def theropod(x, y, s=1.0, left=False, f='#c98a5a', d='#7a4524'):
    """두 발로 걷는 육식 공룡 (폭 약 96, 높이 약 56)"""
    b = path('M-10,-26 C-8,-16 -14,-12 -12,-7 L-15,0 H-6 L-5,-3 L-9,-4 L-6,-10 C0,-14 2,-20 0,-28Z', d, 'none', 0)
    b += path('M-50,-31 C-36,-35 -22,-37 -8,-38 C4,-38 10,-45 17,-51 C22,-57 36,-58 43,-53 C48,-51 48,-46 44,-44.5 L41,-45 L39,-43.5 L36,-45 L34,-43.5 L31,-45 L27,-42 '
              'C32,-41 37,-41 40,-41 C40,-39 34,-37.5 27,-38 C22,-37 20,-31 15,-26 C10,-20 0,-17 -8,-20 C-20,-26 -34,-28 -50,-31Z', f, d, 1.2)
    b += path('M-9,-27 C-2,-28 9,-23 6,-14 C5,-10 1,-9 2,-5 L0,0 H11 V-2.6 L6,-4 L8,-10 C14,-14 14,-27 5,-31Z', f, d, 1.1)
    b += path('M16,-29 q6,1 7,5 M15,-27 q3,3 3,6', 'none', d, 2) + circle(33, -52, 1.5, '#ffffff', INK, 0.8)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def pterosaur(x, y, s=1.0, f='#b89aa6', d='#6a4a5a'):
    """익룡 (날개 폭 약 90)"""
    b = path('M0,2 C-8,-12 -26,-18 -45,-10 C-36,-8 -28,-4 -22,2 C-16,0 -10,2 -6,7 L0,10 L6,7 C10,2 16,0 22,2 C28,-4 36,-8 45,-10 C26,-18 8,-12 0,2Z', f, d, 1.1)
    b += path('M-3,3 C-3,-5 3,-5 3,3 L2,10 L0,14 L-2,10Z', '#cfb3bd', d, 0.9) + path('M-2,-3 L-6,-10 L1,-6 L12,-4 L2,-1Z', '#cfb3bd', d, 0.9)
    return group(b, x, y, s)


def archaeopteryx(x, y, s=1.0, fossil=False):
    """시조새: 깃털 날개와 긴 꼬리, 부리의 이빨 (폭 약 66)"""
    f, d = _c(fossil, '#6f8fb8', '#33476a')
    w = '#b6a688' if fossil else '#4f6f9c'
    b = path('M-10,-2 C-20,0 -30,3 -40,2 L-42,6 L-38,8 C-28,9 -18,7 -8,5Z', w, d, 0.9)
    for k in range(7):
        b += line(-13 - 4 * k, 0.5 + 0.35 * k, -16 - 4 * k, 6.4 + 0.2 * k, d, 0.6)
    b += path('M-12,3 C-8,-7 6,-9 13,-7 C15,-14 23,-15 25,-10 L33,-8.6 L25,-7 C22,-2 18,3 10,6 C2,9 -8,8 -12,3Z', f, d, 1.1)
    b += path('M2,-4 C-4,-16 -14,-24 -26,-27 C-24,-22 -25,-20 -22,-17 L-24,-15 L-18,-12 L-20,-9 L-13,-6 L-14,-3 L-6,0Z', w, d, 0.9)
    b += line(3, 7, 1, 14, d, 1.4) + line(9, 6, 10, 14, d, 1.4) + path('M-2,14 h6 M7,14 h6', 'none', d, 1.2)
    b += circle(21, -10.6, 1.2, '#ffffff', INK, 0.7)
    return group(b, x, y, s)


def mammoth(x, y, s=1.0, left=False):
    """매머드 (폭 약 86, 높이 약 52)"""
    f, d, h = '#a8784c', '#5e3d20', '#8a5c34'
    b = ''
    for lx in (-20, 8):
        b += path(f'M{lx},-14 L{lx + 1},0 h9 L{lx + 11},-14Z', h, d, 0.8)
    b += path('M-34,-3 C-38,-20 -34,-36 -18,-41 C-6,-45 4,-46 9,-43 C13,-54 28,-53 32,-42 C35,-34 34,-27 35,-19 C36,-10 41,-6 45,-10 L48,-7 C42,1 31,-1 29,-12 '
              'C28,-18 27,-22 23,-24 C21,-18 20,-14 18,-12 L18,0 H8 L7,-9 C0,-6 -9,-6 -14,-9 L-14,0 H-25 L-27,-9 C-30,-8 -32,-6 -34,-3Z', f, d, 1.3)
    b += path('M27,-26 C30,-12 46,-10 52,-24', 'none', d, 5) + path('M27,-26 C30,-12 46,-10 52,-24', 'none', '#fbf3df', 3.2)
    b += path('M14,-38 C9,-36 8,-26 13,-23 C18,-24 19,-34 14,-38Z', h, d, 1) + circle(26, -37, 1.4, INK, 'none', 0)
    for k in range(11):
        xx = -28 + 4 * k
        b += line(xx, -11 + (k % 2) * 2, xx - 1.4, -4 + (k % 3), d, 0.8)
    for p, q in ((-24, -30), (-16, -35), (-6, -37), (2, -36), (-20, -22), (-10, -26), (0, -27)):
        b += line(p, q, p - 1.5, q + 5, d, 0.8)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def shrew(x, y, s=1.0, left=False, f='#a98a6a', d='#5e452c'):
    """공룡 시대에 살던 작은 포유류 (길이 약 52, 발바닥이 y)"""
    b = path('M-15,-6 C-22,-3 -27,-8 -33,-4', 'none', d, 1.8) + path('M-9,-2 l-2,2 h4 M6,-2 l-1,2 h4', 'none', d, 1.6)
    b += path('M-16,-5 C-17,-15 -5,-18 4,-15 C10,-14 15,-10 20,-6.5 C18,-3.5 12,-2 6,-1.6 C0,-0.6 -12,0 -16,-5Z', f, d, 1.1)
    b += circle(6.5, -14.5, 3, f, d, 1) + circle(12.5, -8.6, 1.2, INK, 'none', 0) + circle(19.6, -6.4, 1.1, INK, 'none', 0) + path('M16,-6 l5,-3 M16,-5 l6,1', 'none', d, 0.5)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def bat(x, y, s=1.0, f='#7d6b8a', d='#43364f'):
    """박쥐 (날개 폭 약 56)"""
    b = path('M0,-3 C-7,-11 -16,-13 -28,-10 C-25,-5 -26,1 -23,5 C-19,1 -15,2 -12,7 C-8,3 -4,4 0,9 C4,4 8,3 12,7 C15,2 19,1 23,5 C26,1 25,-5 28,-10 C16,-13 7,-11 0,-3Z', f, d, 1)
    b += path('M-3,-8 L-3.6,-13 L0,-10 L3.6,-13 L3,-8Z', f, d, 0.9) + ellipse(0, -2, 3.6, 7, f, d, 0.9) + circle(-1.4, -6, 0.7, '#ffffff', 'none', 0) + circle(1.4, -6, 0.7, '#ffffff', 'none', 0)
    return group(b, x, y, s)


def horse(x, y, s=1.0, left=False, f='#b98a5a', d='#5e3f22'):
    """말 (폭 약 74, 높이 약 58)"""
    b = ''
    for q in ('M-14,-18 L-17,0 h4 L-8,-17Z', 'M12,-18 L14,0 h4 L18,-18Z'):
        b += path(q, d, 'none', 0)
    b += path('M-22,-32 C-30,-31 -32,-18 -29,-9', 'none', d, 3)
    b += path('M-23,-31 C-14,-36 2,-33 13,-34 C19,-39 22,-47 27,-53 L28,-58 L31,-54 C36,-51 41,-45 43,-41 C42,-38 38,-37.5 35,-39 C31,-39 29,-35 27,-29 C26,-24 24,-20 20,-17 '
              'L23,0 h-4.6 L14,-15 C4,-13 -6,-13 -12,-16 L-20,-10 L-22,0 h-4.6 L-24.4,-12 C-27,-18 -27,-27 -23,-31Z', f, d, 1.1)
    b += path('M27,-53 C22,-50 18,-42 13,-34', 'none', d, 3.2) + circle(34, -47, 1.1, INK, 'none', 0)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def giant_mammal(x, y, s=1.0, left=False, f='#a9a094', d='#5b5348'):
    """신생대에 살았던 가장 큰 육상 포유류: 뿔 없는 코뿔소 무리 (폭 약 100, 높이 약 78)"""
    b = ''
    for q in ('M-24,-28 L-25,0 h9 L-13,-26Z', 'M14,-28 L15,0 h9 L25,-28Z'):
        b += path(q, d, 'none', 0)
    b += path('M-39,-46 C-26,-54 0,-54 16,-54 C24,-58 32,-66 40,-73 L42,-77 L45,-73 C52,-71 58,-65 59,-61 C58,-57 52,-56 46,-58 C41,-56 38,-46 32,-38 C31,-32 30,-28 28,-24 '
              'L30,0 h-9.6 L16,-21 C4,-18 -8,-18 -20,-22 L-28,-16 L-29,0 h-9.6 L-39,-20 C-44,-28 -44,-40 -39,-46Z', f, d, 1.2)
    return group((f'<g transform="scale(-1 1)">{b + circle(49, -66, 1.3, INK, "none", 0)}</g>' if left else b + circle(49, -66, 1.3, INK, 'none', 0)), x, y, s)


def turtle(x, y, s=1.0, f='#7fa06a', d='#3f5a34'):
    """거북 (폭 약 44)"""
    b = path('M-12,-5 l-5,5 h7 M10,-5 l3,5 h6', 'none', d, 3) + path('M15,-9 C20,-14 27,-13 27,-9 C27,-6 21,-5 15,-5Z', '#a9bf8a', d, 1)
    b += path('M-19,-5 C-18,-20 14,-22 17,-5Z', f, d, 1.1) + path('M-11,-5 L-7,-15 M1,-5 L1,-17 M9,-15 L11,-5 M-15,-10 H15', 'none', d, 0.8) + circle(23, -10, 0.9, INK, 'none', 0)
    return group(b, x, y, s)


def asteroid(x, y, s=1.0, rot=0):
    """불꼬리를 끌며 떨어지는 소행성. (x, y) = 소행성의 가운데, 꼬리는 rot=0일 때 왼쪽 위로 뻗는다."""
    b = path('M-9,2 C-26,-14 -46,-30 -66,-42 C-46,-36 -20,-24 3,-10Z', '#ffd98a', 'none', 0, extra='opacity="0.75"') + path('M-7,3 C-20,-9 -32,-20 -46,-30 C-30,-23 -14,-15 4,-8Z', '#ff9a4a', 'none', 0, extra='opacity="0.85"')
    b += path('M-9,-3 C-8,-9 0,-11 6,-8 C11,-5 11,3 7,7 C2,11 -6,10 -9,5Z', '#7a6656', '#43352a', 1.1) + circle(-2, -2, 2.2, '#5e4c3e', 'none', 0) + circle(4, 3, 1.7, '#5e4c3e', 'none', 0) + circle(2, -5, 1.2, '#5e4c3e', 'none', 0)
    return group(b, x, y, s, rot)


def footprint(x, y, s=1.0, rot=0, c='#8a7656', edge='#5e4e34'):
    """세 발가락 공룡 발자국 (길이 약 24)"""
    b = path('M-3,10 C-6,6 -5,2 -7,-1 C-10,-5 -13,-7 -12,-10 C-9,-11 -6,-6 -4,-4 C-4,-9 -3,-14 0,-15 C3,-14 4,-9 4,-4 C6,-6 9,-11 12,-10 C13,-7 10,-5 7,-1 C5,2 6,6 3,10 C1,12 -1,12 -3,10Z', c, edge, 0.9)
    return group(b, x, y, s, rot)


def bone(x, y, s=1.0, rot=0):
    b = path('M-11,-2 C-15,-6 -19,-2 -16,0 C-19,2 -15,6 -11,2 H11 C15,6 19,2 16,0 C19,-2 15,-6 11,-2Z', STONE[0], STONE[1], 1)
    return group(b, x, y, s, rot)


def fig_sheet():
    """도구를 한 장에 모아 보기 (preview.py fossil)"""
    it = [('삼엽충', trilobite(40, 40)), ('삼엽충 화석', trilobite(110, 40, fossil=True)), ('암모나이트', ammonite(180, 40)), ('암모나이트 화석', ammonite(250, 40, fossil=True)),
          ('화폐석', nummulite(320, 40)), ('방추충', fusulinid(390, 40)), ('조개', clam(460, 40)), ('산호', coral(530, 56)), ('스트로마톨라이트', stromatolite(610, 54)),
          ('에디아카라', ediacaran(40, 130)), ('잎 모양', ediacaran(110, 150, kind='frond')), ('해파리', ediacaran(180, 125, kind='jelly')), ('갑주어', armored_fish(270, 130)),
          ('고사리', fern(360, 150)), ('양치식물 숲', tree_fern(450, 156, 84)), ('잠자리', dragonfly(540, 125)), ('꽃', flower(610, 150, 1.6)),
          ('양서류', amphibian(60, 232)), ('용각류', sauropod(190, 236)), ('수각류', theropod(320, 236)), ('익룡', pterosaur(430, 210)), ('시조새', archaeopteryx(540, 215)), ('발자국', footprint(630, 215)),
          ('매머드', mammoth(70, 330)), ('소나무', conifer(180, 330, 60)), ('넓은잎나무', broadleaf(250, 330, 60)), ('뼈', bone(330, 310)), ('고사리 화석', fern(420, 330, fossil=True)), ('시조새 화석', archaeopteryx(540, 310, fossil=True)),
          ('작은 포유류', shrew(50, 430)), ('박쥐', bat(140, 415)), ('말', horse(240, 436)), ('뿔 없는 코뿔소', giant_mammal(360, 436)), ('거북', turtle(470, 430, 1.2)), ('소행성', asteroid(600, 425))]
    xs = [40, 110, 180, 250, 320, 390, 460, 530, 610, 40, 110, 180, 270, 360, 450, 540, 610, 60, 190, 320, 430, 540, 630, 70, 180, 250, 330, 420, 540, 50, 140, 240, 360, 470, 590]
    ys = [76] * 9 + [172] * 8 + [252] * 6 + [348] * 6 + [452] * 6
    return svg(680, 460, ''.join(g + T(a, b, s, 10) for (s, g), a, b in zip(it, xs, ys)))
