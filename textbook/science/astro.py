"""우주와 원소의 형성(Ⅱ-1) 그림 도구: 스펙트럼 띠, 우주 초기의 입자, 기체 구름.

색 약속: 스펙트럼의 선 = 실제 빛의 색, 흡수선 = 검은 선. 양성자 = 빨강(+), 중성자 = 회색, 전자 = 파랑(−), 쿼크 = 보라·초록.
마무리 문제의 스펙트럼은 시험지처럼 gray=True(무채색)로 그린다.
"""
import math
import random

from draw import INK, MUTED, T, _gid, circle, ellipse, line, path, rect

DARK = '#0d0f14'                      # 선 스펙트럼 바탕
P_COL, N_COL, E_COL2 = ('#e2574c', '#9c332b'), ('#c3c9d4', '#6b7385'), ('#4f7ad1', '#2b4f9c')
Q_UP, Q_DN = '#8a5cc2', '#3a9a63'     # 쿼크 두 가지

# 가시광선 영역의 방출선(nm, 상대 세기)
H_LINES = ((656.3, 1.0), (486.1, 0.95), (434.0, 0.9), (410.2, 0.8))
HE_LINES = ((447.1, 0.85), (471.3, 0.6), (492.2, 0.65), (501.6, 0.85), (587.6, 1.0), (667.8, 0.9), (706.5, 0.7))
NA_LINES = ((589.0, 1.0), (589.6, 1.0))
CA_LINES = ((396.8, 0.9), (422.7, 1.0), (527.0, 0.8), (558.9, 0.8), (612.2, 0.8), (616.2, 0.8), (643.9, 0.9))


# ── 스펙트럼 ──────────────────────────────────────────────
def wl_color(lam):
    """파장 lam(nm)인 단색광의 색. 브루턴(Bruton)의 근사(눈에 익은 무지개 색)."""
    if lam < 440:
        r, g, b = -(lam - 440) / 60, 0.0, 1.0
    elif lam < 490:
        r, g, b = 0.0, (lam - 440) / 50, 1.0
    elif lam < 510:
        r, g, b = 0.0, 1.0, -(lam - 510) / 20
    elif lam < 580:
        r, g, b = (lam - 510) / 70, 1.0, 0.0
    elif lam < 645:
        r, g, b = 1.0, -(lam - 645) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    f = 0.3 + 0.7 * max(0.0, lam - 380) / 40 if lam < 420 else 0.3 + 0.7 * max(0.0, 780 - lam) / 80 if lam > 700 else 1.0
    return '#%02x%02x%02x' % tuple(int(255 * (max(0.0, c) * f) ** 0.8 + 0.5) for c in (r, g, b))


def strip(x, y, w, h, cont=False, lines=(), dark=(), lw=2.4, lam0=380, lam1=720, gray=False):
    """스펙트럼 띠. cont=True면 연속 스펙트럼 바탕, lines = 밝은 선, dark = 검은 흡수선. 항목은 파장 또는 (파장, 세기)"""
    def X(lam):
        return x + (lam - lam0) / (lam1 - lam0) * w
    if cont and not gray:
        gid = _gid('sp')
        stops = ''.join(f'<stop offset="{(k - lam0) / (lam1 - lam0):.3f}" stop-color="{wl_color(k)}"/>' for k in range(lam0, lam1 + 1, 10))
        b = (f'<defs><linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>'
             f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})"/>')
    else:
        b = rect(x, y, w, h, '#dfe2e8' if cont else '#2b2f3a' if gray else DARK, 'none', 0, 0)
    for item in lines:
        lam, s = item if isinstance(item, tuple) else (item, 1.0)
        b += f'<rect x="{X(lam) - lw / 2:.1f}" y="{y}" width="{lw}" height="{h}" fill="{"#ffffff" if gray else wl_color(lam)}" opacity="{s:.2f}"/>'
    for item in dark:
        lam = item[0] if isinstance(item, tuple) else item
        b += f'<rect x="{X(lam) - lw / 2:.1f}" y="{y}" width="{lw}" height="{h}" fill="#15161c"/>'
    return b + rect(x, y, w, h, 'none', '#4b5568', 0, 0.8)


def lam_x(x, w, lam, lam0=380, lam1=720):
    return x + (lam - lam0) / (lam1 - lam0) * w


def nm_axis(x, y, w, ticks=(400, 500, 600, 700), size=10, lam0=380, lam1=720, label='파장(nm)'):
    b = line(x, y, x + w, y, MUTED, 1)
    for t in ticks:
        tx = lam_x(x, w, t, lam0, lam1)
        b += line(tx, y, tx, y + 4, MUTED, 1) + T(tx, y + 15, str(t), size, MUTED)
    return b + T(x + w + 5, y + 15, label, size, MUTED, 'start')


