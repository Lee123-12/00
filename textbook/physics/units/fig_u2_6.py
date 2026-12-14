"""Ⅱ-6 전자기 유도와 그 활용: 그림

색 약속: 자기장(자기력선) = 보라, 전류(유도 전류) = 주황, 힘 = 빨강, 자석이나 물체의 운동 = 파랑,
코일 도선 = 구리색, 자석의 N극 = 빨강, S극 = 파랑, 열이 생기는 곳 = 주황 물결
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_5 import FLOW, FLOW_LINE, FLOW_TEXT
from units.fig_u1_6 import block_arrow
from units.fig_u2_1 import panel
from units.fig_u2_2 import CUR, CUR_TEXT, ac_source, battery_h, bulb, cur, resistor_v, wire
from units.fig_u2_4 import MAG, MAG_TEXT, N_FILL, S_FILL, IRON, bar_magnet, v_magnet, mhead
from units.fig_u2_5 import (COPPER, PAPER, E_FILL, E_LINE, E_TEXT, U_FILL, U_LINE, U_TEXT,
                            helix, out_dot, in_cross, wfield, trace, flines, ell_arrow, rot_arrow, _P, _box3, _speaker)

N_TEXT, S_TEXT = '#c0392b', '#2f58a8'     # 코일에 생긴 극을 나타내는 글자


# ── 공용 도구 ─────────────────────────────────────────────
def galv(cx, cy, defl=0.0, ghost=None, w=50, h=40):
    """검류계. defl = 바늘이 기운 정도(−1 왼쪽 ~ +1 오른쪽), ghost = 비교용으로 흐리게 그린 바늘.
    도선은 상자의 왼쪽 가운데 (cx − w/2, cy)와 오른쪽 가운데 (cx + w/2, cy)에 잇는다."""
    b = rect(cx - w / 2, cy - h / 2, w, h, '#fff', INK, 6, 1.3)
    px, py = cx, cy + h / 2 - 6
    R = h - 13
    a0, a1 = math.radians(-138), math.radians(-42)
    b += (f'<path d="M{px + R * math.cos(a0):.1f},{py + R * math.sin(a0):.1f} A{R},{R} 0 0 1 '
          f'{px + R * math.cos(a1):.1f},{py + R * math.sin(a1):.1f}" fill="none" stroke="{MUTED}" stroke-width="1"/>')
    for k in range(-3, 4):
        a = math.radians(-90 + 16 * k)
        r1 = R - (7 if k == 0 else 4)
        b += line(px + r1 * math.cos(a), py + r1 * math.sin(a), px + R * math.cos(a), py + R * math.sin(a),
                  MUTED, 1.3 if k == 0 else 1)

    def needle(d, color, wd, dash=None):
        a = math.radians(-90 + 44 * d)
        L = R - 2
        return line(px, py, px + L * math.cos(a), py + L * math.sin(a), color, wd, dash)
    if ghost is not None:
        b += needle(ghost, '#aab3c2', 1.6, '3 2')
    b += needle(defl, INK, 1.9) + circle(px, py, 2.4, INK, 'none', 0)
    return b


def strand(x0, cy, R, pitch, rx, k, f1, f2):
    """helix의 k번째 앞쪽 가닥 위에서 f1 → f2 (0 = 위 끝, 1 = 아래 끝)로 가는 전류 화살표"""
    def pt(f):
        t = 2 * math.pi * k + math.pi * f
        return x0 + pitch * (t - math.pi) / (2 * math.pi) + rx * math.sin(t), cy - R * math.cos(t)
    (xa, ya), (xb, yb) = pt(f1), pt(f2)
    return arrow(xa, ya, xb, yb, CUR, 2.4, 9)


def pole(x, y, name, size=16):
    """코일에 생긴 극(글자)"""
    return T(x, y + size * 0.36, name, size, N_TEXT if name == 'N' else S_TEXT, weight=700, halo=True)


def vel(x1, y, x2, label='', w=2.6):
    """물체의 운동 방향(파랑)"""
    b = arrow(x1, y, x2, y, BLUE, w, 9)
    if label:
        b += T((x1 + x2) / 2, y - 9, label, 10.5, BLUE, weight=700)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 142, 58, '#fff', color, 9, 2)
                + T(x + 71, 39, title, 12.5, color, weight=700) + T(x + 71, 59, subt, 10.5, MUTED))
    b = node_(4, '① 전자기 유도', '렌츠 법칙, 발전기', MAG)
    b += node_(170, '② 코일에 의한 유도', '두 코일, 변압기', CUR_TEXT)
    b += node_(336, '③ 센서', '마이크, 금속 탐지기', GREEN)
    b += node_(502, '④ 무선 충전과 통신', '무선 충전기, 교통 카드', TEAL)
    for x in (146, 312, 478):
        b += arrow(x + 1, 43, x + 23, 43, MUTED, 1.8, 8)
    return svg(648, 86, b)


# ── 1. 전자기 유도 ────────────────────────────────────────
def _coil_set(ox, mag_x, move=0, defl=0.0, ghost=None, n=5, pitch=14, strong=False, cap='',
              fast=False, names=False, move_label='', ph=178):
    """코일-검류계-막대자석 한 벌(폭 208). mag_x = 패널 왼쪽에서 자석 왼쪽 끝(N극 쪽)까지의 거리,
    move = 자석의 운동(−1 왼쪽으로 넣는다, +1 오른쪽으로 뺀다, 0 정지)"""
    b = panel(ox, 4, 208, ph)
    x0, cy, R = ox + 24, 60, 24
    xe = x0 + n * pitch
    mh = 26 if strong else 18
    mag_x += ox
    mag = bar_magnet(mag_x, cy - mh / 2, 70, mh, True, 12 if strong else 11)
    inside = mag_x < xe + 10
    coil, _ = helix(x0, cy, R, n, pitch, rx=4, inner=mag if inside else '')
    b += coil + ('' if inside else mag)
    gx, gy = ox + 59, 136
    b += wire((x0, cy + R), (x0, gy), (gx - 25, gy)) + wire((xe, cy + R), (xe, gy), (gx + 25, gy))
    b += galv(gx, gy, defl, ghost)
    mx = mag_x + 35
    if move:
        L = 30 if fast else 22
        b += vel(mx - move * L, 32, mx + move * L, '', 3.6 if fast else 2.6)
    if move_label:
        b += T(mx, 20, move_label, 10.5, BLUE, weight=700)
    if names:
        b += T(x0 + 35, 26, '코일', 10.5, '#9a5b1e', weight=700)
        b += T(xe + 7, gy + 4, '검류계', 10.5, MUTED, 'start', 700)
    if cap:
        b += T(ox + 104, 174, cap, 11, INK, weight=700)
    return b


def fig_induction():
    b = _coil_set(4, 118, -1, 0.7, names=True, cap='(가) 자석을 넣을 때')
    b += _coil_set(216, 64, 0, 0.0, cap='(나) 자석이 멈춰 있을 때')
    b += _coil_set(428, 96, 1, -0.7, cap='(다) 자석을 뺄 때')
    return svg(640, 186, b)


def _lenz(ox, approach):
    b = panel(ox, 4, 316, 214)
    x0, cy, R, n, p, rx = ox + 44, 84, 30, 6, 17, 5
    xe = x0 + n * p
    coil, _ = helix(x0, cy, R, n, p, rx=rx)
    b += coil
    # 코일 속 유도 전류의 자기장
    b += (arrow(x0 + 4, cy, xe - 2, cy, MAG, 2.6, 10) if approach else arrow(xe - 2, cy, x0 + 4, cy, MAG, 2.6, 10))
    b += T((x0 + xe) / 2, cy - R - 10, '유도 전류의 자기장', 10.5, MAG_TEXT, weight=700)
    # 앞쪽 가닥의 전류: 가까이 할 때 아래로, 멀리할 때 위로
    for k in (2, 5):
        b += strand(x0, cy, R, p, rx, k, 0.58, 0.9) if approach else strand(x0, cy, R, p, rx, k, 0.42, 0.1)
    # 코일에 생긴 극
    b += pole(x0 - 30, cy, 'S' if approach else 'N') + pole(xe + 30, cy, 'N' if approach else 'S')
    # 막대자석(N극이 코일 쪽)과 운동, 힘
    mx = ox + 198
    b += bar_magnet(mx, cy - 13, 92, 26, True, 13)
    s = -1 if approach else 1
    b += vel(mx + 46 - s * 28, cy - 26, mx + 46 + s * 28)
    b += T(mx + 46, cy - 38, '자석의 운동', 10.5, BLUE, weight=700)
    b += arrow(mx + 46 + s * 28, cy + 26, mx + 46 - s * 28, cy + 26, RED, 2.6, 9)
    b += T(mx + 46, cy + 46, '자석이 받는 힘', 10.5, RED, weight=700)
    # 검류계와 바깥 회로의 전류
    gx, gy = (x0 + xe) / 2, 166
    b += wire((x0, cy + R), (x0, gy), (gx - 25, gy)) + wire((xe, cy + R), (xe, gy), (gx + 25, gy))
    b += galv(gx, gy, 0.7 if approach else -0.7)
    if approach:
        b += cur(xe, cy + R + 14, xe, gy - 12) + cur(x0, gy - 12, x0, cy + R + 14)
    else:
        b += cur(x0, cy + R + 14, x0, gy - 12) + cur(xe, gy - 12, xe, cy + R + 14)
    b += T(ox + 158, 208, '(가) N극을 가까이 할 때: 서로 밀어낸다' if approach else '(나) N극을 멀리할 때: 서로 끌어당긴다',
           11, INK, weight=700)
    return b


def fig_lenz():
    return svg(640, 222, _lenz(4, True) + _lenz(324, False))


def fig_factors():
    b = _coil_set(4, 118, -1, 0.95, 0.6, fast=True, move_label='빠르게', cap='(가) 자석을 빠르게 넣을 때')
    b += _coil_set(216, 118, -1, 0.95, 0.6, strong=True, move_label='센 자석', cap='(나) 센 자석을 넣을 때')
    b += _coil_set(428, 118, -1, 0.95, 0.6, n=10, pitch=7, move_label='', cap='(다) 감은 수가 많을 때')
    return svg(640, 186, b)


# ── 발전기 ────────────────────────────────────────────────
RING = '#d9a066'


def _gen3d(x0, y0, names=True, moves=True, currents=True):
    """비스듬히 본 발전기(폭 약 400). 전동기 그림(Ⅱ-5)과 같은 배치에 정류자 대신 슬립 링 2개를 달았다.
    앞에서 보아 시계 방향으로 돌리면 오른쪽 변은 아래로, 왼쪽 변은 위로 움직이고,
    유도 전류는 오른쪽 변에서 뒤 → 앞, 왼쪽 변에서 앞 → 뒤로 흐른다."""
    P = lambda X, Y, D: _P(X, Y, D, x0, y0)
    hw, hd = 56, 50
    FL, FR, BL, BR = P(-hw, 0, -hd), P(hw, 0, -hd), P(-hw, 0, hd), P(hw, 0, hd)
    b = _box3(-150, -112, -46, 46, -46, 46, N_FILL, x0, y0, '#f0aaa4')
    nx, ny = P(-131, 0, -46)
    b += T(nx, ny + 5, 'N', 15, '#fff', weight=700)
    b += line(*P(0, 0, hd + 30), *P(0, 0, -hd - 58), '#9aa3b2', 3)                       # 회전축
    b += line(*BL, *BR, COPPER, 3) + line(*FL, *BL, COPPER, 3) + line(*FR, *BR, COPPER, 3)
    RA, RB = P(0, 0, -hd - 20), P(0, 0, -hd - 46)                                         # 슬립 링 중심
    b += wire(FL, P(-12, 0, -hd), (RA[0] - 6, RA[1] - 4), w=2.4, color=COPPER)
    b += wire(FR, P(12, 0, -hd - 6), (RB[0] + 8, RB[1] - 2), w=2.4, color=COPPER)

    def seg(A, B_, t1, t2):
        return (A[0] + (B_[0] - A[0]) * t1, A[1] + (B_[1] - A[1]) * t1,
                A[0] + (B_[0] - A[0]) * t2, A[1] + (B_[1] - A[1]) * t2)
    if currents:
        b += cur(*seg(BR, FR, 0.55, 0.88)) + cur(*seg(BL, BR, 0.58, 0.8)) + cur(*seg(FL, BL, 0.12, 0.4))
    if moves:   # 왼쪽 변은 위로, 오른쪽 변은 아래로 움직인다
        lx, ly = P(-hw, 0, -hd * 0.45)
        rx_, ry_ = P(hw, 0, hd * 0.3)
        b += arrow(lx, ly - 5, lx, ly - 50, BLUE, 2.6) + T(lx - 8, ly - 40, '운동', 10.5, BLUE, 'end', 700)
        b += arrow(rx_, ry_ + 5, rx_, ry_ + 50, BLUE, 2.6) + T(rx_ - 8, ry_ + 46, '운동', 10.5, BLUE, 'end', 700)
    b += _box3(112, 150, -46, 46, -46, 46, S_FILL, x0, y0, '#a9bde6')
    sx, sy = P(131, 0, -46)
    b += T(sx, sy + 5, 'S', 15, '#fff', weight=700)
    # 슬립 링(코일과 함께 돈다)과 브러시(고정)
    r = 10
    for (cx_, cy_) in (RA, RB):
        b += circle(cx_, cy_, r, RING, INK, 1.2) + circle(cx_, cy_, 3, '#9aa3b2', INK, 0.8)
    for (cx_, cy_) in (RA, RB):
        b += rect(cx_ - 5, cy_ + r, 10, 9, '#4a4f57', INK, 1, 1)
    xb = x0 + 34
    yb = y0 + 74
    b += wire((RA[0], RA[1] + r + 9), (RA[0], yb), (xb - 11, yb))
    b += wire((RB[0], RB[1] + r + 9), (RB[0], yb + 18), (xb + 30, yb + 18), (xb + 30, yb), (xb + 11, yb))
    b += bulb(xb, yb, 11, 0.6)
    # 회전: 앞에서 보아 시계 방향(바깥에서 돌린다)
    ax_, ay_ = P(0, 0, hd + 30)
    b += rot_arrow(ax_, ay_, 24, -170, -20) + T(ax_ + 30, ay_ - 16, '돌린다', 10.5, INK, 'start', 700)
    if names:
        mx, my = P(-hw * 0.45, 0, hd)
        b += T(mx, my - 8, '코일', 10.5, '#9a5b1e', weight=700)
        b += line(RB[0] - 11, RB[1] + 2, RB[0] - 40, RB[1] + 24, '#9aa3b2', 1)
        b += T(RB[0] - 42, RB[1] + 36, '슬립 링', 10.5, '#9a5b1e', 'end', 700)
        b += line(RB[0] - 5, RB[1] + r + 6, RB[0] - 24, RB[1] + 44, '#9aa3b2', 1)
        b += T(RB[0] - 26, RB[1] + 56, '브러시', 10.5, MUTED, 'end', 700)
        b += T(xb + 46, yb + 4, '전구', 10.5, MUTED, 'start', 700)
    return b


def _gen_icon(cx, cy, alpha):
    """앞에서 본 코일의 방향(작은 그림). alpha = 변 P의 화면 각도(도)"""
    a = math.radians(alpha)
    R = 13
    b = circle(cx, cy, R, 'none', '#c3cad6', 1, '2 2')
    px, py = cx + R * math.cos(a), cy + R * math.sin(a)
    qx, qy = cx - R * math.cos(a), cy - R * math.sin(a)
    b += line(px, py, qx, qy, COPPER, 2.4) + circle(px, py, 3, CUR, 'none', 0)
    return b


def fig_generator():
    b = panel(4, 4, 404, 226) + _gen3d(205, 104)
    b += arrow(20, 22, 60, 22, MAG, 2, 8) + T(66, 26, '자기장', 10.5, MAG_TEXT, 'start', 700)
    b += T(206, 222, '(가) 발전기의 구조', 11.5, INK, weight=700)
    # (나) 코일이 한 바퀴 도는 동안의 유도 전류
    b += panel(416, 4, 220, 226)
    gx0, gy0, Tw, amp = 434, 144, 168, 42
    b += T(gx0 + Tw / 2, 24, '앞에서 본 코일의 방향', 10, MUTED, weight=700)
    for k in range(5):
        x = gx0 + Tw * k / 4
        b += _gen_icon(x, 48, -90 + 90 * k)
        b += line(x, 66, x, gy0 + amp + 6, '#d5dbe6', 1, '3 3')
    b += line(gx0, gy0, gx0 + Tw + 10, gy0, GRAY, 1.2) + line(gx0, gy0 - amp - 18, gx0, gy0 + amp + 8, GRAY, 1.2)
    pts = ' '.join(f'{gx0 + t:.1f},{gy0 - amp * math.sin(2 * math.pi * t / Tw):.1f}' for t in range(0, Tw + 1, 2))
    b += f'<polyline points="{pts}" fill="none" stroke="{CUR}" stroke-width="2.2"/>'
    b += f'<g transform="rotate(-90 {gx0 - 8} {gy0 - 4})">' + T(gx0 - 8, gy0 - 4, '유도 전류', 10, CUR_TEXT, weight=700) + '</g>'
    b += T(gx0 + Tw + 10, gy0 + 16, '시간', 10, MUTED, 'end')
    b += T(gx0 + Tw / 4, gy0 - amp - 8, '최대', 10, CUR_TEXT, weight=700, halo=True)
    b += T(gx0 + 3 * Tw / 4, gy0 + amp + 18, '반대 방향 최대', 10, CUR_TEXT, weight=700, halo=True)
    b += T(526, 222, '(나) 한 바퀴 동안의 유도 전류', 11.5, INK, weight=700)
    return svg(640, 234, b)


# ── 2. 코일에 의한 전자기 유도 ────────────────────────────
def switch(x1, x2, y, closed=False):
    """스위치: 두 단자와 막대"""
    b = (line(x1, y, x2, y, INK, 1.6) if closed else line(x1, y, x2 - 3, y - 13, INK, 1.6))
    return b + circle(x1, y, 2.8, '#fff', INK, 1.3) + circle(x2, y, 2.8, '#fff', INK, 1.3)


def vhelix(cx, y0, Rx, n, pitch, ry=5, right=False, inner=''):
    """세로로 세운 코일(축이 위아래). 위 끝에서 시작해 아래 끝에서 끝나며, 두 끝은 모두 왼쪽(right면 오른쪽)에 있다.
    조금 위에서 내려다본 모습이므로 각 고리의 아래쪽 절반이 앞쪽이다.
    반환: (svg, 아래 끝 좌표)"""
    s = 1 if right else -1
    N = 48 * n
    pts = []
    for i in range(N + 1):
        t = 2 * math.pi * n * i / N
        pts.append((cx + s * Rx * math.cos(t), y0 + pitch * t / (2 * math.pi) + ry * math.sin(t), math.sin(t) > 1e-9))
    runs, run = [], [pts[0]]
    for q in pts[1:]:
        run.append(q)
        if q[2] != run[-2][2] and len(run) > 2:
            runs.append(run)
            run = [q]
    runs.append(run)
    pl = lambda r, c, w: wire(*[(x, y) for x, y, _ in r], w=w, color=c)
    b = ''.join(pl(r, '#d9b48f', 1.2) for r in runs if not r[len(r) // 2][2])
    b += inner
    b += ''.join(pl(r, COPPER, 2.2) for r in runs if r[len(r) // 2][2])
    return b, (cx + s * Rx, y0 + pitch * n)


def _graph_axes(x0, y0, w, h_up, h_dn, title, color):
    return (line(x0, y0, x0 + w, y0, GRAY, 1.1) + line(x0, y0 - h_up, x0, y0 + h_dn, GRAY, 1.1)
            + T(x0 + 4, y0 - h_up - 4, title, 10, color, 'start', 700) + T(x0 + w, y0 + 14, '시간', 9.5, MUTED, 'end'))


def fig_two_coils():
    b = panel(4, 4, 346, 214)
    cy, R = 74, 26
    rod = lambda x1, x2: rect(x1, cy - 8, x2 - x1, 16, IRON, 'none', 0, 0)
    b += rect(24, cy - 8, 310, 16, IRON, INK, 2, 1.1)
    x1, x2, n, p = 50, 214, 5, 14
    c1, _ = helix(x1, cy, R, n, p, rx=4, tube=False, inner=rod(x1 - 8, x1 + n * p + 8))
    c2, _ = helix(x2, cy, R, n, p, rx=4, tube=False, inner=rod(x2 - 8, x2 + n * p + 8))
    b += c1 + c2
    e1, e2 = x1 + n * p, x2 + n * p
    yb = 160
    # 1차 회로: 전지(+극이 왼쪽)와 스위치
    b += wire((x1, cy + R), (x1, yb), (x1 + 16, yb)) + battery_h(x1 + 20, yb, True)
    b += wire((x1 + 24, yb), (x1 + 40, yb)) + switch(x1 + 40, x1 + 60, yb) + wire((x1 + 60, yb), (e1, yb), (e1, cy + R))
    b += T(x1 + 20, yb + 26, '전지', 10, MUTED, weight=700) + T(x1 + 50, yb + 26, '스위치', 10, MUTED, weight=700)
    # 2차 회로: 검류계
    gx = (x2 + e2) / 2
    b += wire((x2, cy + R), (x2, yb), (gx - 25, yb)) + wire((e2, cy + R), (e2, yb), (gx + 25, yb)) + galv(gx, yb)
    b += T(e2 + 8, yb + 26, '검류계', 10, MUTED, 'start', 700)
    b += T((x1 + e1) / 2, 30, '1차 코일', 10.5, '#9a5b1e', weight=700) + T((x2 + e2) / 2, 30, '2차 코일', 10.5, '#9a5b1e', weight=700)
    b += T(318, cy - 14, '철심', 10, MUTED, weight=700)
    b += T(176, 210, '(가) 철심에 감은 두 코일', 11.5, INK, weight=700)
    # (나) 스위치를 닫고 열 때의 전류
    b += panel(358, 4, 278, 214)
    gx0, w, t1, t2 = 376, 244, 426, 540
    ya, yb2 = 74, 148
    b += _graph_axes(gx0, ya, w, 42, 6, '1차 코일의 전류', INK)
    pts = []
    for x in range(gx0, gx0 + w + 1, 2):
        if x < t1:
            v = 0
        elif x < t2:
            v = 1 - math.exp(-(x - t1) / 5)
        else:
            v = (1 - math.exp(-(t2 - t1) / 5)) * math.exp(-(x - t2) / 5)
        pts.append(f'{x},{ya - 32 * v:.1f}')
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b += _graph_axes(gx0, yb2, w, 40, 40, '2차 코일의 유도 전류', CUR_TEXT)
    pts = []
    for x in range(gx0, gx0 + w + 1, 1):
        v = (math.exp(-(x - t1) / 7) if x >= t1 else 0) - (math.exp(-(x - t2) / 7) if x >= t2 else 0)
        pts.append(f'{x},{yb2 - 34 * v:.1f}')
    b += f'<polyline points="{" ".join(pts)}" fill="none" stroke="{CUR}" stroke-width="2"/>'
    for t, lab in ((t1, '스위치를 닫는 순간'), (t2, '스위치를 여는 순간')):
        b += line(t, ya - 36, t, ya + 6, '#c3cad6', 1, '3 3') + line(t, yb2 - 34, t, yb2 + 40, '#c3cad6', 1, '3 3')
        b += T(t, 204 - 12, lab, 9.5, MUTED, weight=700)
    b += T(497, 210, '(나) 스위치를 닫고 열 때', 11.5, INK, weight=700)
    return svg(640, 222, b)


def fig_transformer():
    b = panel(4, 4, 330, 206)
    # 철심(사각 고리)
    L, Tp, Rt, Bt, th = 96, 28, 262, 166, 22
    core = (f'<path d="M{L},{Tp} H{Rt} V{Bt} H{L} Z M{L + th},{Tp + th} V{Bt - th} H{Rt - th} V{Tp + th} Z" '
            f'fill="{IRON}" fill-rule="evenodd" stroke="{INK}" stroke-width="1.2"/>')
    b += core
    leg = lambda x: rect(x, 56, th, 82, IRON, 'none', 0, 0)
    c1, end1 = vhelix(L + th / 2, 58, 19, 6, 12, inner=leg(L))
    c2, end2 = vhelix(Rt - th / 2, 64, 19, 4, 15, right=True, inner=leg(Rt - th))
    b += c1 + c2
    # 1차 회로(교류 전원), 2차 회로(전구)
    sx = 42
    b += wire((L + th / 2 - 19, 58), (sx, 58), (sx, 84)) + ac_source(sx, 97) + wire((sx, 110), (sx, end1[1]), end1)
    bx = 302
    b += wire((Rt - th / 2 + 19, 64), (bx, 64), (bx, 86)) + bulb(bx, 97, 11, 0.5) + wire((bx, 108), (bx, end2[1]), end2)
    b += T(sx + 6, 150, '교류 전원', 10, MUTED, weight=700)
    b += T(L + th / 2, Bt + 16, '1차 코일', 10.5, '#9a5b1e', weight=700) + T(Rt - th / 2, Bt + 16, '2차 코일', 10.5, '#9a5b1e', weight=700)
    b += T((L + Rt) / 2, (Tp + Bt) / 2 + 4, '철심', 10.5, MUTED, weight=700)
    for y, x1_, x2_ in ((Tp + th / 2, 150, 208), (Bt - th / 2, 208, 150)):
        b += arrow(x1_, y, x2_, y, MAG, 2.2, 8)
    b += T((L + Rt) / 2, Tp - 8, '변하는 자기장이 철심을 따라 돈다', 10, MAG_TEXT, weight=700)
    b += T(169, 204, '(가) 변압기의 구조', 11.5, INK, weight=700)
    # (나) 발전소에서 가정까지
    b += panel(342, 4, 294, 206)
    steps = [('발전소', '전기를 만든다', INK), ('변전소', '전압을 높인다', CUR_TEXT), ('송전선', '먼 곳으로 보낸다', INK),
             ('변전소', '전압을 낮춘다', CUR_TEXT), ('주상 변압기', '한 번 더 낮춘다', CUR_TEXT), ('가정', '220 V로 쓴다', INK)]
    for k, (name, what, col) in enumerate(steps):
        y = 14 + k * 29
        b += rect(360, y, 96, 22, '#fff', col if col != INK else '#9aa3b2', 6, 1.4) + T(408, y + 15, name, 10.5, col, weight=700)
        b += T(466, y + 15, what, 10, MUTED, 'start', 700)
        if k < len(steps) - 1:
            b += arrow(408, y + 23, 408, y + 28, MUTED, 1.3, 4)
    b += T(489, 204, '(나) 발전소에서 가정까지', 11.5, INK, weight=700)
    return svg(640, 214, b)


# ── 3. 센서 ───────────────────────────────────────────────
def _vib(cx, cy, horizontal=True, L=17, label='진동'):
    """진동(파란 양쪽 화살표)"""
    if horizontal:
        b = arrow(cx, cy, cx - L, cy, BLUE, 2.2, 8) + arrow(cx, cy, cx + L, cy, BLUE, 2.2, 8)
        return b + (T(cx, cy - 9, label, 10, BLUE, weight=700, halo=True) if label else '')
    b = arrow(cx, cy, cx, cy - L, BLUE, 2.2, 8) + arrow(cx, cy, cx, cy + L, BLUE, 2.2, 8)
    return b + (T(cx + 10, cy + 4, label, 10, BLUE, 'start', 700, halo=True) if label else '')


def _mic_spk(px, mic):
    b = panel(px, 4, 312, 252)
    ox, oy = px + 22, 42
    b += _speaker(ox, oy, labels=True, force=not mic, current_in_top=True)
    b += T(ox + 30, oy - 12, '영구 자석', 10.5, INK, weight=700)
    b += _vib(ox + 156, oy + 80)
    cy = oy + 80
    if mic:   # 소리가 들어온다
        for k in range(3):
            xx = ox + 222 + 15 * k
            b += (f'<path d="M{xx + 9},{cy - 28 - 7 * k} Q{xx - 9},{cy} {xx + 9},{cy + 28 + 7 * k}" fill="none" '
                  f'stroke="{GRAY}" stroke-width="1.6"/>')
        b += arrow(ox + 282, cy - 56, ox + 238, cy - 56, GRAY, 2, 8) + T(ox + 260, cy - 64, '소리', 10.5, MUTED, weight=700)
    else:     # 소리가 나간다
        for r in (22, 36, 50):
            b += (f'<path d="M{ox + 218 + r * 0.25},{cy - r} A{r},{r} 0 0 1 {ox + 218 + r * 0.25},{cy + r}" fill="none" '
                  f'stroke="{GRAY}" stroke-width="1.6"/>')
        b += arrow(ox + 236, cy - 62, ox + 280, cy - 62, GRAY, 2, 8) + T(ox + 258, cy - 70, '소리', 10.5, MUTED, weight=700)
        b += T(ox + 92, oy + 28, '힘', 11, RED, 'middle', 700)
    b += T(ox + 61, oy + 190, '코일', 10.5, CUR_TEXT, weight=700) + line(ox + 61, oy + 178, ox + 61, oy + 120, '#d9a77a', 1)
    b += wire((ox + 98, oy + 112), (ox + 98, oy + 188), (ox + 136, oy + 188), color=CUR)
    b += wire((ox + 104, oy + 112), (ox + 104, oy + 182), (ox + 136, oy + 182), color=CUR)
    if mic:
        b += arrow(ox + 138, oy + 185, ox + 166, oy + 185, CUR, 2.4, 9)
        b += T(ox + 172, oy + 189, '전기 신호가 나간다', 10.5, CUR_TEXT, 'start', 700)
        b += T(px + 156, 248, '(가) 마이크: 소리 → 전기 신호', 11.5, INK, weight=700)
    else:
        b += arrow(ox + 166, oy + 185, ox + 138, oy + 185, CUR, 2.4, 9)
        b += T(ox + 172, oy + 189, '전기 신호가 들어온다', 10.5, CUR_TEXT, 'start', 700)
        b += T(px + 156, 248, '(나) 스피커: 전기 신호 → 소리', 11.5, INK, weight=700)
    return b


def fig_mic():
    return svg(640, 260, _mic_spk(4, True) + _mic_spk(324, False))


def _spk_icon(x, cy, s=1.0):
    """작은 스피커 기호와 소리"""
    b = rect(x, cy - 9 * s, 12 * s, 18 * s, '#9aa3b2', INK, 2, 1.2)
    b += poly([(x + 12 * s, cy - 9 * s), (x + 30 * s, cy - 22 * s), (x + 30 * s, cy + 22 * s), (x + 12 * s, cy + 9 * s)], '#d5dbe6', INK, 1.2)
    for r in (10, 18):
        b += (f'<path d="M{x + 34 * s},{cy - r * s} A{r * s},{r * s} 0 0 1 {x + 34 * s},{cy + r * s}" fill="none" '
              f'stroke="{GRAY}" stroke-width="1.5"/>')
    return b


def fig_guitar():
    b = panel(4, 4, 632, 154)
    sy, x1, x2, mx = 40, 40, 300, 170
    b += f'<path d="M{x1},{sy} Q{mx},{sy - 28} {x2},{sy}" fill="none" stroke="#b8c0cc" stroke-width="1.5" stroke-dasharray="4 3"/>'
    b += f'<path d="M{x1},{sy} Q{mx},{sy + 28} {x2},{sy}" fill="none" stroke="#b8c0cc" stroke-width="1.5" stroke-dasharray="4 3"/>'
    b += line(x1, sy, x2, sy, '#6b7383', 2.4) + circle(x1, sy, 3, INK, 'none', 0) + circle(x2, sy, 3, INK, 'none', 0)
    b += _vib(mx + 52, sy, False, 13)
    b += T(x2 + 8, sy - 6, '쇠줄', 10.5, INK, 'start', 700) + T(x2 + 8, sy + 8, '(자석 때문에 자기화된다)', 9.5, MUTED, 'start')
    # 픽업: 세운 자석과 그 둘레에 감은 코일
    mag = v_magnet(mx - 9, 68, 18, 70, True, 10)
    coil, end = vhelix(mx, 78, 22, 6, 8, ry=5, right=True, inner=mag)
    b += mag + coil
    for dx in (-5, 5):
        b += (f'<path d="M{mx + dx},{67} Q{mx + dx * 2.2},{56} {mx + dx * 1.6},{sy + 5}" fill="none" stroke="{MAG}" stroke-width="1.3"/>')
    b += T(mx - 32, 100, '자석', 10.5, INK, 'end', 700) + T(mx - 32, 116, '코일', 10.5, '#9a5b1e', 'end', 700)
    b += T(mx - 32, 132, '픽업', 10.5, MUTED, 'end', 700)
    # 신호: 코일 → 증폭기 → 스피커
    b += wire((mx + 22, 78), (mx + 40, 78), (mx + 40, 94), (380, 94), color=CUR) + wire(end, (mx + 46, end[1]), (mx + 46, 106), (380, 106), color=CUR)
    b += arrow(300, 86, 340, 86, CUR, 2.4, 9) + T(320, 122, '전기 신호', 10, CUR_TEXT, weight=700)
    b += rect(380, 80, 84, 40, '#e9edf3', INK, 6, 1.3) + T(422, 105, '증폭기', 11, INK, weight=700)
    b += wire((464, 100), (500, 100)) + _spk_icon(502, 100)
    b += T(560, 144, '스피커', 10.5, MUTED, weight=700)
    return svg(640, 162, b)


def _bell(x, y):
    """경보기"""
    b = f'<path d="M{x - 9},{y + 6} Q{x - 9},{y - 10} {x},{y - 10} Q{x + 9},{y - 10} {x + 9},{y + 6} Z" fill="#f2c94c" stroke="{INK}" stroke-width="1.2"/>'
    b += line(x - 11, y + 6, x + 11, y + 6, INK, 1.4) + circle(x, y + 9, 2.4, INK, 'none', 0)
    for a in (-30, -150):
        t = math.radians(a)
        b += line(x + 14 * math.cos(t), y - 2 + 14 * math.sin(t), x + 19 * math.cos(t), y - 2 + 19 * math.sin(t), RED, 1.6)
    return b


def fig_metal():
    b = panel(4, 4, 312, 206)
    cx, cy = 136, 78
    # 손잡이와 본체
    b += line(cx + 18, cy - 12, 252, 22, '#6b7383', 5) + rect(236, 12, 46, 22, '#e9edf3', INK, 5, 1.2) + _bell(298, 24)
    # 땅과 금속
    b += rect(14, 136, 292, 64, WOOD, 'none', 0, 0) + line(14, 136, 306, 136, '#a38b6d', 1.4)
    gy = 170
    b += f'<ellipse cx="{cx}" cy="{gy}" rx="26" ry="7" fill="#c9ced8" stroke="{INK}" stroke-width="1.2"/>'
    b += ell_arrow(cx, gy, 40, 12, CUR, 1.8)
    b += T(cx + 48, gy + 4, '금속 속 유도 전류', 10, CUR_TEXT, 'start', 700)
    # 탐지 코일의 변하는 자기장
    for dx in (-22, 0, 22):
        b += line(cx + dx, cy + 18, cx + dx * 1.2, gy - 14, MAG, 1.4) + mhead(cx + dx * 1.1, 122, dx * 0.009, 1, 7)
    b += T(cx + 40, 116, '변하는 자기장', 10, MAG_TEXT, 'start', 700)
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="78" ry="17" fill="none" stroke="{COPPER}" stroke-width="3.4"/>'
    b += T(cx - 84, cy - 22, '탐지 코일(교류)', 10.5, '#9a5b1e', 'start', 700)
    b += T(160, 202, '(가) 금속 탐지기', 11.5, INK, weight=700)
    # (나) 도난 방지 장치
    b += panel(324, 4, 312, 206)
    for gx in (350, 586):
        b += rect(gx, 36, 24, 138, '#e9edf3', INK, 6, 1.2) + rect(gx + 5, 46, 14, 118, 'none', COPPER, 4, 1.8)
    for k, y in enumerate((62, 104, 146)):
        bend = (-14, 0, 14)[k]
        b += (f'<path d="M376,{y} Q480,{y + bend} 584,{y}" fill="none" stroke="{MAG}" stroke-width="1.2" stroke-dasharray="5 3"/>')
    b += _bell(362, 22)
    # 상품과 태그
    bx, by = 446, 96
    b += f'<path d="M{bx + 10},{by} Q{bx + 10},{by - 16} {bx + 24},{by - 16} Q{bx + 38},{by - 16} {bx + 38},{by}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += rect(bx, by, 48, 52, '#f6e7cf', INK, 4, 1.3)
    b += rect(bx + 30, by + 26, 22, 26, '#fff', INK, 3, 1.1)
    for k in range(3):
        b += rect(bx + 33 + 2 * k, by + 29 + 2 * k, 16 - 4 * k, 20 - 4 * k, 'none', COPPER, 2, 1)
    b += vel(bx + 4, by + 62, bx + 60, '', 2.4)
    b += T(bx + 62, by + 40, '태그', 10, '#9a5b1e', 'start', 700)
    b += T(362, 190 - 6, '출입구 코일', 10, MUTED, weight=700) + T(598, 190 - 6, '출입구 코일', 10, MUTED, weight=700)
    b += T(480, 202, '(나) 도난 방지 장치', 11.5, INK, weight=700)
    return svg(640, 214, b)


def _gear(cx, cy, r_out, r_in, n):
    pts = []
    for k in range(n):
        a0 = 2 * math.pi * k / n
        h = math.pi / n
        for a, r in ((a0, r_in), (a0 + 0.15 * h, r_out), (a0 + 0.85 * h, r_out), (a0 + h, r_in)):
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
        pts.append((cx + r_in * math.cos(a0 + 2 * h), cy + r_in * math.sin(a0 + 2 * h)))
    return poly(pts, IRON, INK, 1.2)


def _car_top(x, y):
    """위에서 본 자동차(오른쪽으로 달린다)"""
    b = rect(x, y, 58, 30, LBLUE, INK, 8, 1.3)
    b += rect(x + 34, y + 4, 10, 22, '#9fb6dd', INK, 2, 1) + rect(x + 8, y + 5, 8, 20, '#9fb6dd', INK, 2, 1)
    return b


def fig_traffic():
    b = panel(4, 4, 312, 196)
    b += rect(14, 30, 292, 110, '#c9ced8', 'none', 0, 0)
    b += line(14, 85, 306, 85, '#fff', 2.4, '12 8') + line(250, 88, 250, 140, '#fff', 4)
    b += T(256, 104, '정지선', 9.5, '#fff', 'start', 700)
    b += rect(186, 94, 54, 38, 'none', COPPER, 3, 2.2, ' stroke-dasharray="6 3"')
    b += _car_top(86, 98) + vel(150, 113, 178, '', 2.4)
    b += wire((213, 132), (213, 160), (232, 160), w=1.6, color=COPPER)
    b += rect(232, 148, 64, 24, '#e9edf3', INK, 5, 1.2) + T(264, 164, '감지기', 10, INK, weight=700)
    b += T(150, 156, '땅속에 묻은 코일', 10, '#9a5b1e', 'end', 700) + line(152, 152, 186, 132, '#c3a07e', 1)
    b += T(160, 190, '(가) 차량 감지 장치', 11.5, INK, weight=700)
    # (나) 바퀴 회전 속도 센서
    b += panel(324, 4, 312, 196)
    gx, gy = 404, 98
    b += _gear(gx, gy, 54, 45, 14) + circle(gx, gy, 9, '#d5dbe6', INK, 1.2)
    b += rot_arrow(gx, gy, 28, 200, 320)
    b += T(gx, gy + 76, '톱니바퀴(바퀴와 함께 돈다)', 10, MUTED, weight=700)
    mag = bar_magnet(466, gy - 7, 40, 14, True, 9)
    coil, _ = helix(474, gy, 11, 4, 6, rx=2, tube=False, inner=mag)
    b += mag + coil
    b += wire((474, gy + 11), (474, gy + 30), (520, gy + 30), color=CUR) + wire((498, gy + 11), (498, gy + 24), (520, gy + 24), color=CUR)
    b += T(486, gy - 22, '자석과 코일', 10, '#9a5b1e', weight=700)
    # 유도 전류(펄스)
    x0_, y0_ = 528, gy + 27
    b += line(x0_, y0_, 626, y0_, GRAY, 1) + line(x0_, y0_ - 26, x0_, y0_ + 26, GRAY, 1)
    pts = ' '.join(f'{x0_ + t:.1f},{y0_ - 18 * math.sin(2 * math.pi * t / 16):.1f}' for t in range(0, 97, 2))
    b += f'<polyline points="{pts}" fill="none" stroke="{CUR}" stroke-width="1.8"/>'
    b += T(x0_ + 2, y0_ - 32, '유도 전류', 10, CUR_TEXT, 'start', 700)
    b += T(480, 190, '(나) 바퀴 회전 속도 센서', 11.5, INK, weight=700)
    return svg(640, 204, b)


# ── 4. 무선 충전과 무선 통신 ──────────────────────────────
def _pad_lines(cx, cy, radii, box, seeds, rx_y=None, rx_radii=()):
    """평평한 코일(단면)의 자기력선. 왼쪽 도선은 ⊙, 오른쪽 도선은 ⊗ (코일 안쪽 자기장은 위쪽)"""
    wires = [(cx - r, cy, 1.0) for r in radii] + [(cx + r, cy, -1.0) for r in radii]
    fn = lambda x, y: wfield(wires, x, y)
    lines = []
    for sx in seeds:
        fwd = trace(fn, cx + sx, cy, box, step=1.0, max_len=2400)
        if len(fwd) > 2 and math.dist(fwd[0], fwd[-1]) < 3:     # 닫힌 곡선
            lines.append(fwd)
            continue
        back = trace(fn, cx + sx, cy, box, step=1.0, max_len=2400, sgn=-1)
        lines.append(back[::-1] + fwd[1:])                         # 자기장 방향 순서로 잇는다
    return wires, lines


def fig_wireless():
    b = panel(4, 4, 380, 232)
    cx, cy, ry = 190, 140, 80
    b += rect(40, 128, 300, 26, '#e9edf3', '#9aa3b2', 6, 1.2)
    b += rect(70, 62, 240, 32, '#f4f6fa', '#9aa3b2', 8, 1.2)
    b += rect(150, 66, 80, 12, '#d6efe0', '#2f8a57', 3, 1) + T(190, 76, '배터리', 8.5, GREEN, weight=700)
    box = (12, 12, 380, 206)
    wires, lines = _pad_lines(cx, cy, (30, 40, 50), box, (-22, -11, -4, 4, 11, 22))
    b += flines(lines, box, 1.3, (0.22,))
    for x, y, i in wires:
        b += out_dot(x, y, 5.2) if i > 0 else in_cross(x, y, 5.2)
    for r in (28, 36, 44):
        for x in (cx - r, cx + r):
            b += circle(x, ry + 6, 3.6, COPPER, INK, 0.8)
    b += T(306, 56, '스마트폰', 10.5, INK, 'end', 700) + T(cx + 66, ry + 10, '수신 코일', 10, '#9a5b1e', 'start', 700)
    b += T(44, 172, '충전 패드', 10.5, INK, 'start', 700) + T(cx + 66, cy + 4, '송신 코일', 10, '#9a5b1e', 'start', 700)
    b += wire((340, 144), (356, 144), (356, 166)) + ac_source(356, 178, 11)
    b += T(194, 228, '(가) 무선 충전기의 단면(한 순간의 모습)', 11.5, INK, weight=700)
    # (나) 에너지가 전달되는 순서
    b += panel(392, 4, 244, 232)
    steps = [('콘센트', '교류가 흐른다', E_TEXT), ('송신 코일', '변하는 자기장이 생긴다', MAG_TEXT),
             ('수신 코일', '유도 전류가 흐른다', CUR_TEXT), ('충전 회로', '한 방향 전류로 바꾼다', E_TEXT),
             ('배터리', '충전된다', GREEN)]
    for k, (name, what, col) in enumerate(steps):
        y = 16 + k * 41
        b += rect(404, y, 220, 30, '#fff', '#c3cad6', 7, 1.2)
        b += T(414, y + 20, name, 10.5, col, 'start', 700) + T(614, y + 20, what, 10, MUTED, 'end', 700)
        if k < len(steps) - 1:
            b += arrow(514, y + 31, 514, y + 40, MUTED, 1.4, 6)
    b += T(514, 228, '(나) 에너지가 전달되는 순서', 11.5, INK, weight=700)
    return svg(640, 240, b)


def _heat_waves(x1, x2, y, n=5, color=FLOW_LINE):
    """열이 생기는 곳(주황 물결)"""
    b = ''
    step = (x2 - x1) / n
    for k in range(n):
        x = x1 + step * (k + 0.5)
        b += (f'<path d="M{x:.1f},{y} c -4,-4 4,-8 0,-12 s 4,-8 0,-12" fill="none" stroke="{color}" '
              f'stroke-width="1.8" stroke-linecap="round"/>')
    return b


def fig_apps():
    b = panel(4, 4, 312, 222)
    # (가) 인덕션 레인지: 코일 → 변하는 자기장 → 냄비 바닥의 유도 전류 → 열
    cx, cy = 160, 150
    box = (14, 110, 306, 196)
    wires, lines = _pad_lines(cx, cy, (26, 38, 50, 62), box, (-16, -7, 7, 16))
    b += flines(lines, box, 1.3, (0.5,))
    b += rect(30, 124, 260, 10, '#e3eef5', '#9aa3b2', 2, 1.1)
    for x, y, i in wires:
        b += out_dot(x, y, 4.8) if i > 0 else in_cross(x, y, 4.8)
    b += rect(78, 44, 164, 64, '#dbe6fb', 'none', 0, 0)
    b += (f'<path d="M74,30 V110 H246 V30" fill="none" stroke="#5b6578" stroke-width="5" stroke-linejoin="round"/>')
    b += rect(70, 106, 180, 10, '#5b6578', INK, 2, 1) + line(246, 40, 292, 32, '#5b6578', 5)
    b += _heat_waves(92, 228, 100, 6)
    b += T(160, 60, '냄비 바닥에 유도 전류 → 열', 10, FLOW_TEXT, weight=700, halo=True)
    b += T(296, 122, '유리판', 9.5, MUTED, 'end', 700)
    b += T(cx + 74, cy + 4, '코일(교류)', 10, '#9a5b1e', 'start', 700)
    b += T(160, 216, '(가) 인덕션 레인지', 11.5, INK, weight=700)
    # (나) 교통 카드
    b += panel(324, 4, 312, 222)
    b += rect(372, 16, 216, 42, '#e9edf3', INK, 8, 1.3) + rect(382, 23, 196, 28, 'none', COPPER, 6, 1.8)
    b += T(480, 42, '단말기(코일에 교류)', 10.5, INK, weight=700)
    for x in (420, 480, 540):
        b += line(x, 62, x, 88, MAG, 1.4, '4 3') + mhead(x, 92, 0, 1, 7)
    b += T(552, 80, '변하는 자기장', 10, MAG_TEXT, 'start', 700)
    b += rect(392, 98, 176, 100, '#f7f3e8', INK, 9, 1.3)
    for k, d in enumerate((7, 12, 17)):
        b += rect(392 + d, 98 + d, 176 - 2 * d, 100 - 2 * d, 'none', COPPER, 6, 1.5)
    b += rect(468, 136, 26, 20, '#e6c35c', INK, 2, 1.1)
    b += wire((468, 146), (409, 146), w=1.5, color=COPPER) + wire((494, 146), (551, 146), w=1.5, color=COPPER)
    b += T(481, 172, '칩', 10, INK, weight=700) + T(481, 132, '안테나 코일', 10, '#9a5b1e', weight=700)
    b += T(480, 216, '(나) 교통 카드(배터리가 없다)', 11.5, INK, weight=700)
    return svg(640, 230, b)


def _flat_coil(cx, cy, rxs, ry_ratio=0.2, w=2.4):
    b = ''
    for rx in rxs:
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * ry_ratio:.1f}" fill="none" stroke="{COPPER}" stroke-width="{w}"/>'
    return b


def _led(x, y, glow=True):
    """LED(빛을 내는 작은 반도체 소자)"""
    b = ''
    if glow:
        b += f'<circle cx="{x}" cy="{y - 4}" r="15" fill="#ffe38a" opacity="0.8"/>'
    b += f'<path d="M{x - 6},{y + 2} V{y - 6} A6,6 0 0 1 {x + 6},{y - 6} V{y + 2} Z" fill="#e85d5d" stroke="{INK}" stroke-width="1"/>'
    b += rect(x - 8, y + 2, 16, 3, '#e85d5d', INK, 1, 1)
    return b


def fig_wpt_kit():
    b = panel(4, 4, 292, 226)
    b += floor(14, 286, 200)
    cx = 112
    b += _flat_coil(cx, 184, (64, 55, 46), 0.2, 2.2)
    b += wire((cx + 64, 186), (206, 186), w=1.6, color=COPPER) + wire((cx + 46, 182), (206, 178), w=1.6, color=COPPER)
    b += rect(206, 166, 70, 30, '#e9edf3', INK, 5, 1.2) + T(241, 186, '송신 회로', 10, INK, weight=700)
    b += T(241, 214, '(건전지 포함)', 9.5, MUTED, weight=700)
    # 사이에 끼우는 판
    b += poly([(54, 140), (190, 140), (172, 156), (36, 156)], '#d5dbe6', '#9aa3b2', 1)
    b += T(198, 152, '끼우는 판', 9.5, MUTED, 'start', 700)
    # 수신 코일과 LED
    b += _flat_coil(cx, 96, (42, 36), 0.2, 2.2)
    b += wire((cx + 42, 97), (176, 97), (176, 76), w=1.5, color=COPPER) + wire((cx + 36, 94), (164, 94), (164, 76), w=1.5, color=COPPER)
    b += _led(170, 68)
    b += T(196, 66, 'LED', 10, INK, 'start', 700) + T(cx, 72, '수신 코일', 10, '#9a5b1e', weight=700)
    b += T(cx, 216, '송신 코일', 10, '#9a5b1e', weight=700)
    b += arrow(32, 122, 32, 102, MUTED, 1.4, 7) + arrow(32, 122, 32, 176, MUTED, 1.4, 7) + T(26, 130, '거리', 10, MUTED, 'end', 700)
    return svg(300, 234, b)


# ── 예제 그림 ─────────────────────────────────────────────
def fig_ex_lenz():
    b = panel(4, 4, 240, 168)
    x0, cy, R, n, p = 34, 62, 24, 5, 14
    xe = x0 + n * p
    coil, _ = helix(x0, cy, R, n, p, rx=4)
    b += coil + bar_magnet(144, cy - 9, 74, 18, False, 11)
    b += vel(204, 36, 158) + T(181, 26, '가까이 한다', 10, BLUE, weight=700)
    gx, gy = (x0 + xe) / 2, 134
    b += wire((x0, cy + R), (x0, gy), (gx - 25, gy)) + wire((xe, cy + R), (xe, gy), (gx + 25, gy)) + galv(gx, gy, 0)
    b += T(x0 - 10, 112, 'a', 12, INK, 'end', 700) + T(xe + 10, 112, 'b', 12, INK, 'start', 700)
    b += T(gx, gy + 34, '검류계', 10, MUTED, weight=700)
    return svg(248, 176, b)


def _crank_box(x, y):
    """손발전기(손잡이를 돌리면 속의 발전기가 돈다)"""
    b = rect(x, y, 78, 44, '#e9edf3', INK, 8, 1.3) + T(x + 39, y + 27, '발전기', 10.5, INK, weight=700)
    b += line(x + 78, y + 22, x + 96, y + 22, '#6b7383', 4) + line(x + 96, y + 22, x + 96, y + 2, '#6b7383', 4)
    b += rect(x + 90, y - 12, 12, 16, '#c9a27a', INK, 3, 1.1)
    b += arc_arrow(x + 96, y + 22, 20, -60, 40, INK, 1.8, 8)
    return b


def fig_ex_handgen():
    b = panel(4, 4, 260, 126)
    b += _crank_box(24, 22)
    b += T(134, 18, '손잡이', 10, MUTED, 'start', 700)
    b += wire((48, 66), (48, 100), (110, 100)) + switch(110, 136, 100) + wire((136, 100), (180, 100))
    b += wire((80, 66), (80, 76), (216, 76), (216, 85)) + bulb(216, 96, 11, 0) + wire((216, 107), (216, 116), (180, 116), (180, 100))
    b += T(123, 120, '스위치', 10, MUTED, weight=700) + T(236, 80, '전구', 10, MUTED, 'start', 700)
    return svg(268, 134, b)


# ── 단원 마무리 문제 그림 ─────────────────────────────────
def fig_q_coil():
    return svg(216, 168, _coil_set(4, 118, -1, 0.7, names=True, ph=160))


def fig_q_fall():
    b = panel(4, 4, 196, 180)
    cx = 120
    b += v_magnet(cx - 9, 12, 18, 44, False, 10) + arrow(cx + 22, 18, cx + 22, 50, BLUE, 2.4, 9)
    coil, end = vhelix(cx, 84, 30, 6, 9, ry=6)
    b += coil
    b += wire((cx - 30, 84), (52, 84), (52, 102)) + wire(end, (52, end[1]), (52, 122))
    b += resistor_v(52, 102, 122) + T(38, 116, '저항', 10, MUTED, 'end', 700)
    for y, name in ((70, 'p'), (154, 'q')):
        b += line(cx - 40, y, cx + 40, y, '#9aa3b2', 1, '4 3') + T(cx + 48, y + 4, name, 12, INK, 'start', 700)
    b += T(100, 176, '자석은 코일의 축을 따라 떨어진다.', 9.5, MUTED)
    return svg(204, 188, b)


def fig_q_gen():
    b = panel(32, 14, 366, 210) + _gen3d(215, 112, names=False, moves=False, currents=False)
    b += arrow(46, 32, 84, 32, MAG, 2, 8) + T(90, 37, '자기장', 12.5, MAG_TEXT, 'start', 700)
    k = 0.72
    return f'<svg width="{370 * k:.0f}" height="{214 * k:.0f}" viewBox="30 12 370 214" xmlns="http://www.w3.org/2000/svg">{b}</svg>'


def _pad_panel(ox, dx, dy, cap):
    """무선 충전: 패드 위 스마트폰의 위치(dx = 옆으로 어긋난 정도, dy = 높이)"""
    b = panel(ox, 4, 204, 140)
    cx, cy = ox + 102, 104
    box = (ox + 6, 10, ox + 198, 124)
    wires, lines = _pad_lines(cx, cy, (18, 25, 32), box, (-12, -5, 5, 12))
    b += rect(ox + 22, cy - 9, 160, 18, '#e9edf3', '#9aa3b2', 4, 1)
    b += flines(lines, box, 1.2, (0.22,))
    for x, y, i in wires:
        b += out_dot(x, y, 3.8) if i > 0 else in_cross(x, y, 3.8)
    px, py = cx + dx, cy - dy
    b += rect(px - 56, py - 12, 112, 20, '#f4f6fa', '#9aa3b2', 5, 1, ' fill-opacity="0.85"')
    for r in (16, 22, 28):
        for x in (px - r, px + r):
            b += circle(x, py, 2.8, COPPER, INK, 0.7)
    b += T(ox + 102, 139, cap, 11, INK, weight=700)
    return b


def fig_q_wireless():
    b = _pad_panel(4, 0, 32, '(가)')
    b += _pad_panel(218, 0, 72, '(나)')
    b += _pad_panel(432, 40, 32, '(다)')
    return svg(640, 148, b)
