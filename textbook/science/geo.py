"""지구시스템 그림 도구: 다섯 구성 요소의 색, 구름·나무·동물·화산·바다 같은 풍경 조각, 지구 단면, 그라데이션.

색 약속(Ⅲ-1과 통합과학2에서 같게 쓴다): 지권 갈색, 수권 파랑, 기권 하늘색, 생물권 초록, 외권 남보라.
"""
import math
import random

from draw import GRAY, INK, MUTED, RED, T, _gid, arrow, circle, ellipse, group, line, path, poly, rect

GEO, HYD, ATM, BIO, EXO = '#94602f', '#2f6fb8', '#3a94c4', '#36883f', '#46488c'
GEO_F, HYD_F, ATM_F, BIO_F, EXO_F = '#f3e5d3', '#d9e9fa', '#e3f3fb', '#dcf1de', '#e4e4f5'
SPHERE = {'지권': (GEO, GEO_F), '수권': (HYD, HYD_F), '기권': (ATM, ATM_F), '생물권': (BIO, BIO_F), '외권': (EXO, EXO_F)}
SPACE = '#1b2550'
CRUST, MANTLE, CORE_O, CORE_I = '#8a6a4a', '#ee9a5c', '#f2c14e', '#fbe7a6'
CRUST_C, CRUST_O = '#c9a57c', '#6f7f8f'         # 대륙 지각, 해양 지각
MAGMA = '#e2572c'


def tag(cx, cy, s, c=None, w=None, size=11.5, h=19):
    """이름표(둥근 네모). 구성 요소 이름이면 색을 저절로 고른다."""
    c = c or SPHERE[s][0]
    w = w or 16 + size * 0.98 * len(s)
    return rect(f'{cx - w / 2:.1f}', f'{cy - h / 2:.1f}', f'{w:.1f}', h, c, '#ffffff', h / 2, 1) + T(cx, cy + size * 0.36, s, size, '#ffffff', weight=700)


