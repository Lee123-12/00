"""통합과학1 Ⅲ-2-01 중력과 역학 시스템: 그림.

화살표 색: 힘(중력) 빨강, 속도 파랑. 낙하 그림의 위치와 화살표 길이는 계산한 값의 비율대로 그린다(g = 9.8 또는 10 m/s²).
"""
import math

from draw import BLUE, GRAY, INK, MUTED, RED, T, Graph, arrow, circle, ellipse, group, line, path, poly, rect, svg
from geo import SPACE, broadleaf, clip, grad, starfield
from icons import earth, moon, person, satellite

BALL, BALL2 = '#f2a65a', '#8fb8e6'
BLN, BLN2 = '#a8601c', '#2f6fb8'


def _ball(x, y, r=8, f=BALL, d=BLN, op=1):
    return f'<g opacity="{op}">' + circle(round(x, 1), round(y, 1), r, f, d, 1.4) + '</g>'


def _apple(x, y, s=1.0):
    b = path('M0,-6 C4,-11 12,-8 11,0 C10,8 4,11 0,9 C-4,11 -10,8 -11,0 C-12,-8 -4,-11 0,-6Z', '#e0523f', '#8f2a1d', 1.1)
    return group(b + path('M0,-6 C0,-10 1,-12 3,-14', 'none', '#6b4a30', 1.6), x, y, s)


# ── 첫머리: 사과와 달 ─────────────────────────────────────
def fig_open():
    d, f = grad([(0, '#a9d2f3'), (1, '#f1f8fd')])
    b = d + rect(2, 2, 332, 152, f, 'none', 0, 0) + path('M2,134 C100,126 240,128 334,136 V156 H2Z', '#b5d391', '#6f8f4d', 1)
    b += broadleaf(96, 138, 124)
    for x, y in ((70, 52), (112, 40), (128, 66), (84, 80)):
        b += _apple(x, y, 0.62)
    b += _apple(172, 82, 0.8) + arrow(172, 92, 172, 122, RED, 3.4, 10) + line(168, 48, 168, 66, GRAY, 1.3) + line(176, 44, 176, 66, GRAY, 1.3)
    b += person(222, 140, 48, '#2b3a67') + T(268, 40, '사과는', 13, INK, weight=700) + T(268, 58, '땅으로 떨어진다', 13, INK, weight=700)
    out = clip(2, 2, 332, 152, b)
    d, f = grad([(0, '#141b3f'), (1, '#27336b')])
    b = d + rect(346, 2, 332, 152, f, 'none', 0, 0) + starfield(350, 6, 324, 144, 34, 8)
    b += circle(470, 82, 62, 'none', '#8fa3d8', 1.3, '5 4') + earth(470, 82, 24)
    x, y = 470 + 62 * math.cos(math.radians(-38)), 82 + 62 * math.sin(math.radians(-38))
    b += moon(round(x, 1), round(y, 1), 10) + arrow(x - 11, y + 8, x - 31, y + 24, '#ff8f7a', 3.2, 9)
    b += T(606, 40, '달은 왜', 13, '#ffffff', weight=700) + T(606, 58, '떨어지지 않을까?', 13, '#ffffff', weight=700)
    out += clip(346, 2, 332, 152, b)
    return svg(680, 156, out)


# ── 1절: 중력의 방향과 크기 ───────────────────────────────
def fig_gravity():
    cx, cy, r = 112, 86, 40
    b = rect(2, 2, 222, 184, '#f7f9fd', '#c9d2e3', 8, 1.1) + earth(cx, cy, r) + circle(cx, cy, 2.6, INK, 'none', 0)
    for a in (-90, 0, 90, 180):
        q = math.radians(a)
        p = person(0, 0, 21, '#2b3a67')
        b += group(p, round(cx + r * math.cos(q), 1), round(cy + r * math.sin(q), 1), 1, a + 90)
        s = math.radians(a + 26)
        b += arrow(cx + (r + 24) * math.cos(s), cy + (r + 24) * math.sin(s), cx + (r - 6) * math.cos(s), cy + (r - 6) * math.sin(s), RED, 3, 9)
    b += T(cx, 176, '지구 중심을 향한다', 12.5, INK, weight=700)
    # 질량과 거리
    b += rect(236, 2, 442, 184, '#f7f9fd', '#c9d2e3', 8, 1.1)
    rows = [('기준', 1, 1, 150, 14), ('질량이 크면 중력이 크다', 2, 1, 150, 28), ('거리가 가까우면 중력이 크다', 1, 1, 78, 28)]
    for k, (s, m1, m2, gap, f) in enumerate(rows):
        y = 34 + 50 * k
        x1, x2 = 300, 300 + gap
        r1, r2 = 9 * m1 ** (1 / 3) + (3 if m1 == 2 else 0), 9
        b += circle(x1, y, round(r1, 1), BALL, BLN, 1.4) + circle(x2, y, r2, BALL2, BLN2, 1.4)
        b += arrow(x1 + r1 + 1, y, x1 + r1 + 1 + f, y, RED, 3, 8) + arrow(x2 - r2 - 1, y, x2 - r2 - 1 - f, y, RED, 3, 8)
        b += line(x1, y + 18, x2, y + 18, MUTED, 1) + line(x1, y + 15, x1, y + 21, MUTED, 1) + line(x2, y + 15, x2, y + 21, MUTED, 1)
        b += T(484, y + 4, s, 12.5, INK, 'start', 700)
    b += T(457, 176, '두 물체는 서로 같은 크기의 힘으로 끌어당긴다', 12.5, INK, weight=700)
    return svg(680, 190, b)


