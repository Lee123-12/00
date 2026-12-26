"""에너지와 발전 그림 도구 (통합과학2 Ⅱ-3의 네 소단원에서 같이 쓴다).

색 약속: 에너지의 종류마다 정해진 색(EN)을 쓴다. python3 preview.py energy 로 모아 볼 수 있다.
"""
import math

from draw import INK, T, circle, ellipse, group, line, path, poly, rect

# 에너지의 종류: (진한 색, 옅은 바탕색)
EN = {'빛에너지': ('#d99a12', '#fff4d6'), '열에너지': ('#d9533b', '#fdebe6'), '운동 에너지': ('#3667c4', '#e8effc'), '위치 에너지': ('#7a57b8', '#f0eafb'), '화학 에너지': ('#3b8f4c', '#e6f5e6'),
      '전기 에너지': ('#12827a', '#e0f4f1'), '핵에너지': ('#b23e78', '#fbe8f1'), '소리 에너지': ('#6b7488', '#eef0f5'), '역학적 에너지': ('#3667c4', '#e8effc'), '태양 에너지': ('#d99a12', '#fff4d6')}


def etag(cx, cy, s, w=None, size=11.5, h=20):
    """에너지 이름표"""
    w = w or 14 + size * 0.95 * len(s)
    return rect(f'{cx - w / 2:.1f}', f'{cy - h / 2:.1f}', f'{w:.1f}', h, EN[s][0], '#ffffff', h / 2, 1) + T(round(cx, 1), round(cy + size * 0.36, 1), s, size, '#ffffff', weight=700)


def turbine(x, y, h=60, a=12, c='#ffffff', d='#6b7488'):
    """풍력 발전기. (x, y) = 기둥의 아래 끝, a = 날개가 돌아간 각도"""
    t, L = y - h, h * 0.52
    b = poly([(x - h * 0.043, y), (x + h * 0.043, y), (x + h * 0.023, t), (x - h * 0.023, t)], c, d, 1.1)
    for k in (-90, 30, 150):
        r = math.radians(k + a)
        u, v = math.cos(r), math.sin(r)
        b += poly([(round(x + L * p * u - L * q * v, 1), round(t + L * p * v + L * q * u, 1)) for p, q in ((0, -0.05), (0.29, -0.12), (1, -0.016), (1, 0.016), (0.2, 0.05))], c, d, 1.1)
    return b + circle(x, t, max(2.2, h * 0.05), c, d, 1.2)


def panel(x, y, w=44, h=20, n=4, leg=True, slant=9):
    """태양 전지판. (x, y) = 판의 왼쪽 아래 끝"""
    b = (line(x + w * 0.5 + 3, y - h * 0.4, x + w * 0.5 + 3, y + 9, '#6b7488', 2.4) + line(x + w * 0.5 - 5, y + 9, x + w * 0.5 + 11, y + 9, '#6b7488', 2)) if leg else ''
    b += poly([(x, y), (x + w, y), (x + w + slant, y - h), (x + slant, y - h)], '#3d63b8', '#24386b', 1.2)
    b += ''.join(line(x + w * k / n, y, x + w * k / n + slant, y - h, '#c6d5f5', 0.9) for k in range(1, n))
    return b + line(x + slant / 2, y - h / 2, x + w + slant / 2, y - h / 2, '#c6d5f5', 0.9)


def coal(x, y, s=1.0):
    """석탄 더미. (x, y) = 아래 가운데"""
    b = ''.join(poly([(u - r, v), (u - r * 0.7, v - r), (u + r * 0.2, v - r * 1.25), (u + r, v - r * 0.55), (u + r * 0.8, v)], c, '#15181f', 0.9) for u, v, r, c in ((-10, 0, 7, '#3a3f4c'), (4, 0, 8, '#2c303b'), (15, 0, 6, '#434857'), (-3, -8, 6.4, '#343946'), (8, -8, 5.6, '#3f4452')))
    return group(b, x, y, s)


