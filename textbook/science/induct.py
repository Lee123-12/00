"""전자기 유도와 발전기 그림 도구 (통합과학2 Ⅱ-3에서 쓴다). 물리학 책의 전자기 유도 그림을 고쳐 만들었다.

색 약속: 자석의 N극 빨강, S극 파랑, 자기장 보라, 물체의 운동 파랑, 유도 전류 주황, 코일 구리색.
python3 preview.py induct 로 모아 볼 수 있다.
"""
import math

from draw import BLUE, INK, MUTED, ORANGE, T, arc_arrow, arrow, circle, group, line, path, poly, rect

N_FILL, S_FILL = '#e3736b', '#6f8fd3'
MAG, MAG_TEXT = '#6a45b8', '#55379a'
CUR, CUR_TEXT = ORANGE, '#a35a12'
COPPER, COPPER_D = '#b5651d', '#d9b48f'


def wire(*pts, w=1.6, color=INK):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def _runs(pts, inner, front, back):
    """앞쪽 가닥과 뒤쪽 가닥으로 나누어 그린다"""
    runs, run = [], [pts[0]]
    for q in pts[1:]:
        run.append(q)
        if q[2] != run[-2][2] and len(run) > 2:
            runs.append(run)
            run = [q]
    runs.append(run)
    pl = lambda r, c, w: wire(*[(x, y) for x, y, _ in r], w=w, color=c)
    return ''.join(pl(r, back, 1.3) for r in runs if not r[len(r) // 2][2]) + inner + ''.join(pl(r, front, 2.2) for r in runs if r[len(r) // 2][2])


def coil(x0, cy, R, n, pitch, rx=4, tube=True, inner='', plain=False):
    """옆으로 누인 코일. 왼쪽 아래 끝 (x0, cy + R)에서 시작해 오른쪽 아래 끝 (x0 + n·pitch, cy + R)에서 끝난다. inner = 코일 속에 있는 것"""
    N = 48 * n
    pts = []
    for i in range(N + 1):
        t = math.pi + 2 * math.pi * n * i / N
        pts.append((x0 + pitch * (t - math.pi) / (2 * math.pi) + rx * math.sin(t), cy - R * math.cos(t), math.sin(t) > 1e-9))
    b, xe = '', x0 + n * pitch
    if tube:
        b = path(f'M{x0 - 8},{cy - R + 3} L{xe + 8},{cy - R + 3} A{rx + 2},{R - 3} 0 0 1 {xe + 8},{cy + R - 3} L{x0 - 8},{cy + R - 3} A{rx + 2},{R - 3} 0 0 1 {x0 - 8},{cy - R + 3}Z', '#f2f4f8' if plain else '#e9edf3', '#b8c0cc', 1, None, 'fill-opacity="0.8"')
    return _runs(pts, b + inner, INK if plain else COPPER, '#9aa3b2' if plain else COPPER_D)


def vcoil(cx, y0, Rx, n, pitch, ry=5, inner='', plain=False):
    """세로로 세운 코일(축이 위아래). 두 끝은 모두 왼쪽 (cx − Rx, y0)과 (cx − Rx, y0 + n·pitch)에 있다"""
    N = 48 * n
    pts = []
    for i in range(N + 1):
        t = 2 * math.pi * n * i / N
        pts.append((cx - Rx * math.cos(t), y0 + pitch * t / (2 * math.pi) + ry * math.sin(t), math.sin(t) > 1e-9))
    return _runs(pts, inner, INK if plain else COPPER, '#9aa3b2' if plain else COPPER_D)


def bar_magnet(x, y, w, h, n_left=True, size=12, plain=False):
    """막대자석. (x, y) = 왼쪽 위 모서리, n_left면 왼쪽이 N극"""
    nf, sf = ('#ffffff', '#c3c9d3') if plain else (N_FILL, S_FILL)
    tc = INK if plain else '#ffffff'
    lf, rf = (nf, sf) if n_left else (sf, nf)
    b = rect(x, y, w / 2, h, lf, 'none', 0, 0) + rect(x + w / 2, y, w / 2, h, rf, 'none', 0, 0) + rect(x, y, w, h, 'none', INK, 2, 1.3)
    return b + T(x + w * 0.25, y + h / 2 + size * 0.36, 'N' if n_left else 'S', size, tc, weight=700) + T(x + w * 0.75, y + h / 2 + size * 0.36, 'S' if n_left else 'N', size, tc, weight=700)


def v_magnet(x, y, w, h, n_top=True, size=11, plain=False):
    """세로로 세운 막대자석"""
    nf, sf = ('#ffffff', '#c3c9d3') if plain else (N_FILL, S_FILL)
    tc = INK if plain else '#ffffff'
    tf, bf = (nf, sf) if n_top else (sf, nf)
    b = rect(x, y, w, h / 2, tf, 'none', 0, 0) + rect(x, y + h / 2, w, h / 2, bf, 'none', 0, 0) + rect(x, y, w, h, 'none', INK, 2, 1.3)
    return b + T(x + w / 2, y + h * 0.25 + size * 0.36, 'N' if n_top else 'S', size, tc, weight=700) + T(x + w / 2, y + h * 0.75 + size * 0.36, 'S' if n_top else 'N', size, tc, weight=700)


def galv(cx, cy, d=0.0, ghost=None, w=54, h=42):
    """검류계. d = 바늘이 기운 정도(−1 왼쪽 ~ +1 오른쪽), ghost = 비교하려고 흐리게 그린 바늘"""
    b = rect(cx - w / 2, cy - h / 2, w, h, '#ffffff', INK, 6, 1.3)
    px, py, R = cx, cy + h / 2 - 6, h - 13
    at = lambda a, r: (px + r * math.cos(math.radians(a)), py + r * math.sin(math.radians(a)))
    (x1, y1), (x2, y2) = at(-138, R), at(-42, R)
    b += path(f'M{x1:.1f},{y1:.1f} A{R},{R} 0 0 1 {x2:.1f},{y2:.1f}', 'none', MUTED, 1)
    for k in range(-3, 4):
        (x1, y1), (x2, y2) = at(-90 + 16 * k, R - (7 if k == 0 else 4)), at(-90 + 16 * k, R)
        b += line(round(x1, 1), round(y1, 1), round(x2, 1), round(y2, 1), MUTED, 1.3 if k == 0 else 1)
    for v, c, s, dash in ((ghost, '#aab3c2', 1.6, '3 2'), (d, INK, 1.9, None)):
        if v is not None:
            x, y = at(-90 + 44 * v, R - 2)
            b += line(px, py, round(x, 1), round(y, 1), c, s, dash)
    return b + circle(px, py, 2.4, INK, 'none', 0)


def led(x, y, on=True, s=1.0):
    """발광 다이오드. (x, y) = 다리의 끝"""
    b = line(-3.4, 0, -3.4, -12, '#7f8ba3', 1.5) + line(3.4, 0, 3.4, -10, '#7f8ba3', 1.5) + path('M-7,-10 V-20 A7,7 0 0 1 7,-20 V-10Z', '#ff9d8a' if on else '#e9d4d0', '#b5423e', 1.1) + rect(-8.4, -11, 16.8, 3, '#e6685a' if on else '#dcbcb6', '#b5423e', 1, 0.8)
    if on:
        b += ''.join(line(round(12 * math.cos(math.radians(a)), 1), round(-19 + 12 * math.sin(math.radians(a)), 1), round(18 * math.cos(math.radians(a)), 1), round(-19 + 18 * math.sin(math.radians(a)), 1), '#f0b429', 1.8) for a in (-160, -125, -90, -55, -20))
    return group(b, x, y, s)


def lamp(x, y, r=10, glow=0.6, plain=False):
    """전구 기호(원 안의 X)와 빛"""
    b = ''
    if glow > 0:
        R = r + 3 + 12 * glow
        b += circle(x, y, round(R, 1), '#ffffff' if plain else '#ffe58a', 'none', 0) + ''.join(line(round(x + (R + 1) * math.cos(a), 1), round(y + (R + 1) * math.sin(a), 1), round(x + (R + 4 + 5 * glow) * math.cos(a), 1), round(y + (R + 4 + 5 * glow) * math.sin(a), 1), INK if plain else '#e0a800', 1.6) for a in (math.radians(22.5 + 45 * k) for k in range(8)))
    d = r * 0.7
    return b + circle(x, y, r, '#ffffff', INK, 1.5) + line(x - d, y - d, x + d, y + d, INK, 1.3) + line(x - d, y + d, x + d, y - d, INK, 1.3)


def _p3(X, Y, D, x0, y0):
    return x0 + X + 0.5 * D, y0 - Y - 0.4 * D


def _box3(x1, x2, y1, y2, d1, d2, fill, side, x0, y0):
    P = lambda X, Y, D: tuple(round(v, 1) for v in _p3(X, Y, D, x0, y0))
    return poly([P(x1, y2, d1), P(x2, y2, d1), P(x2, y2, d2), P(x1, y2, d2)], side, INK, 1.1) + poly([P(x2, y1, d1), P(x2, y1, d2), P(x2, y2, d2), P(x2, y2, d1)], side, INK, 1.1) + poly([P(x1, y1, d1), P(x2, y1, d1), P(x2, y2, d1), P(x1, y2, d1)], fill, INK, 1.2)


def gen3d(x0, y0, names=True, plain=False, on=True):
    """비스듬히 본 발전기(폭 약 370, 높이 약 195). (x0, y0) = 코일의 중심"""
    P = lambda X, Y, D: _p3(X, Y, D, x0, y0)
    hw, hd = 56, 50
    c = INK if plain else COPPER
    FL, FR, BL, BR = P(-hw, 0, -hd), P(hw, 0, -hd), P(-hw, 0, hd), P(hw, 0, hd)
    b = _box3(-150, -112, -46, 46, -46, 46, '#ffffff' if plain else N_FILL, '#f2f4f8' if plain else '#f0aaa4', x0, y0)
    nx, ny = P(-131, 0, -46)
    b += T(nx, ny + 6, 'N', 16, INK if plain else '#ffffff', weight=700)
    b += line(*P(0, 0, hd + 30), *P(0, 0, -hd - 58), '#9aa3b2', 3.4) + wire(FL, BL, BR, FR, w=3.2, color=c)
    RA, RB = P(0, 0, -hd - 20), P(0, 0, -hd - 46)
    b += wire(FL, P(-12, 0, -hd), (RA[0] - 6, RA[1] - 4), w=2.6, color=c) + wire(FR, P(12, 0, -hd - 6), (RB[0] + 8, RB[1] - 2), w=2.6, color=c)
    if not plain:
        seg = lambda A, B, t1, t2: (A[0] + (B[0] - A[0]) * t1, A[1] + (B[1] - A[1]) * t1, A[0] + (B[0] - A[0]) * t2, A[1] + (B[1] - A[1]) * t2)
        for q in (seg(BR, FR, 0.5, 0.85), seg(BL, BR, 0.56, 0.8), seg(FL, BL, 0.14, 0.46)):
            b += arrow(*(round(v, 1) for v in q), CUR, 2.6, 10)
    b += _box3(112, 150, -46, 46, -46, 46, '#c3c9d3' if plain else S_FILL, '#dfe3ea' if plain else '#a9bde6', x0, y0)
    sx, sy = P(131, 0, -46)
    b += T(sx, sy + 6, 'S', 16, INK if plain else '#ffffff', weight=700)
    for x, y in (RA, RB):
        b += circle(x, y, 10, '#ffffff' if plain else '#d9a066', INK, 1.2) + circle(x, y, 3, '#9aa3b2', INK, 0.8) + rect(x - 5, y + 10, 10, 9, '#4a4f57', INK, 1, 1)
    xb, yb = x0 + 38, y0 + 74
    b += wire((RA[0], RA[1] + 19), (RA[0], yb), (xb - 11, yb)) + wire((RB[0], RB[1] + 19), (RB[0], yb + 18), (xb + 30, yb + 18), (xb + 30, yb), (xb + 11, yb)) + lamp(xb, yb, 11, 0.55 if on else 0, plain)
    ax, ay = P(0, 0, hd + 30)
    b += arc_arrow(round(ax, 1), round(ay, 1), 22, -170, -20, INK if plain else BLUE, 2.6, 10)
    if names:
        b += T(ax + 30, ay - 12, '돌린다', 12, INK if plain else BLUE, 'start', 700) + T(P(-hw * 0.4, 0, hd)[0], BL[1] - 9, '코일', 12, INK if plain else '#9a5b1e', weight=700) + T(xb + 44, yb + 5, '전구', 12, INK, 'start', 700)
    return b


def crank(x, y, s=1.0, c='#5b8fd0'):
    """손발전기 손전등. (x, y) = 손잡이가 달린 몸통의 왼쪽 위"""
    b = poly([(96, 2), (150, -20), (150, 52), (96, 30)], '#fff1b8', 'none', 0) + path('M8,0 H70 L80,-7 H92 V39 H80 L70,32 H8 A8,8 0 0 1 0,24 V8 A8,8 0 0 1 8,0Z', c, '#2f5c9a', 1.3) + rect(88, -5, 7, 42, '#ffe58a', '#b8860b', 2, 1)
    b += circle(30, 16, 8, '#dfe5ee', '#4d5668', 1.2) + line(30, 16, 30, -16, '#4d5668', 4.4) + rect(25, -30, 10, 17, '#3b4356', 'none', 3, 0)
    return group(b, x, y, s)


def fig_sheet():
    from draw import svg
    b = coil(40, 60, 24, 5, 14, inner=bar_magnet(66, 51, 70, 18)) + galv(180, 60, 0.7, 0.3) + vcoil(270, 30, 24, 6, 9) + v_magnet(330, 20, 18, 50) + led(390, 80) + led(430, 80, False) + lamp(480, 60) + crank(530, 60, 0.9)
    return svg(680, 330, b + gen3d(190, 200) + group(gen3d(190, 200, plain=True), 330, 40, 0.8))
