"""생태계 그림: 달팽이, 바나나, 메뚜기, 개구리, 뱀, 매, 사슴, 곰, 버섯 등과 작은 생태계 풍경.

좌표 (x, y)는 따로 적지 않으면 발밑(땅)의 가운데이고, s는 크기의 배율이다. left=True이면 왼쪽을 본다.
"""
import math

from draw import INK, RED, T, circle, ellipse, group, line, mix, path, poly, rect, svg


def _flip(b, left):
    return f'<g transform="scale(-1 1)">{b}</g>' if left else b


# ── 식물, 버섯 ────────────────────────────────────────────
def banana(x, y, s=1.0, c='#7cba63', sick=False, fruit=True):
    """바나나나무 (높이 약 62). sick = 병들어 잎이 시든 모습"""
    f, d = ('#c9a765', '#8a6a34') if sick else (c, mix(c, '#1f4a1c', 0.55))
    t = ('#c9bd94', '#8a7a4c') if sick else ('#c5d59a', '#74904a')
    b = poly([(-4.4, 0), (4.4, 0), (3, -36), (-3, -36)], t[0], t[1], 1) + path('M-1.5,-2 V-34 M1.6,-2 V-34', 'none', t[1], 0.5)
    if sick:
        for q in ('M0,-36 C-12,-42 -21,-32 -20,-12 C-15,-24 -9,-31 0,-34Z', 'M0,-36 C12,-42 21,-32 20,-12 C15,-24 9,-31 0,-34Z', 'M0,-36 C-7,-40 -13,-28 -11,-6 C-7,-18 -4,-28 0,-34Z', 'M0,-36 C7,-40 13,-28 11,-6 C7,-18 4,-28 0,-34Z'):
            b += path(q, f, d, 0.9)
        return group(b, x, y, s)
    for q in ('M0,-35 C-12,-40 -26,-38 -31,-22 C-23,-29 -11,-31 0,-34Z', 'M0,-35 C12,-40 26,-38 31,-22 C23,-29 11,-31 0,-34Z', 'M0,-35 C-8,-50 -22,-56 -32,-46 C-22,-46 -10,-41 0,-34Z', 'M0,-35 C8,-50 22,-56 32,-46 C22,-46 10,-41 0,-34Z',
              'M0,-35 C-7,-48 -7,-60 1,-66 C6,-58 5,-46 0,-34Z'):
        b += path(q, f, d, 0.9)
    if fruit:
        for k, (dx, dy) in enumerate(((5, -30), (8.5, -28), (6, -24), (9.5, -22))):
            b += path(f'M{dx},{dy} q4,3 1,8 q-3,1 -3,-1 q2,-3 2,-7Z', '#f6d04a', '#a8821a', 0.7)
    return group(b, x, y, s)


def mushroom(x, y, s=1.0, c='#c8875a'):
    b = path('M-4,0 L-3,-15 L3,-15 L4,0Z', '#f5efe3', '#8a6a3a', 1.1) + path('M-16,-13 C-16,-31 16,-31 16,-13Z', c, mix(c, '#3a200e', 0.5), 1.2)
    return group(b + ''.join(circle(p, q, r, '#f5efe3', 'none', 0) for p, q, r in ((-6, -21, 2), (5, -23, 1.8), (10, -16, 1.4))), x, y, s)


def bush(x, y, s=1.0, f='#9bcb82', d='#4f8f45'):
    return group(path('M-16,0 C-22,-6 -17,-13 -11,-12 C-9,-20 3,-21 5,-14 C12,-18 20,-10 15,-4 C16,-1 14,0 12,0Z', f, d, 1), x, y, s)


def tall_grass(x, y, s=1.0, c='#5f9a45'):
    return group(''.join(path(f'M{dx},0 Q{dx + q},-9 {dx + q * 2.4:.1f},-{h}', 'none', c, 1.5) for dx, q, h in ((-6, -2, 13), (-3, -0.8, 18), (0, 0.4, 20), (3, 1.4, 17), (6, 2.6, 12))), x, y, s)