# ── 2절: 자유 낙하 ────────────────────────────────────────
def fig_fall():
    k, y0 = 4.35, 24
    b = rect(2, 2, 330, 226, '#f7f9fd', '#c9d2e3', 8, 1.1)
    x = 96
    b += line(x, y0, x, y0 + 44.1 * k, GRAY, 1.1, '4 3')
    b += line(20, y0 + 44.1 * k + 9, 316, y0 + 44.1 * k + 9, '#8a7758', 2)
    for t in range(4):
        d, v = 4.9 * t * t, 9.8 * t
        y = y0 + d * k
        b += _ball(x, y, 8)
        if 0 < t:
            L = v * 1.7
            ya = y - 8 if t < 3 else y + 6 - L
            b += arrow(x + 17, ya, x + 17, ya + L, BLUE, 3, 8)
        b += T(x - 20, y + 4, f'{t}초', 12, INK, 'end', 700)
        b += T(x + 34, y + 4, '속력 0' if t == 0 else f'속력 {v:.1f} m/s', 12, BLUE, 'start', 700)
    for a, z, s in ((0, 4.9, '4.9 m'), (4.9, 19.6, '14.7 m'), (19.6, 44.1, '24.5 m')):
        ya, yz = y0 + a * k, y0 + z * k
        X = 262
        b += line(X, ya + 1.5, X, yz - 1.5, MUTED, 1.1) + line(X - 4, ya + 1.5, X + 4, ya + 1.5, MUTED, 1.1) + line(X - 4, yz - 1.5, X + 4, yz - 1.5, MUTED, 1.1)
        b += T(X + 8, (ya + yz) / 2 + 4, s, 11.5, INK, 'start')
    g = Graph(330, 226, (0, 3.6), (0, 34), '시간(초)', '속력(m/s)', ox=348, oy=2, L=48, R=20, Tm=26, B=30)
    for t in (1, 2, 3):
        g.guide(t, 9.8 * t).xtick(t).ytick(round(9.8 * t, 1))
    g.plot([(0, 0), (3.3, 32.34)], BLUE, 3)
    for t in range(3):
        g.front.append(line(g.X(t), g.Y(9.8 * t), g.X(t + 1), g.Y(9.8 * t), RED, 1.4) + line(g.X(t + 1), g.Y(9.8 * t), g.X(t + 1), g.Y(9.8 * (t + 1)), RED, 2.2))
    g.front.append(T(g.X(0) + 8, g.Y(23.6), '1초마다 9.8 m/s씩 커진다', 12, RED, 'start', 700))
    return svg(680, 230, b + g.render())


def _feather(x, y, s=1.0, rot=-18):
    b = path('M0,16 C-9,8 -9,-8 0,-17 C9,-8 9,8 0,16Z', '#f3f0e8', '#8a7f6a', 1.1) + line(0, 24, 0, -14, '#8a7f6a', 1.3)
    b += ''.join(line(0, yy, 6, yy - 5, '#b8ad97', 0.9) + line(0, yy, -6, yy - 5, '#b8ad97', 0.9) for yy in (-5, 1, 7, 12))
    return group(b, x, y, s, rot)