def drum(x, y, s=1.0, c='#3f4a63'):
    """석유통. (x, y) = 아래 가운데"""
    b = path('M-11,-26 V-3 A11,3.4 0 0 0 11,-3 V-26Z', c, '#1f2636', 1.1) + ellipse(0, -26, 11, 3.4, '#5b6786', '#1f2636', 1.1) + ''.join(path(f'M-11,{v} A11,3.4 0 0 0 11,{v}', 'none', '#8a95b3', 1.4) for v in (-18, -10))
    return group(b + path('M0,-18 C-4,-12 -4,-8 0,-8 C4,-8 4,-12 0,-18Z', '#f2d06b', 'none', 0), x, y, s)


def dam(x, y, w=150, h=74, drop=True):
    """댐과 수력 발전소의 단면. (x, y) = 왼쪽 위"""
    k, base = w / 150, y + h
    b = rect(x, y + h * 0.2, w * 0.5, h * 0.8, '#7db6e4', 'none', 0, 0) + path(f'M{x},{y + h * 0.2} H{x + w * 0.5}', 'none', '#3f7fb8', 1.5) + rect(x + w * 0.62, base - h * 0.2, w * 0.38, h * 0.2, '#9ccaec', 'none', 0, 0) + path(f'M{x + w * 0.7},{base - h * 0.2} H{x + w}', 'none', '#3f7fb8', 1.3)
    b += poly([(x + w * 0.45, base), (x + w * 0.48, y + h * 0.06), (x + w * 0.55, y + h * 0.06), (x + w * 0.72, base)], '#c3c9d3', '#6d7685', 1.3)
    if drop:
        b += path(f'M{x + w * 0.46},{y + h * 0.5} L{x + w * 0.52},{y + h * 0.54} L{x + w * 0.66},{base - h * 0.1} H{x + w * 0.76}', 'none', '#4f93d0', 6 * k, None, 'stroke-linejoin="round"')
    return b


def nuclear(x, y, s=1.0):
    """핵발전소(원자로 건물과 냉각탑). (x, y) = 아래 가운데"""
    b = ''.join(circle(u, v, r, '#dfe4ec', '#b7c0ce', 0.8) for u, v, r in ((22, -50, 6), (31, -55, 7), (41, -57, 6)))
    b += path('M12,0 C18,-16 18,-28 14,-44 H38 C34,-28 34,-16 40,0Z', '#d9dee7', '#5b6578', 1.2) + path('M-30,0 V-24 A15,15 0 0 1 0,-24 V0Z', '#eef1f6', '#5b6578', 1.2) + rect(-30, -22, 30, 3, '#b23e78', 'none', 0, 0) + rect(0, -14, 14, 14, '#c3c9d3', '#5b6578', 0, 1.1)
    return group(b, x, y, s)


def tower(x, y, h=64):
    """송전탑. (x, y) = 아래 가운데"""
    q = h / 64
    b = path('M-11,0 L-3.4,-46 V-62 H3.4 V-46 L11,0 M-8.6,-15 L8.4,-15 M-8.6,-15 L6,-30 M8.6,-15 L-6,-30 M-6,-30 H6 M-6,-30 L3.8,-44 M6,-30 L-3.8,-44', 'none', '#5b6578', 1.5) + path('M-16,-50 H16 M-13,-58 H13', 'none', '#5b6578', 1.7)
    return group(b + ''.join(line(u, v, u, v + 4, '#5b6578', 1.6) for u, v in ((-15, -50), (15, -50), (-12, -58), (12, -58))), x, y, q)


def home(x, y, s=1.0, wall='#f3e3cc', roof='#c0633f', lit=True, pv=False):
    """집. (x, y) = 아래 가운데"""
    b = rect(-19, -24, 38, 24, wall, '#8a6a42', 0, 1.1) + poly([(-25, -23), (0, -42), (25, -23)], roof, '#7f3c22', 1.1) + rect(-13, -18, 11, 10, '#ffe48a' if lit else '#b9cbe4', '#8a6a42', 0, 1) + rect(4, -15, 9, 15, '#8a6a42', 'none', 0, 0)
    if pv:
        b += poly([(-20, -25), (-3, -38), (1, -34.6), (-15, -22)], '#3d63b8', '#24386b', 1) + line(-11.5, -31.5, -7, -28.3, '#c6d5f5', 0.8)
    return group(b, x, y, s)