# ── 무척추동물 ────────────────────────────────────────────
SNAIL = {'노랑': ('#f2d467', None), '줄무늬': ('#f2d467', '#6b4a26'), '분홍': ('#e8a593', None), '분홍 줄': ('#e8a593', '#6b3a34'), '갈색': ('#a9764a', None), '한 줄': ('#f6e7b4', '#7a4a26')}


def snail(x, y, s=1.0, kind='노랑', left=False, plain=None):
    """달팽이: 껍데기의 색과 줄무늬가 여러 가지이다(SNAIL). plain = 문제용 (껍데기 색, 줄 색)"""
    f, band = plain or SNAIL[kind]
    body, d = ('#e4dcc8', '#7d705a') if plain is None else ('#ffffff', INK)
    b = path('M-23,0 C-17,-4 -8,-5 3,-5 C10,-5 12,-9 13,-13 C15,-18 22,-17 22,-12 C22,-5 18,0 9,0Z', body, d, 1)
    b += path('M16,-15 L14.6,-22 M20,-14.6 L22,-21.4', 'none', d, 1) + circle(14.5, -22.6, 1.3, d, 'none', 0) + circle(22.2, -22, 1.3, d, 'none', 0)
    cx, cy, R = -4, -14, 12
    b += circle(cx, cy, R, f, 'none', 0)
    if band:
        for r in ((8.6,) if kind == '한 줄' else (10, 7.2, 4)):
            b += circle(cx, cy, r, 'none', band, 1.7 if r > 5 else 1.4)
    pts = [(cx + R * (1 - t / 2.35) * math.cos(2 * math.pi * t - 0.4), cy + R * (1 - t / 2.35) * math.sin(2 * math.pi * t - 0.4)) for t in [k / 24 for k in range(0, 54)]]
    dk = INK if plain else mix(f, '#3a2412', 0.6)
    b += circle(cx, cy, R, 'none', dk, 1.1) + path('M' + ' L'.join(f'{p:.1f},{q:.1f}' for p, q in pts), 'none', dk, 0.9)
    return group(_flip(b, left), x, y, s)


def grasshopper(x, y, s=1.0, left=False, f='#8fc45c', d='#3f6e22'):
    """메뚜기 (길이 약 44)"""
    b = path('M8,-8 L11,0 M13,-8 L17,0', 'none', d, 1.4) + path('M-20,-6 C-14,-13 4,-15 14,-13 C19,-12 19,-6 15,-5 C6,-4 -10,-3 -20,-6Z', f, d, 1)
    b += path('M-22,-8 C-14,-15 0,-16 7,-13 C0,-9 -12,-7 -22,-8Z', mix(f, '#ffffff', 0.35), d, 0.8) + path('M1,-7 L-9,-20 L-15,0 h-3', 'none', d, 2.2)
    b += path('M17,-12 Q24,-19 30,-20 M16,-13 Q21,-21 26,-24', 'none', d, 0.9)
    return group(_flip(b + circle(15.4, -10, 1.4, INK, 'none', 0), left), x, y, s)


def butterfly(x, y, s=1.0, c='#f2a65a', rot=0):
    """날개를 편 나비 (폭 약 34). (x, y) = 몸의 가운데"""
    d, b = mix(c, '#3a200e', 0.6), ''
    for sx in (-1, 1):
        b += f'<g transform="scale({sx} 1)">' + path('M1,-1 C4,-12 16,-14 17,-8 C17,-2 8,1 1,1Z', c, d, 0.9) + path('M1,1 C7,1 13,4 11,9 C8,12 2,8 1,3Z', mix(c, '#ffffff', 0.35), d, 0.9) + circle(12, -7.6, 1.6, '#ffffff', 'none', 0) + '</g>'
    return group(b + ellipse(0, 1, 1.3, 6, '#4a3a2a', 'none', 0) + path('M-0.6,-5 L-3.4,-10 M0.6,-5 L3.4,-10', 'none', '#4a3a2a', 0.8), x, y, s, rot)