def fig_vacuum():
    b = ''
    for k, (nm, c) in enumerate((('공기 중', '#dcebf8'), ('진공', '#ffffff'))):
        x = 34 + k * 130
        b += rect(x, 6, 84, 120, c, '#6b7a99', 10, 1.6) + rect(x - 4, 2, 92, 9, '#9aa7c2', '#6b7a99', 3, 1) + rect(x - 4, 121, 92, 9, '#9aa7c2', '#6b7a99', 3, 1)
        if k == 0:
            for px, py in ((12, 24), (30, 56), (66, 34), (52, 86), (16, 92), (72, 70), (42, 28), (70, 104), (24, 108)):
                b += circle(x + px, py + 4, 1.6, '#8fb1d6', 'none', 0)
        ys = (106, 48) if k == 0 else (98, 98)
        b += circle(x + 26, ys[0], 9, '#8f99ab', '#4a5470', 1.4) + _feather(x + 60, ys[1], 0.95)
        b += T(x + 42, 146, nm, 12.5, INK, weight=700)
    d, f = grad([(0, '#0e1430'), (1, '#1f2a58')])
    s = d + rect(318, 2, 360, 128, f, 'none', 0, 0) + starfield(322, 6, 352, 60, 26, 21) + earth(640, 26, 11)
    s += path('M318,108 C400,98 560,102 678,110 V132 H318Z', '#b9bcc4', '#8a8f9c', 1) + ellipse(366, 120, 22, 4, '#a3a7b1', '#8a8f9c', 0.8) + ellipse(628, 121, 26, 4.5, '#a3a7b1', '#8a8f9c', 0.8)
    # 우주인
    ax, ay = 470, 112
    s += rect(ax - 21, ay - 52, 13, 28, '#cfd5e0', '#6b7a99', 3, 1.1) + rect(ax - 12, ay - 54, 24, 32, '#f3f5f9', '#6b7a99', 6, 1.2) + rect(ax - 11, ay - 26, 9, 26, '#f3f5f9', '#6b7a99', 3, 1.2) + rect(ax + 2, ay - 26, 9, 26, '#f3f5f9', '#6b7a99', 3, 1.2)
    s += circle(ax, ay - 64, 11.5, '#f3f5f9', '#6b7a99', 1.2) + ellipse(ax + 2, ay - 64, 8, 6.5, '#3f4f7d', '#6b7a99', 0.8)
    s += path(f'M{ax - 11},{ay - 48} L{ax - 34},{ay - 50}', 'none', '#6b7a99', 8.5) + path(f'M{ax - 11},{ay - 48} L{ax - 34},{ay - 50}', 'none', '#f3f5f9', 6.3)
    s += path(f'M{ax + 11},{ay - 48} L{ax + 34},{ay - 50}', 'none', '#6b7a99', 8.5) + path(f'M{ax + 11},{ay - 48} L{ax + 34},{ay - 50}', 'none', '#f3f5f9', 6.3)
    s += rect(ax - 44, ay - 27, 18, 8, '#9aa3b5', '#e3e8f2', 2, 0.9) + rect(ax - 37, ay - 19, 4, 15, '#c08a4a', '#e3e8f2', 1, 0.8) + _feather(ax + 38, ay - 17, 0.62, -12)
    for dx in (-35, 38):
        s += line(ax + dx - 3, ay - 44, ax + dx - 3, ay - 33, '#aab6d8', 1.2) + line(ax + dx + 3, ay - 44, ax + dx + 3, ay - 35, '#aab6d8', 1.2)
    s += T(586, 56, '망치와 깃털이', 12, '#ffffff', weight=700) + T(586, 72, '함께 떨어진다', 12, '#ffffff', weight=700)
    b += clip(318, 2, 360, 128, s) + T(498, 146, '공기가 없는 달(1971년, 아폴로 15호)', 12.5, INK, weight=700)
    return svg(680, 152, b)