def bowl(x, y, s=1.0, steam=True):
    """밥그릇. (x, y) = 아래 가운데"""
    b = path('M-20,-19 C-20,-31 20,-31 20,-19Z', '#ffffff', '#b9b19c', 1.1) + ''.join(ellipse(u, v, 2.6, 1.4, '#f6f1e2', '#cfc6ad', 0.7, r) for u, v, r in ((-11, -23, 30), (-4, -26, -20), (4, -23, 10), (11, -24, -35), (-1, -21, 40)))
    return group(b + path('M-23,-20 H23 C22,-7 12,-1 8,-1 V2 H-8 V-1 C-12,-1 -22,-7 -23,-20Z', '#5b8fd0', '#2f5c9a', 1.2) + (''.join(path(f'M{u},-32 q-4,-4 0,-8 t0,-8', 'none', '#b9c2d0', 1.4) for u in (-7, 1, 9)) if steam else ''), x, y, s)


def pinwheel(x, y, s=1.0):
    """바람개비. (x, y) = 손잡이의 아래 끝"""
    b = line(0, 0, 0, -34, '#8a6a42', 2.4)
    for a, c in ((0, '#e2604a'), (90, '#f0b429'), (180, '#3f9a55'), (270, '#3f74c4')):
        b += f'<g transform="translate(0,-36) rotate({a})">{path("M0,0 L0,-19 L13,-13Z", c, "#ffffff", 0.8)}{path("M0,0 L13,-13 L6,-4Z", "#ffffff", c, 0.8)}</g>'
    return group(b + circle(0, -36, 2.4, '#ffffff', INK, 1), x, y, s)


def steam_turbine(cx, cy, s=1.0):
    """터빈(날개가 여러 개 달린 회전 장치)"""
    b = poly([(-18, -10), (18, -22), (18, 22), (-18, 10)], '#dfe5ee', '#5b6578', 1.3)
    b += ''.join(line(u, -v, u, v, '#7f8ba3', 3) for u, v in ((-11, 10), (-3, 13), (5, 16), (13, 18.5)))
    return group(b + line(-26, 0, 28, 0, '#3b4356', 3.4), cx, cy, s)


def generator(cx, cy, s=1.0):
    """발전기(자석과 코일이 든 상자)"""
    b = rect(-20, -17, 40, 34, '#cfe8e4', '#12827a', 6, 1.4) + rect(-8, 17, 16, 5, '#7f8ba3', 'none', 0, 0) + ''.join(ellipse(u, 0, 4, 11, 'none', '#c46a1c', 2.2) for u in (-10, -3, 4, 11))
    return group(b + line(-30, 0, -20, 0, '#3b4356', 3.4), cx, cy, s)


def battery(x, y, s=1.0, level=0.7):
    """배터리. (x, y) = 가운데"""
    b = rect(-22, -11, 40, 22, '#ffffff', '#3b4356', 3, 1.6) + rect(18, -5, 4.6, 10, '#3b4356', 'none', 1, 0) + rect(-19, -8, 34 * level, 16, '#3b8f4c', 'none', 1, 0)
    return group(b, x, y, s)


def fig_sheet():
    from draw import svg
    b = turbine(50, 90, 80) + panel(100, 80) + coal(200, 90, 1.2) + drum(250, 90, 1.2) + dam(290, 16) + nuclear(490, 90, 1.2) + tower(570, 90, 74) + home(630, 90, 1.0, pv=True)
    b += bowl(50, 180, 1.2) + pinwheel(120, 190, 1.2) + steam_turbine(200, 160, 1.3) + generator(290, 160, 1.3) + battery(370, 160, 1.2)
    x, y = 60, 226
    for k in EN:
        b += etag(x, y, k)
        x += 110
        if x > 640:
            x, y = 60, y + 28
    return svg(680, 280, b)