def crab(x, y, s=1.0, c='#d9694a'):
    d = mix(c, '#3a100a', 0.5)
    b = ''.join(path(f'M{sx * 8},-6 q{sx * 7},-3 {sx * 9},{dy}', 'none', d, 1.6) for sx in (-1, 1) for dy in (2, 5, 7))
    b += ''.join(path(f'M{sx * 8},-9 q{sx * 5},-5 {sx * 6},-9', 'none', d, 1.8) + path(f'M{sx * 13},-17 q{sx * 5},-1 {sx * 4},-7 q{-sx * 2},2 {-sx * 4},2 q{-sx * 1},-2 {-sx * 3},-1 q0,5 {sx * 3},6Z', c, d, 0.9) for sx in (-1, 1))
    b += ellipse(0, -7, 11, 6.6, c, d, 1.1) + line(-3, -13, -3.6, -16.5, d, 1) + line(3, -13, 3.6, -16.5, d, 1) + circle(-3.6, -17, 1.3, INK, 'none', 0) + circle(3.6, -17, 1.3, INK, 'none', 0)
    return group(b, x, y, s)


# ── 척추동물 ──────────────────────────────────────────────
def frog(x, y, s=1.0, left=False, f='#7fb75a', d='#365f22'):
    """앉은 개구리 (폭 약 36)"""
    b = path('M8,-10 L12,0 h5', 'none', d, 2.4) + path('M-15,-3 C-16,-13 -6,-19 3,-20 C5,-26 14,-26 15,-20 C21,-19 21,-12 15,-10 C12,-6 6,-3 -2,-1Z', f, d, 1.1)
    b += ellipse(-8, -6, 9, 6, f, d, 1.1, -14) + path('M-14,0 h13', 'none', d, 2.4) + path('M8,-13 Q14,-12 18.4,-15', 'none', d, 0.9)
    return group(_flip(b + circle(9.6, -22, 2.8, '#ffffff', d, 0.9) + circle(10.4, -22, 1.4, INK, 'none', 0), left), x, y, s)


def snake(x, y, s=1.0, left=False, f='#b9a14c', d='#5f4d17'):
    """뱀 (폭 약 62)"""
    q = 'M-30,-1 C-24,-12 -16,-12 -11,-5 C-6,2 1,2 5,-5 C9,-13 15,-20 22,-18'
    b = path(q, 'none', d, 7.4) + path(q, 'none', f, 5.2) + path(q, 'none', mix(f, d, 0.55), 2, '2.6 5')
    b += path('M31,-18.6 l6,-1.4 l2.4,-2 M37,-20 l3,1', 'none', RED, 0.9) + ellipse(26, -18.6, 6.6, 4.2, f, d, 1.1, 4)
    return group(_flip(b + circle(27.6, -20, 1.1, INK, 'none', 0), left), x, y, s)


def hawk(x, y, s=1.0, left=False, f='#9a7350', d='#4b3420'):
    """날개를 편 매 (폭 약 78). (x, y) = 몸의 가운데"""
    b = ''
    for sx in (-1, 1):
        b += f'<g transform="scale({sx} 1)">' + path('M3,-3 C12,-14 26,-17 39,-11 L34,-8.6 L37,-5 L31,-4 L33,0 L26,-0.4 L27,3.6 C18,1 10,5 3,7Z', f, d, 1) + path('M8,-3 C15,-9 24,-11 31,-9', 'none', d, 0.7) + '</g>'
    b += poly([(-3, 9), (3, 9), (6, 20), (0, 18), (-6, 20)], mix(f, '#ffffff', 0.2), d, 0.9) + ellipse(0, 2, 5, 10, mix(f, '#ffffff', 0.45), d, 1)
    b += circle(0, -9, 4.6, f, d, 1) + poly([(3, -10), (8.6, -7.4), (3.2, -6.6)], '#f2b632', d, 0.7) + circle(1.6, -10, 1, INK, 'none', 0)
    return group(_flip(b, left), x, y, s)