# ── 3절: 수평으로 던진 물체 ───────────────────────────────
def fig_throw():
    """5 cm·20 cm·45 cm·80 cm (g = 10 m/s², 0.1초 간격), 수평은 0.1초에 20 cm"""
    k, y0, xa, xb, dx = 2.15, 34, 86, 176, 92
    b = rect(2, 2, 676, 246, '#f7f9fd', '#c9d2e3', 8, 1.1)
    yb = y0 + 80 * k + 9
    b += line(24, yb, 656, yb, '#8a7758', 2)
    d = 'M' + ' L'.join(f'{xb + dx * t:.1f},{y0 + 5 * t * t * k:.1f}' for t in [i / 12 for i in range(49)])
    b += path(d, 'none', BLN2, 1.3, '4 3') + line(xa, y0, xa, y0 + 80 * k, BLN, 1.3, '4 3')
    for t in range(5):
        y = y0 + 5 * t * t * k
        if t:
            b += line(xa + 12, y, xb + dx * t - 12, y, '#b9c3d6', 1, '2 4')
        b += _ball(xa, y, 8.5) + _ball(xb + dx * t, y, 8.5, BALL2, BLN2)
        b += T(xa - 18, y + (4 if t > 1 else 9 if t else -1), '0초' if t == 0 else f'0.{t}초', 11.5, INK, 'end', 700)
        if t < 4:
            b += arrow(xb + dx * t + 10, y, xb + dx * t + 44, y, BLUE, 2.8, 8)
        if 0 < t < 4:
            b += arrow(xb + dx * t, y + 10, xb + dx * t, y + 10 + 9.5 * t, BLUE, 2.8, 7) + arrow(xa, y + 10, xa, y + 10 + 9.5 * t, BLUE, 2.8, 7)
    for t in range(4):
        x1, x2 = xb + dx * t, xb + dx * (t + 1)
        b += line(x1 + 2, yb + 11, x2 - 2, yb + 11, MUTED, 1.1) + line(x1 + 2, yb + 7, x1 + 2, yb + 15, MUTED, 1.1) + line(x2 - 2, yb + 7, x2 - 2, yb + 15, MUTED, 1.1)
        b += T((x1 + x2) / 2, yb + 26, '20 cm', 11, INK)
    b += T(xa, 17, '가만히 놓은 공', 12, BLN, weight=700) + T(xb + 4, 17, '수평으로 던진 공', 12, BLN2, 'start', 700)
    b += T(664, 40, '수평 방향: 속도가 일정하다', 12.5, INK, 'end', 700) + T(664, 59, '연직 방향: 가만히 놓은 공과', 12.5, INK, 'end', 700) + T(664, 76, '같은 높이를 지난다', 12.5, INK, 'end', 700)
    return svg(680, 252, b)