# ── 우주 초기의 입자 ──────────────────────────────────────
def proton(cx, cy, r=7, sign=True, plain=False):
    f, s = ('#ffffff', INK) if plain else P_COL
    return circle(cx, cy, r, f, s, 1.2) + (T(cx, cy + r * 0.52, '+', r * 1.55, INK if plain else '#fff', weight=700) if sign else '')


def neutron(cx, cy, r=7, plain=False):
    f, s = ('#a3abb8', INK) if plain else N_COL
    return circle(cx, cy, r, f, s, 1.2)


def electron(cx, cy, r=3.6, sign=False):
    return circle(cx, cy, r, E_COL2[0], E_COL2[1], 0.9) + (T(cx, cy + r * 0.62, '−', r * 1.9, '#fff', weight=700) if sign else '')


def quark(cx, cy, r=3.4, up=True):
    return circle(cx, cy, r, Q_UP if up else Q_DN, '#ffffff', 0.7)


def he_nucleus(cx, cy, r=6.5, sign=True, plain=False):
    """헬륨 원자핵: 양성자 2개와 중성자 2개"""
    d = r * 0.92
    return (neutron(cx + d, cy - d, r, plain) + neutron(cx - d, cy + d, r, plain) + proton(cx - d, cy - d, r, sign, plain) + proton(cx + d, cy + d, r, sign, plain))


def h_atom(cx, cy, R=16, r=5, a=-40, sign=True):
    x, y = cx + R * math.cos(math.radians(a)), cy + R * math.sin(math.radians(a))
    return circle(cx, cy, R, '#f3f7ff', '#9db4e6', 1.1) + proton(cx, cy, r, sign) + electron(x, y, 3.2)


def he_atom(cx, cy, R=19, r=4.2, a=-50, sign=True):
    b = circle(cx, cy, R, '#f3f7ff', '#9db4e6', 1.1) + he_nucleus(cx, cy, r, sign)
    for k in (0, 180):
        b += electron(cx + R * math.cos(math.radians(a + k)), cy + R * math.sin(math.radians(a + k)), 3.2)
    return b


def nucleon(cx, cy, r=13, kind='p'):
    """쿼크 3개로 이루어진 양성자(p) 또는 중성자(n)"""
    f, s = P_COL if kind == 'p' else N_COL
    ups = (True, True, False) if kind == 'p' else (True, False, False)
    b = circle(cx, cy, r, '#fbe3e0' if kind == 'p' else '#eef0f4', s, 1.4)
    for k, u in enumerate(ups):
        a = math.radians(-90 + 120 * k)
        b += quark(cx + r * 0.46 * math.cos(a), cy + r * 0.46 * math.sin(a), r * 0.3, u)
    return b


def scatter(n, x, y, w, h, gap, seed=1, avoid=()):
    """겹치지 않게 흩어 놓은 점 n개의 좌표 (avoid = 피할 (x, y, 거리))"""
    rnd = random.Random(seed)
    pts, tries = [], 0
    while len(pts) < n and tries < 20000:
        tries += 1
        p = (x + rnd.random() * w, y + rnd.random() * h)
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) >= gap for q in pts) and all(math.hypot(p[0] - a, p[1] - c) >= d for a, c, d in avoid):
            pts.append(p)
    return pts


def gas(cx, cy, rx, ry, color='#f0a9a0', n=26, seed=2, edge=None):
    """기체 구름 (저밀도 기체)"""
    rnd = random.Random(seed)
    b = ellipse(cx, cy, rx, ry, color, edge or color, 1, extra=' fill-opacity="0.35"')
    for _ in range(n):
        a, q = rnd.uniform(0, 6.283), math.sqrt(rnd.random()) * 0.88
        b += circle(cx + rx * q * math.cos(a), cy + ry * q * math.sin(a), 1.5, color, 'none', 0)
    return b


def ray(x1, y1, x2, y2, color='#f0a92e', w=1.8, waves=6, amp=3.2, head=True):
    """빛: 물결 모양 화살표"""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    body = L - (8 if head else 0)
    pts = []
    for k in range(waves * 12 + 1):
        t = k / (waves * 12)
        s = amp * math.sin(2 * math.pi * waves * t)
        pts.append((x1 + ux * body * t - uy * s, y1 + uy * body * t + ux * s))
    b = path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), 'none', color, w)
    if head:
        bx, by = x2 - ux * 9, y2 - uy * 9
        b += f'<polygon points="{x2:.1f},{y2:.1f} {bx - uy * 4.6:.1f},{by + ux * 4.6:.1f} {bx + uy * 4.6:.1f},{by - ux * 4.6:.1f}" fill="{color}"/>'
    return b