def grad(stops, x1=0, y1=0, x2=0, y2=1):
    """선형 그라데이션. (정의, 채우기 문자열)을 돌려준다. stops = [(위치 0~1, 색)]"""
    g = _gid('gr')
    st = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<defs><linearGradient id="{g}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">{st}</linearGradient></defs>', f'url(#{g})'


def clip(x, y, w, h, body, rx=8, ln='#b7c4d8', sw=1.2):
    """둥근 네모 안에 그림을 오려 넣고 테두리를 그린다."""
    c = _gid('cl')
    return (f'<defs><clipPath id="{c}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath></defs>'
            f'<g clip-path="url(#{c})">{body}</g>' + rect(x, y, w, h, 'none', ln, rx, sw))


# ── 풍경 조각 ─────────────────────────────────────────────
def cloud(cx, cy, w=60, fill='#ffffff', ln='#a9bdd6', sw=1.1):
    u = w / 60
    return group(path('M-24,9 C-33,9 -34,-3 -24,-4 C-24,-15 -8,-19 -3,-10 C4,-20 21,-14 19,-4 C31,-6 32,9 22,9Z', fill, ln, sw / u), cx, cy, u)


def rain(cx, cy, w=36, n=5, h=16, color='#4a86c9'):
    b = ''
    for k in range(n):
        x = cx - w / 2 + w * k / (n - 1)
        dy = 4 if k % 2 else 0
        b += line(x, cy + dy, x - 3, cy + dy + h * 0.6, color, 1.5)
    return b


def conifer(x, y, h=30, f='#5fa463', d='#2f6b35'):
    """바늘잎나무. (x, y) = 밑동"""
    u = h / 30
    b = rect(-1.8, -6, 3.6, 6, '#8a5a32', '#5e3b1e', 0.5, 0.7)
    for yy, w in ((-6, 9.5), (-13, 7.6), (-20, 5.4)):
        b += poly([(-w, yy), (w, yy), (0, yy - 10.5)], f, d, 0.8)
    return group(b, x, y, u)


def broadleaf(x, y, h=30, f='#79bd6d', d='#36883f'):
    """넓은잎나무. (x, y) = 밑동"""
    u = h / 30
    b = path('M-1.8,0 L-1.2,-13 H1.2 L1.8,0Z', '#8a5a32', '#5e3b1e', 0.7)
    b += path('M-9,-12 C-15,-14 -13,-23 -7,-22 C-6,-30 7,-30 8,-22 C14,-22 14,-13 8,-12 C5,-9 -5,-9 -9,-12Z', f, d, 0.9)
    return group(b, x, y, u)


def grass(x, y, s=1.0, c='#36883f'):
    b = ''.join(path(f'M{dx},0 q{q},-5 {q * 1.6:.1f},-8', 'none', c, 1.2) for dx, q in ((-3, -1.6), (0, 0.2), (3, 1.6)))
    return group(b, x, y, s)


def bird(x, y, s=1.0, c=INK):
    return group(path('M-9,-3 q5,-5 9,2 q4,-7 9,-2', 'none', c, 1.5), x, y, s)


def fish(x, y, s=1.0, f='#f2a65a', d='#a8601c', left=False):
    b = path('M-10,0 C-5,-7 5,-6 9,0 C5,6 -5,7 -10,0Z', f, d, 0.9) + poly([(-9, 0), (-15, -4.5), (-15, 4.5)], f, d, 0.9) + circle(5, -1.2, 1, INK, 'none', 0)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def whale(x, y, s=1.0):
    b = path('M-24,-2 C-20,-13 6,-16 18,-6 C22,-2 22,5 17,7 C4,11 -14,9 -22,2 L-31,8 L-30,-1 L-36,-8 L-26,-6Z', '#6d89ad', '#38506e', 1)
    b += path('M18,3 C10,8 0,9 -8,8 C0,5 8,3 18,3Z', '#dfe8f3', 'none', 0) + circle(12, -2, 1.2, INK, 'none', 0)
    return group(b, x, y, s)


def rabbit(x, y, s=1.0):
    f, d = '#ddd2c6', '#7d6b5a'
    b = circle(-17, -12, 4, '#fff', d, 1) + ellipse(-3, -12, 15, 11, f, d, 1.2) + ellipse(8, -38, 3, 10, f, d, 1.1, -12) + ellipse(14, -37, 3, 10, f, d, 1.1, 10)
    b += ellipse(12, -24, 8.5, 7, f, d, 1.2) + circle(15, -25, 1.3, INK, 'none', 0) + ellipse(5, -2, 6, 2.5, f, d, 1)
    return group(b, x, y, s)


def volcano(cx, base, w=110, h=66, smoke=True, lava=True, f='#a98a6a', d='#6b4a30'):
    """화산. (cx, base) = 밑변 가운데"""
    t = w * 0.1
    b = path(f'M{cx - w / 2},{base} Q{cx - w * 0.2:.1f},{base - h * 0.35:.1f} {cx - t},{base - h} H{cx + t} Q{cx + w * 0.2:.1f},{base - h * 0.35:.1f} {cx + w / 2},{base}Z', f, d, 1.3)
    if lava:
        b += path(f'M{cx - t * 0.8:.1f},{base - h} Q{cx - t * 0.9:.1f},{base - h * 0.75:.1f} {cx - t * 1.5:.1f},{base - h * 0.5:.1f} L{cx - t * 0.7:.1f},{base - h * 0.62:.1f} '
                  f'L{cx},{base - h * 0.36:.1f} L{cx + t * 0.4:.1f},{base - h * 0.7:.1f} L{cx + t * 1.3:.1f},{base - h * 0.55:.1f} Q{cx + t * 0.9:.1f},{base - h * 0.8:.1f} {cx + t * 0.8:.1f},{base - h}Z', MAGMA, '#a83a18', 0.8)
    if smoke:
        for dx, dy, r in ((0, -7, 7), (7, -15, 9), (-3, -20, 10), (10, -28, 11), (0, -34, 10)):
            b += circle(cx + dx * w / 110, base - h + dy * w / 110, round(r * w / 110, 1), '#b9bec9', 'none', 0)
    return b


def waves(x1, x2, y, c='#2f6fb8', w=1.4, step=16, amp=2.4):
    d = f'M{x1},{y}'
    x, k = x1, 0
    while x < x2:
        d += f' q{step / 4},{-amp if k % 2 == 0 else amp} {step / 2},0'
        x += step / 2
        k += 1
    return path(d, 'none', c, w)


def interior(cx, cy, r, a0=-90, a1=0, land=True, crust=0.965, label=False):
    """한 조각을 잘라 낸 지구: 바깥은 바다와 대륙, 잘린 면에 지각·맨틀·외핵·내핵 (각도는 도, 아래쪽이 +)"""
    from icons import earth
    b = earth(cx, cy, r) if land else circle(cx, cy, r, '#6fa9e6', '#3d6fb0', 1.2)

    def sec(q, c, ln='none', sw=0):
        R = r * q
        p, s = math.radians(a0), math.radians(a1)
        big = 1 if a1 - a0 > 180 else 0
        return path(f'M{cx},{cy} L{cx + R * math.cos(p):.1f},{cy + R * math.sin(p):.1f} A{R:.1f},{R:.1f} 0 {big} 1 {cx + R * math.cos(s):.1f},{cy + R * math.sin(s):.1f}Z', c, ln, sw)

    b += sec(1.0, CRUST) + sec(crust, MANTLE) + sec(0.546, CORE_O) + sec(0.2, CORE_I)
    for q in (0.2, 0.546, crust):
        R = r * q
        p, s = math.radians(a0), math.radians(a1)
        big = 1 if a1 - a0 > 180 else 0
        b += path(f'M{cx + R * math.cos(p):.1f},{cy + R * math.sin(p):.1f} A{R:.1f},{R:.1f} 0 {big} 1 {cx + R * math.cos(s):.1f},{cy + R * math.sin(s):.1f}', 'none', '#8a4a1c', 0.9)
    p, s = math.radians(a0), math.radians(a1)
    return b + path(f'M{cx + r * math.cos(p):.1f},{cy + r * math.sin(p):.1f} L{cx},{cy} L{cx + r * math.cos(s):.1f},{cy + r * math.sin(s):.1f}', 'none', '#5e3b1e', 1.2)


def starfield(x, y, w, h, n, seed=1):
    rnd = random.Random(seed)
    return ''.join(circle(x + rnd.random() * w, y + rnd.random() * h, round(0.5 + rnd.random() * 0.8, 2), '#ffffff', 'none', 0) for _ in range(n))