# ── 4절: 뉴턴의 생각과 달의 운동 ──────────────────────────
def _fall_path(cx, cy, R, r0, vr, n=400, dt=0.004):
    """높이 r0에서 수평으로 던진 물체의 경로 (GM = 1·R=1로 놓고 계산). vr = 원궤도 속력에 대한 비"""
    x, y = 0.0, r0
    v = vr * math.sqrt(1 / r0)
    vx, vy = v, 0.0
    pts = [(x, y)]
    for _ in range(int(30 / dt)):
        r3 = (x * x + y * y) ** 1.5
        vx -= x / r3 * dt
        vy -= y / r3 * dt
        x += vx * dt
        y += vy * dt
        pts.append((x, y))
        if x * x + y * y <= 1:
            break
        if vr >= 1 and len(pts) > 2 * math.pi * r0 ** 1.5 / dt:
            break
    step = max(1, len(pts) // 60)
    q = pts[::step] + [pts[-1]]
    return 'M' + ' L'.join(f'{cx + R * a:.1f},{cy - R * c:.1f}' for a, c in q), (cx + R * pts[-1][0], cy - R * pts[-1][1])


def _cannon(cx, cy, R, top, plain=False, paths=((0.6, 'A'), (0.86, 'B'), (1.0, 'C'))):
    """높은 산에서 수평으로 던진 물체의 경로. 땅에 닿는 곳에는 지구 안쪽에 이름을 쓴다."""
    b, names = '', ''
    for vr, s in paths:
        d, (ex, ey) = _fall_path(cx, cy, R, top, vr)
        c = INK if plain else ('#ffd25e' if vr >= 1 else '#b9c8f2')
        b += path(d, 'none', c, 2.2 if vr >= 1 else 1.8, None if vr >= 1 else '5 3')
        if vr < 1:
            names += circle(round(ex, 1), round(ey, 1), 3.8, INK if plain else '#ffd25e', '#ffffff', 0.8)
            names += T(cx + (ex - cx) * 0.78, cy + (ey - cy) * 0.78 + 5, s, 13.5, INK if plain else '#ffffff', weight=700)
        else:
            names += T(cx - R * top - 12, cy + 5, s, 13.5, INK if plain else '#ffd25e', weight=700)
    b += (circle(cx, cy, R, '#eceff4', INK, 1.4) if plain else earth(cx, cy, R))
    h = R * (top - 1)
    b += poly([(cx - h * 0.8, cy - R + 3), (cx - 4, cy - R - h + 3), (cx + 4, cy - R - h + 3), (cx + h * 0.8, cy - R + 3)], '#dfe3ea' if plain else '#a98a6a', INK if plain else '#6b4a30', 1.1)
    b += _ball(cx, cy - R - h, 5, '#ffffff' if plain else BALL, INK if plain else BLN)
    return b + names


def fig_newton():
    d, f = grad([(0, '#141b3f'), (1, '#27336b')])
    b = d + rect(2, 2, 332, 208, f, 'none', 0, 0) + starfield(6, 6, 324, 200, 40, 14)
    cx, cy, R = 168, 110, 62
    b += _cannon(cx, cy, R, 1.4) + arrow(cx + 6, cy - R * 1.4, cx + 42, cy - R * 1.4, '#8fc0ff', 3, 9)
    out = clip(2, 2, 332, 208, b) + T(168, 230, '빠르게 던질수록 멀리 간다(A, B, C 순서)', 12.5, INK, weight=700)
    d, f = grad([(0, '#141b3f'), (1, '#27336b')])
    b = d + rect(346, 2, 332, 208, f, 'none', 0, 0) + starfield(350, 6, 324, 200, 40, 15)
    cx, cy, R = 498, 112, 78
    b += circle(cx, cy, R, 'none', '#8fa3d8', 1.3, '5 4') + earth(cx, cy, 25)
    for a in (-90, 0, 90, 180):
        q = math.radians(a)
        x, y = cx + R * math.cos(q), cy + R * math.sin(q)
        tx, ty = math.sin(q), -math.cos(q)           # 북쪽에서 내려다보면 시계 반대 방향
        b += arrow(x - 12 * math.cos(q), y - 12 * math.sin(q), x - 38 * math.cos(q), y - 38 * math.sin(q), '#ff8f7a', 3.2, 9)
        b += arrow(x + 12 * tx, y + 12 * ty, x + 46 * tx, y + 46 * ty, '#8fc0ff', 3.2, 9) + moon(round(x, 1), round(y, 1), 10)
    b += T(cx - 60, 26, '운동 방향', 12, '#b9d6ff', 'end', 700) + T(cx + 9, 74, '중력', 12, '#ffb3a4', 'start', 700)
    out += clip(346, 2, 332, 208, b) + T(512, 230, '달은 중력 때문에 운동 방향이 계속 바뀐다', 12.5, INK, weight=700)
    return svg(680, 236, out)


# ── 예제·문제 그림 ────────────────────────────────────────
def fig_ex_throw():
    """예제 3: 가만히 놓은 A와 수평으로 던진 B"""
    b = rect(2, 34, 46, 118, '#eceff4', INK, 0, 1.2) + line(48, 152, 268, 152, INK, 1.4)
    b += line(60, 44, 60, 144, INK, 1.2, '4 3')
    b += path('M' + ' L'.join(f'{84 + 158 * t / 10:.1f},{34 + 110 * (t / 10) ** 2:.1f}' for t in range(11)), 'none', INK, 1.2, '4 3')
    b += _ball(60, 34, 7, '#ffffff', INK) + _ball(84, 34, 7, '#d5dae4', INK) + _ball(60, 145, 7, '#ffffff', GRAY) + _ball(242, 145, 7, '#eceff4', GRAY)
    b += T(60, 20, 'A', 12.5, INK, weight=700) + T(84, 20, 'B', 12.5, INK, weight=700)
    b += arrow(94, 34, 132, 34, INK, 2.2, 8) + T(140, 38, '10 m/s', 11.5, INK, 'start')
    return svg(272, 158, b)


def fig_ex_orbit():
    """예제 4: 지구 둘레를 도는 인공위성에서 a~d 방향"""
    cx, cy, R = 104, 110, 72
    b = circle(cx, cy, R, 'none', INK, 1.2, '5 4') + circle(cx, cy, 27, '#e3e7ef', INK, 1.3) + T(cx, cy + 4, '지구', 11.5, INK, weight=700)
    x, y = cx, cy - R
    b += arrow(x - 12, y, x - 50, y, INK, 2.2, 8) + arrow(x, y + 12, x, y + 38, INK, 2.2, 8) + arrow(x + 12, y, x + 50, y, INK, 2.2, 8) + arrow(x, y - 10, x, y - 32, INK, 2.2, 8)
    b += circle(x, y, 7, '#d5dae4', INK, 1.4)
    b += T(x - 60, y + 5, 'a', 13, INK, weight=700) + T(x + 11, y + 32, 'b', 13, INK, weight=700) + T(x + 60, y + 5, 'c', 13, INK, weight=700) + T(x + 11, y - 22, 'd', 13, INK, weight=700)
    q = math.radians(200)
    b += arrow(cx + (R + 14) * math.cos(math.radians(214)), cy + (R + 14) * math.sin(math.radians(214)), cx + (R + 14) * math.cos(math.radians(190)), cy + (R + 14) * math.sin(math.radians(190)), INK, 1.8, 8)
    b += T(cx - R - 8, cy + 34, '도는', 11, INK, 'end') + T(cx - R - 8, cy + 48, '방향', 11, INK, 'end')
    return svg(212, 190, group(b, 6, 0))


def fig_q_pairs():
    """마무리 1: 질량과 거리가 다른 두 물체"""
    b = ''
    for k, (s, m1, m2, gap, rr) in enumerate((('(가)', 'm', 'm', 90, 'r'), ('(나)', '2m', 'm', 90, 'r'), ('(다)', 'm', 'm', 180, '2r'))):
        y = 22 + 48 * k
        x1, x2 = 62, 62 + gap
        r1 = 14 if m1 == '2m' else 11
        b += T(16, y + 5, s, 12.5, INK, weight=700) + circle(x1, y, r1, '#e3e7ef', INK, 1.3) + circle(x2, y, 11, '#ffffff', INK, 1.3)
        for x, m in ((x1, m1), (x2, m2)):
            b += T(x, y + 4, m.replace('m', '<tspan font-style="italic">m</tspan>'), 11, INK, weight=700)
        b += line(x1, y + 20, x2, y + 20, INK, 1) + line(x1, y + 16.5, x1, y + 23.5, INK, 1) + line(x2, y + 16.5, x2, y + 23.5, INK, 1)
        b += rect((x1 + x2) / 2 - 10, y + 13, 20, 14, '#ffffff', 'none', 0, 0) + T((x1 + x2) / 2, y + 24, rr.replace('r', '<tspan font-style="italic">r</tspan>'), 11.5, INK)
    return svg(262, 150, b)


def fig_q_vt():
    """마무리 2: 자유 낙하 하는 물체의 시간-속력 그래프 (g = 10 m/s²)"""
    g = Graph(236, 172, (0, 3.6), (0, 36), '시간(초)', '속력(m/s)', L=36, R=14, Tm=24, B=40)
    g.xdrop = 31
    for t in (1, 2, 3):
        g.guide(t, 10 * t).xtick(t).ytick(10 * t)
    g.plot([(0, 0), (3.3, 33)], INK, 2.4)
    return svg(238, 174, g.render())


def fig_q_two():
    """마무리 3: 같은 높이에서 속력을 다르게 던진 A와 B"""
    b = rect(2, 34, 40, 112, '#eceff4', INK, 0, 1.2) + line(42, 146, 268, 146, INK, 1.4)
    for R, s in ((95, 'A'), (190, 'B')):
        b += path('M' + ' L'.join(f'{46 + R * t / 10:.1f},{28 + 112 * (t / 10) ** 2:.1f}' for t in range(11)), 'none', INK, 1.3, '4 3')
        b += _ball(46 + R, 140, 6.5, '#ffffff', INK) + T(46 + R + 12, 134, s, 12.5, INK, 'start', 700)
    b += _ball(46, 28, 6.5, '#d5dae4', INK) + arrow(56, 28, 92, 28, INK, 2.2, 8)
    for x1, x2, y, s in ((46, 141, 158, '10 m'), (46, 236, 176, '20 m')):
        b += line(x1, y, x2, y, INK, 1) + line(x1, y - 4, x1, y + 4, INK, 1) + line(x2, y - 4, x2, y + 4, INK, 1) + rect((x1 + x2) / 2 - 18, y - 7, 36, 14, '#ffffff', 'none', 0, 0) + T((x1 + x2) / 2, y + 4, s, 11.5, INK)
    return svg(272, 184, b)


def fig_q_cannon():
    """마무리 6: 높은 곳에서 수평으로 던진 물체"""
    cx, cy, R = 122, 90, 58
    b = _cannon(cx, cy, R, 1.4, True) + T(cx - 14, cy + 6, '지구', 12, INK, weight=700)
    b += arrow(cx + 7, cy - R * 1.4, cx + 36, cy - R * 1.4, INK, 2.2, 8)
    return svg(240, 178, b)