def deer(x, y, s=1.0, left=False, f='#c48f59', d='#6a4423', antler=True):
    """사슴 (폭 약 64, 높이 약 66)"""
    b = ''.join(path(q, 'none', d, 2.8) for q in ('M-15,-22 L-18,-10 L-16,0', 'M-9,-22 L-10,-10 L-8,0', 'M11,-22 L12,-10 L11,0', 'M17,-22 L18,-10 L18,0'))
    b += path('M-22,-32 l-5,2 l3,6', '#ffffff', d, 0.9)
    b += path('M-22,-32 C-14,-37 2,-35 12,-36 C17,-40 19,-46 22,-52 C23,-57 30,-58 33,-54 L40,-49 C41,-46 37,-45 33,-46 C30,-44 28,-36 24,-28 C22,-22 14,-19 6,-19 C-4,-17 -14,-18 -20,-21 C-25,-25 -25,-30 -22,-32Z', f, d, 1.1)
    b += path('M25,-55 C20,-60 17,-59 16,-57 C18,-53 22,-52 25,-53Z', f, d, 0.9)
    if antler:
        b += path('M27,-57 L25,-67 L20,-72 M25.4,-65 L30,-72 M31,-56 L32,-66 L29,-74 M32,-65 L38,-70', 'none', '#7d5a34', 1.5)
    b += ''.join(circle(p, q, 1.3, '#f3e3cc', 'none', 0) for p, q in ((-14, -30), (-7, -31), (1, -30), (8, -31), (-10, -26), (-2, -26)))
    return group(_flip(b + circle(32, -51, 1.2, INK, 'none', 0), left), x, y, s)


def bear(x, y, s=1.0):
    """앞에서 본 반달가슴곰 (폭 약 38, 높이 약 58)"""
    f, d = '#45434a', '#1f1e22'
    b = ellipse(-9, -4, 7, 4.6, f, d, 1) + ellipse(9, -4, 7, 4.6, f, d, 1) + ellipse(0, -18, 16, 17, f, d, 1.2) + ellipse(-14, -20, 4.6, 10, f, d, 1, 18) + ellipse(14, -20, 4.6, 10, f, d, 1, -18)
    b += circle(-8.6, -51, 4.4, f, d, 1) + circle(8.6, -51, 4.4, f, d, 1) + circle(0, -43, 11.4, f, d, 1.2) + path('M-9,-29 Q0,-17 9,-29 Q0,-23 -9,-29Z', '#fbf6e8', 'none', 0)
    b += ellipse(0, -39, 5, 3.8, '#d8c4a4', 'none', 0) + ellipse(0, -41, 2.1, 1.5, INK, 'none', 0) + circle(-4.4, -45, 1.2, '#ffffff', 'none', 0) + circle(4.4, -45, 1.2, '#ffffff', 'none', 0)
    return group(b, x, y, s)


def bass(x, y, s=1.0, left=False, f='#8a9a6a', d='#434f2c'):
    """입이 큰 외래 물고기 (폭 약 56). (x, y) = 몸의 가운데"""
    b = poly([(-22, 0), (-33, -9), (-31, 0), (-33, 9)], f, d, 1) + path('M-6,-9 L2,-15 L12,-9Z', f, d, 0.9) + path('M-24,0 C-14,-12 10,-13 22,-6 L26,-3 L17,1 L25,6 C10,12 -14,10 -24,0Z', f, d, 1.1)
    b += path('M-18,0 H10', 'none', d, 1.6, '4 2.4') + circle(13, -4.6, 1.8, '#ffffff', d, 0.8) + circle(13.4, -4.6, 0.9, INK, 'none', 0)
    return group(_flip(b, left), x, y, s)


def fig_sheet():
    """도구 모음 미리보기"""
    b = banana(50, 90) + banana(120, 90, sick=True) + mushroom(180, 90) + bush(230, 90) + tall_grass(270, 90) + butterfly(320, 60) + butterfly(360, 50, 1, '#7fa6e0') + crab(410, 90) + bear(460, 92) + bass(530, 60) + deer(610, 92)
    b += ''.join(snail(40 + 62 * k, 150, 1.0, n) for k, n in enumerate(SNAIL)) + snail(420, 150, 1, '줄무늬', plain=('#ffffff', INK)) + snail(480, 150, 1, '갈색', plain=('#9aa3b3', None))
    b += grasshopper(50, 210) + frog(120, 210) + snake(200, 210) + hawk(300, 190) + frog(370, 210, left=True) + snake(440, 210, left=True) + hawk(530, 190, 0.8, True) + deer(620, 215, 0.8, True, antler=False)
    return svg(680, 224, b)
