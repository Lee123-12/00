"""Ⅱ-6 항원 항체 반응과 혈액형: 그림

색 약속: 항체 AB 진초록 Y, 항원 AG 빨강(Ⅱ-5와 같음). 항체 팔 끝의 홈 모양 = 항원 결합 부위의 모양
(세모 항원 ↔ V자 홈, 동그라미 항원 ↔ 둥근 홈, 네모 항원 ↔ 네모 홈). 모양이 맞아야 결합한다(특이성).
혈액형: 적혈구 RBC 연빨강, 응집원 A·응집소 α = 파랑(세모·V자 홈), 응집원 B·응집소 β = 주황(동그라미·둥근 홈),
Rh 응집원·Rh 응집소 = 보라(네모·네모 홈), 혈장 PLASMA 연노랑. 신속 항원 검사 키트의 색소 DYE 자홍.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _lw
from units.fig_u2_5 import AB, AG, THEME, _mac

RBC = ('#f8cfc9', '#b9473f')               # 적혈구
RBC_IN = '#fbe4e0'                         # 적혈구 가운데(오목한 곳)
AGA = ('#dce8f8', '#2f63b0')               # 응집원 A · 응집소 α
AGB = ('#fde4cc', '#c8661a')               # 응집원 B · 응집소 β
RH = ('#ece1f7', '#7a4fb0')                # Rh 응집원 · Rh 응집소
PLASMA = ('#fff7e1', '#c9a75a')            # 혈장
DYE = '#c2185b'                            # 키트의 색소
OTHER = TEAL                               # 모양이 다른 항원(그림 1)
DROP = '#d4554e'                           # 고르게 섞인 혈액 방울
CLUMP = '#a8302a'                          # 엉긴 적혈구 덩어리
SUP_P = '<tspan dy="-4" font-size="0.72em">+</tspan><tspan dy="4">​</tspan>'
SUP_M = '<tspan dy="-4" font-size="0.72em">−</tspan><tspan dy="4">​</tspan>'


# ── 항체와 항원 (기하) ────────────────────────────────────
def _R(vx, vy, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return vx * c - vy * s, vx * s + vy * c


def _unit(x, y):
    L = math.hypot(x, y) or 1.0
    return x / L, y / L


_STEM = 10.0                               # 꼬리 길이 (s = 1)
_ARM = 11.3                                # 팔 길이
# 팔 끝 머리(s = 1): 뒤로 HL, 반폭 HW. 홈: V자(반폭 NW, 깊이 ND), 네모 홈(반폭 NWQ, 깊이 NDQ), 둥근 홈(반지름 NWC)
HL, HW, NW, ND, NWQ, NDQ, NWC = 4.2, 2.5, 1.5, 2.0, 1.4, 1.6, 1.8
_VA = math.degrees(math.atan2(NW, ND))     # V자 홈의 반쪽 각 = 세모 항원 꼭지각의 반
_AGR = {'v': 3.6, 'cup': 1.6, 'sq': 1.25}  # 항원 크기 (세모 높이, 동그라미 반지름, 네모 반폭)
_AGH = {'v': 3.6, 'cup': 1.1, 'sq': 1.0}   # 항원 자리에서 세포막까지 (동그라미·네모는 막에 조금 묻힌다)


def _agoff(kind, s):
    """팔 끝(머리 앞면) → 항원 자리(세모는 꼭짓점, 나머지는 중심)까지 거리. 음수면 홈 안쪽."""
    return {'v': -(ND - 0.35) * s, 'cup': 0.0, 'sq': -(NDQ - _AGR['sq'] - 0.15) * s}[kind]


def _tips(spread=41.4):
    a = math.radians(spread)
    return ((-_ARM * math.sin(a), -_STEM - _ARM * math.cos(a)), (_ARM * math.sin(a), -_STEM - _ARM * math.cos(a)))


def _pt(x, y, s, rot, px, py):
    rx, ry = _R(px * s, py * s, rot)
    return x + rx, y + ry


def _fmt(p):
    return f'{p[0]:.1f},{p[1]:.1f}'


def _head(P, u, s, kind):
    """팔 끝 머리의 윤곽(홈 포함). P = 머리 앞면 가운데, u = 팔 방향(바깥쪽)"""
    ux, uy = u
    nx, ny = -uy, ux

    def g(a, b):          # a = u 방향, b = n 방향 (s 배)
        return P[0] + (ux * a + nx * b) * s, P[1] + (uy * a + ny * b) * s
    d = f'M{_fmt(g(-HL, HW))} L{_fmt(g(0, HW))} '
    if kind == 'v':
        d += f'L{_fmt(g(0, NW))} L{_fmt(g(-ND, 0))} L{_fmt(g(0, -NW))} '
    elif kind == 'cup':
        d += f'L{_fmt(g(0, NWC))} A{NWC * s:.2f},{NWC * s:.2f} 0 0 1 {_fmt(g(0, -NWC))} '
    else:
        d += f'L{_fmt(g(0, NWQ))} L{_fmt(g(-NDQ, NWQ))} L{_fmt(g(-NDQ, -NWQ))} L{_fmt(g(0, -NWQ))} '
    d += f'L{_fmt(g(0, -HW))} L{_fmt(g(-HL, -HW))} Z'
    return d


def _Y(x, y, s=1.0, rot=0, kind='v', c=AB, spread=41.4, light=None, dot=None):
    """항체(Y). (x, y) = 꼬리 끝, rot = 돌림(도, 0이면 팔이 위), kind = 팔 끝 홈의 모양('v', 'cup', 'sq').
    light를 주면 두 겹(진한 테두리 + 밝은 속)으로 그린다. dot = 꼬리 끝에 붙은 색소의 색."""
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    w = 1.0 + 0.9 * s
    base, J = (x, y), _pt(x, y, s, rot, 0, -_STEM)
    T0 = [_pt(x, y, s, rot, *t) for t in _tips(spread)]
    U0 = [_unit(P[0] - J[0], P[1] - J[1]) for P in T0]
    back = ND * s + w / 2 + 0.3          # 팔 선이 홈 안으로 들어가지 않게 머리 뒤쪽에서 끝낸다
    E = [(P[0] - u[0] * back, P[1] - u[1] * back) for P, u in zip(T0, U0)]
    d = f'M{_fmt(base)} L{_fmt(J)} M{_fmt(E[0])} L{_fmt(J)} L{_fmt(E[1])}'
    heads = ''.join(_head(P, u, s, kind) for P, u in zip(T0, U0))
    if light:
        sw = max(1.0, 0.35 * s)
        out = path(d, 'none', c, w + 2 * sw, extra=st) + path(heads, light, c, sw, extra=' stroke-linejoin="round"')
        out += path(d, 'none', light, w, extra=st)
    else:
        out = path(d, 'none', c, w, extra=st) + path(heads, c, 'none', 0)
    if dot:
        out += circle(x, y, 2.4 * s + 0.6, dot, '#fff', 0.6)
    return out


def _Yq(x, y, s=1.0, rot=0, kind='v', spread=41.4):
    """항체 팔 두 개의 항원 자리(전역 좌표)와 팔 방향"""
    J = _pt(x, y, s, rot, 0, -_STEM)
    out = []
    for t in _tips(spread):
        P = _pt(x, y, s, rot, *t)
        ux, uy = _unit(P[0] - J[0], P[1] - J[1])
        o = _agoff(kind, s)
        out.append(((P[0] + ux * o, P[1] + uy * o), (ux, uy)))
    return out


def _ag(kind, q, u, s=1.0, fill=AG, stroke=None, base=None):
    """항원 하나. q = 홈에 들어가는 자리, u = 항체 팔이 가리키는 방향(항원 쪽).
    세모는 꼭짓점이 q에 있고 u 방향으로 넓어진다. base를 주면 세모의 밑변 가운데를 그 점에 맞춘다."""
    ux, uy = u
    nx, ny = -uy, ux
    sw = 0.8 if stroke else 0
    if kind == 'v':
        if base:
            bx, by = base
            ux, uy = _unit(bx - q[0], by - q[1])
            nx, ny = -uy, ux
        else:
            bx, by = q[0] + ux * _AGR['v'] * s, q[1] + uy * _AGR['v'] * s
        hw = math.hypot(bx - q[0], by - q[1]) * math.tan(math.radians(_VA)) * 0.96
        return poly([q, (bx + nx * hw, by + ny * hw), (bx - nx * hw, by - ny * hw)], fill, stroke or 'none', sw)
    if kind == 'cup':
        return circle(q[0], q[1], _AGR['cup'] * s, fill, stroke or 'none', sw)
    h = _AGR['sq'] * s
    pts = [(q[0] + ux * h * a + nx * h * b, q[1] + uy * h * a + ny * h * b) for a, b in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
    return poly(pts, fill, stroke or 'none', sw)


def _Y_hold(q, u, arm=0, s=1.0, kind='v', c=AB, spread=41.4, light=None, dot=None):
    """팔 하나(arm)의 항원 자리를 q에, 그 팔의 방향을 u에 맞춘 항체. (그림, 다른 팔의 (자리, 방향))"""
    tx, ty = _tips(spread)[arm]
    lx, ly = _unit(tx, ty + _STEM)
    rot = math.degrees(math.atan2(u[1], u[0]) - math.atan2(ly, lx))
    o = _agoff(kind, s) / s
    qlx, qly = tx + lx * o, ty + ly * o
    rx, ry = _R(qlx * s, qly * s, rot)
    x, y = q[0] - rx, q[1] - ry
    return _Y(x, y, s, rot, kind, c, spread, light, dot), _Yq(x, y, s, rot, kind, spread)[1 - arm]


def _bridge(c1, c2, r, s=1.0, kind='v', c=AB, side=1, agc=AG, spread=41.4):
    """두 세포(중심 c1, c2, 반지름 r) 사이를 잇는 항체 하나와 그 항체가 붙잡은 항원 두 개.
    갈림점은 두 세포를 잇는 선에서 side 쪽으로 h만큼 떨어지고, 꼬리는 바깥쪽으로 뻗는다."""
    mx, my = (c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2
    D = math.hypot(c2[0] - c1[0], c2[1] - c1[1])
    dx, dy = _unit(c2[0] - c1[0], c2[1] - c1[1])
    px, py = -dy * side, dx * side
    rot = math.degrees(math.atan2(-py, -px) - math.atan2(-1, 0))
    sp = math.radians(spread)
    La = _ARM * s + _agoff(kind, s)
    want = r + _AGH[kind] * s
    h = La * math.cos(sp) + math.sqrt(max(0.0, want ** 2 - (D / 2 - La * math.sin(sp)) ** 2))
    Jx, Jy = mx + px * h, my + py * h
    bx, by = Jx + px * _STEM * s, Jy + py * _STEM * s
    qs = _Yq(bx, by, s, rot, kind, spread)
    out = _Y(bx, by, s, rot, kind, c, spread)
    for q, u in qs:
        cc = min((c1, c2), key=lambda t: math.hypot(q[0] - t[0], q[1] - t[1]))
        vx, vy = _unit(q[0] - cc[0], q[1] - cc[1])
        out += _ag(kind, q, u, s, agc, base=(cc[0] + vx * r, cc[1] + vy * r) if kind == 'v' else None)
    return out, [(cc_angle(c1, qs), c1), (cc_angle(c2, qs), c2)]


def cc_angle(cc, qs):
    q = min(qs, key=lambda t: math.hypot(t[0][0] - cc[0], t[0][1] - cc[1]))[0]
    return math.degrees(math.atan2(q[1] - cc[1], q[0] - cc[0]))


def _surface_ags(cx, cy, r, kind, angles, s=1.0, fill=AG):
    """세포 표면에 붙어 있는(아직 결합하지 않은) 항원들"""
    out = ''
    for a in angles:
        t = math.radians(a)
        vx, vy = math.cos(t), math.sin(t)
        q = (cx + vx * (r + _AGH[kind] * s), cy + vy * (r + _AGH[kind] * s))
        out += _ag(kind, q, (-vx, -vy), s, fill)
    return out


def _rbc(cx, cy, r=12, marks=(), n=8, a0=0, skip=(), s=0.8):
    """적혈구(위에서 본 원반 모양). marks = 붙어 있는 응집원 ('A', 'B', 'Rh')"""
    out = circle(cx, cy, r, RBC[0], RBC[1], 1.1) + circle(cx, cy, r * 0.48, RBC_IN, 'none', 0)
    kinds = {'A': ('v', AGA[1]), 'B': ('cup', AGB[1]), 'Rh': ('sq', RH[1])}
    if marks:
        for k in range(n):
            a = a0 + 360 * k / n
            if any(abs((a - b + 180) % 360 - 180) < 26 for b in skip):
                continue
            kind, col = kinds[marks[k % len(marks)]]
            out += _surface_ags(cx, cy, r, kind, [a], s, col)
    return out


def _particle(cx, cy, r=9, n=6, a0=0, skip=()):
    """항원을 가진 병원체 입자(그림 1의 (다))"""
    out = circle(cx, cy, r, '#f9dcd7', AG, 1.1)
    angs = [a0 + 360 * k / n for k in range(n)]
    angs = [a for a in angs if not any(abs((a - b + 180) % 360 - 180) < 30 for b in skip)]
    return out + _surface_ags(cx, cy, r, 'v', angs, 0.85)


def _clump(cells, r, s, kind, c, agc, cell_fn, links, side_ref):
    """세포 여러 개를 항체로 이은 덩어리. links = [(i, j, side)], side는 +1/-1 (None이면 무게 중심 반대쪽)"""
    ab = ''
    used = {i: [] for i in range(len(cells))}
    for i, j, side in links:
        c1, c2 = cells[i], cells[j]
        if side is None:
            mx, my = (c1[0] + c2[0]) / 2, (c1[1] + c2[1]) / 2
            dx, dy = _unit(c2[0] - c1[0], c2[1] - c1[1])
            side = 1 if (-dy) * (mx - side_ref[0]) + dx * (my - side_ref[1]) > 0 else -1
        g, angs = _bridge(c1, c2, r, s, kind, c, side, agc)
        ab += g
        used[i].append(angs[0][0])
        used[j].append(angs[1][0])
    body = ''.join(cell_fn(x, y, used[k]) for k, (x, y) in enumerate(cells))
    return body + ab


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('항원 항체 반응', [['항체의 구조', '특이성'], ['신속 항원 검사']]),
    ('혈액의 응집 반응', [['응집원', '응집소'], ['ABO식', 'Rh식']]),
    ('혈액형 판정', [['항A·항B 혈청', '항Rh 혈청'], ['수혈']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', THEME[1], 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', THEME[0], THEME[1], 1.4)
        b += T(x + w / 2, 18, title, 12, THEME[1], weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [_lw(s, 9.5) + 12 for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, THEME[0], THEME[1], 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, THEME[1], 2, 8)
    b += T(650, 113, '다음 단원에서는 기억 세포를 미리 만들어 질병을 예방하는 백신을 알아본다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 그림 1: 항체의 구조와 특이성, 엉겨 붙음 ─────────────────
def _dstar(r, s, kind='v', spread=41.4):
    """항체 하나가 두 세포를 팔 방향 그대로 이을 때의 세포 중심 사이 거리와 갈림점의 높이"""
    R = _ARM * s + _agoff(kind, s) + _AGH[kind] * s + r
    return 2 * R * math.sin(math.radians(spread)), R * math.cos(math.radians(spread))


def _lattice(x0, y0, D, rows):
    """삼각 격자 위의 세포 자리. rows = [(첫 칸 위치(D 단위), 개수), ...]"""
    out = []
    for j, (k0, n) in enumerate(rows):
        for i in range(n):
            out.append((x0 + (k0 + i) * D, y0 + j * D * 0.866))
    return out


def fig_antibody():
    b = ''
    LG = '#d8eedd'
    # (가) 항체의 구조
    x, y, s = 96, 136, 3.3
    b += _Y(x, y, s, 0, 'v', AB, light=LG)
    (q1, u1), (q2, u2) = _Yq(x, y, s, 0, 'v')
    b += T(x, 17, '항원 결합 부위', 10, AB, weight=700)
    b += line(x - 26, 21, q1[0] + 1, q1[1] - 6, GRAY, 0.9) + line(x + 26, 21, q2[0] - 1, q2[1] - 6, GRAY, 0.9)
    b += callout(x + 2, 118, x + 28, 118, '항체(단백질)', 9.5)
    b += callout(x + 2, 82, x + 40, 92, 'Y자 모양', 9.5)
    b += T(x + 6, 164, '(가) 항체의 구조', 9.5, INK, weight=700)
    # (나) 특이성
    s2 = 2.5
    X0, X1, Yb = 278, 382, 118
    b += _Y(X0, Yb, s2, 0, 'v', AB)
    for q, u in _Yq(X0, Yb, s2, 0, 'v'):
        b += _ag('v', q, u, s2, AG)
    b += T(X0, 138, '항원 X와는', 9.5, INK) + T(X0, 150, '결합한다.', 9.5, INK)
    b += _Y(X1, Yb, s2, 0, 'v', AB)
    for (q, u), dx in zip(_Yq(X1, Yb, s2, 0, 'v'), (-1, 1)):
        b += circle(q[0] + u[0] * 9 + dx * 2, q[1] + u[1] * 9, 2.2 * s2, OTHER, 'none', 0)
    b += T(X1, 138, '항원 Y와는', 9.5, INK) + T(X1, 150, '결합하지 않는다.', 9.5, INK)
    b += _ag('v', (X0 - 40, 34), (0, 1), s2, AG) + T(X0 - 30, 40, '항원 X', 9.5, AG, 'start', 700)
    b += circle(X1 - 36, 37, 2.2 * s2, OTHER, 'none', 0) + T(X1 - 27, 40, '항원 Y', 9.5, OTHER, 'start', 700)
    b += T((X0 + X1) / 2, 164, '(나) 특이성', 9.5, INK, weight=700)
    # (다) 엉겨 붙음
    r, s3 = 10, 1.0
    D, _ = _dstar(r, s3)
    cells = _lattice(523, 68, D, [(0, 3), (0.5, 2)])
    links = [(0, 1, None), (1, 2, None), (0, 3, None), (2, 4, None), (3, 4, None)]
    cen = (523 + D, 68 + D * 0.4)
    b += _clump(cells, r, s3, 'v', AB, AG, lambda x, y, sk: _particle(x, y, r, 6, 30, sk), links, cen)
    b += T(538, 164, '(다) 항원이 엉겨 붙는다', 9.5, INK, weight=700)
    for xx in (206, 456):
        b += line(xx, 10, xx, 168, '#e1e4ea', 1, '4 3')
    return svg(650, 170, b)


# ── 그림 2: 신속 항원 검사 키트 ───────────────────────────
VAG = '#d64545'                            # 바이러스 항원(마름모: 양 끝이 각각 다른 항체와 결합)
CAP = ('#ece1f7', '#6b4fa0')               # 대조선에 고정된 물질


def _rhomb(q, u, s, fill=VAG):
    """양 끝이 뾰족한 항원(마름모). q = 아래 꼭짓점, u = 마름모 방향. 위 꼭짓점을 돌려준다."""
    H = _AGR['v'] * s
    ux, uy = u
    nx, ny = -uy, ux
    hw = H * math.tan(math.radians(_VA)) * 0.96
    m = (q[0] + ux * H, q[1] + uy * H)
    top = (q[0] + ux * 2 * H, q[1] + uy * 2 * H)
    return poly([q, (m[0] + nx * hw, m[1] + ny * hw), top, (m[0] - nx * hw, m[1] - ny * hw)], fill), top


def _bubble(cx, cy, r, tx, ty):
    return (line(cx, cy + r, tx, ty, GRAY, 0.9, '3 2') + circle(cx, cy, r, '#fbfbfd', GRAY, 1.0, '4 3'))


def _cassette(cx, y0, c_on, t_on, lab, sub):
    b = rect(cx - 23, y0, 46, 116, '#f7f8fa', '#8a94a6', 8, 1.2)
    b += rect(cx - 8, y0 + 16, 16, 52, '#fff', '#8a94a6', 2, 1.0)
    for yy, on, name in ((y0 + 28, c_on, 'C'), (y0 + 52, t_on, 'T')):
        b += T(cx - 12, yy + 3.5, name, 9, INK, 'end', 700)
        if on:
            b += rect(cx - 7, yy - 1.8, 14, 3.6, DYE, 'none', 1, 0)
    b += circle(cx, y0 + 94, 9, '#fff', '#8a94a6', 1.1) + circle(cx, y0 + 94, 5.5, '#eef1f6', 'none', 0)
    b += T(cx, y0 + 134, lab, 10, INK, weight=700) + T(cx, y0 + 147, sub, 8.5, MUTED)
    return b


def fig_kit():
    b = ''
    y0, h = 140, 14
    XT, XC = 216, 326
    secs = [(14, 86, '#eef1f6', '시료 패드'), (86, 156, '#fbe5ef', '결합 패드'), (156, 366, '#ffffff', None),
            (366, 424, '#eef1f6', '흡수 패드')]
    for x1, x2, col, lab in secs:
        b += rect(x1, y0, x2 - x1, h, col, '#9aa3b5', 0, 1.0)
        if lab:
            b += T((x1 + x2) / 2, y0 + 28, lab, 9.5, INK)
    for xc, lab in ((XT, '검사선(T)'), (XC, '대조선(C)')):
        b += rect(xc - 3, y0, 6, h, DYE, 'none', 0, 0) + T(xc, y0 + 28, lab, 9.5, DYE, weight=700)
    b += arrow(40, 180, 400, 180, MUTED, 1.4, 7) + T(220, 194, '시료가 이동하는 방향', 9, MUTED)
    # 시료 방울과 항원
    b += path('M50,74 C44,86 38,94 38,102 C38,110 44,116 50,116 C56,116 62,110 62,102 C62,94 56,86 50,74Z',
              '#eef6fb', '#7f9cc4', 1.1)
    for (qx, qy), ang in (((45, 96), 20), ((55, 104), -30)):
        b += _rhomb((qx, qy), _R(0, 1, ang), 0.75)[0]
    b += arrow(50, 119, 50, 136, '#7f9cc4', 1.4, 6)
    b += T(50, 52, '시료', 9.5, INK, weight=700) + T(50, 64, '◆ 바이러스 항원', 8.5, VAG)
    # 결합 패드의 색소 붙은 항체
    for xx in (102, 122, 142):
        b += _Y(xx, 136, 0.8, 0, 'v', AB, dot=DYE)
    b += T(121, 104, '색소가 붙은', 9, INK) + T(121, 115, '항체', 9, INK)
    s = 1.45
    cy, R = 80, 46
    tilt = -41.4                                      # 오른팔이 똑바로 위를 향하게 눕힌다
    # 검사선 확대: 고정된 항체 + 항원 + 색소 붙은 항체
    b += _bubble(XT, cy, R, XT, y0)
    base_y = cy + 33
    b += rect(XT - 36, base_y, 72, 5, '#e3e6ec', 'none', 1, 0)
    bx = XT - 8
    b += _Y(bx, base_y, s, tilt, 'v', AB)
    (_, _), (q2, u2) = _Yq(bx, base_y, s, tilt, 'v')
    g, top = _rhomb(q2, u2, s)
    yb, _ = _Y_hold(top, (-u2[0], -u2[1]), 0, s, 'v', AB, dot=DYE)
    b += yb + g
    b += T(XT, 14, '항원이 있을 때만', 8.5, INK) + T(XT, 25, '색소 붙은 항체가 붙잡힌다.', 8.5, INK)
    # 대조선 확대: 고정된 물질 + 색소 붙은 항체
    b += _bubble(XC, cy, R, XC, y0)
    b += rect(XC - 36, base_y, 72, 5, '#e3e6ec', 'none', 1, 0)
    bx = XC - 8
    b += _Y(bx, base_y, s, tilt, 'cup', CAP[1])
    _, (q2, u2) = _Yq(bx, base_y, s, tilt, 'cup')
    rot = math.degrees(math.atan2(u2[1], u2[0]) - math.atan2(-1, 0))
    dq = (q2[0] + u2[0] * 2.2, q2[1] + u2[1] * 2.2)
    b += _Y(dq[0], dq[1], s, rot, 'v', AB, dot=DYE)
    b += T(XC, 14, '항원이 없어도', 8.5, INK) + T(XC, 25, '색소 붙은 항체가 붙잡힌다.', 8.5, INK)
    b += T(212, 212, '(가) 키트의 구조와 원리', 9.5, INK, weight=700)
    # (나) 결과 판정
    for k, (c_on, t_on, lab, sub) in enumerate(((1, 1, '양성', 'C와 T'), (1, 0, '음성', 'C만'), (0, 1, '무효', 'C가 없음'))):
        b += _cassette(492 + 64 * k, 40, c_on, t_on, lab, sub)
    b += T(556, 212, '(나) 결과 판정', 9.5, INK, weight=700)
    b += line(446, 10, 446, 214, '#e1e4ea', 1, '4 3')
    return svg(650, 218, b)


# ── 그림 3: 혈액의 응집 반응 ──────────────────────────────
def _rand(seed):
    """간단한 의사 난수(그림이 늘 같게)"""
    x = [seed * 9301 + 49297]

    def nxt():
        x[0] = (x[0] * 9301 + 49297) % 233280
        return x[0] / 233280
    return nxt


def _drop(cx, cy, r, clumped, seed=3):
    """반응판 위의 혈액 방울. clumped = 응집하여 알갱이가 보이는지"""
    if not clumped:
        return (circle(cx, cy, r, DROP, '#b13f38', 1.1)
                + ellipse(cx - r * 0.35, cy - r * 0.4, r * 0.32, r * 0.18, '#ffffff', 'none', 0, -30,
                          extra=' opacity="0.35"'))
    rnd = _rand(seed)
    b = circle(cx, cy, r, '#fbe5e2', '#c9837d', 1.1)
    n = int(r * 0.8)
    for k in range(n):
        a = rnd() * 2 * math.pi
        d = math.sqrt(rnd()) * (r - 5)
        b += blob(cx + d * math.cos(a), cy + d * math.sin(a), 1.6 + rnd() * 2.2, k=5, amp=0.25,
                  seed=int(rnd() * 50), fill=CLUMP, stroke='none', sw=0)
    return b


def _rbc_cell(kind_marks, r, n=8, a0=0):
    def f(x, y, skip):
        return _rbc(x, y, r, kind_marks, n, a0, skip)
    return f


def fig_agglut():
    b = ''
    r, s = 12, 0.9
    D, _ = _dstar(r, s)
    # (가) 응집원 A + 응집소 α
    cells = _lattice(70, 56, D, [(0, 3), (0.5, 2)])
    links = [(0, 1, None), (1, 2, None), (0, 3, None), (2, 4, None), (3, 4, None)]
    cen = (70 + D, 56 + D * 0.4)
    b += _clump(cells, r, s, 'v', AGA[1], AGA[1], _rbc_cell(('A',), r, 8, 22.5), links, cen)
    b += callout(cells[0][0] - 8, cells[0][1] + 6, 26, 104, '적혈구', 9, INK, 'middle')
    b += T(26, 116, '(응집원 A)', 8.5, AGA[1])
    b += arrow(186, 76, 214, 76, MUTED, 1.4, 6)
    b += _drop(250, 76, 26, True, 5)
    b += T(250, 118, '알갱이가 생긴다.', 8.5, MUTED)
    b += T(150, 142, '(가) 응집원 A + 응집소 α → 응집한다.', 9.5, INK, weight=700)
    # (나) 응집원 A + 응집소 β
    X = 336
    rnd = _rand(11)
    pos = [(X + 34, 44), (X + 86, 36), (X + 132, 58), (X + 56, 96), (X + 110, 104)]
    for (x, y) in pos:
        b += _rbc(x, y, r, ('A',), 8, 22.5 + rnd() * 20)
    for (x, y), rot in (((X + 62, 64), 30), ((X + 108, 72), -40), ((X + 22, 82), 75), ((X + 150, 92), -15),
                        ((X + 86, 120), 100)):
        b += _Y(x, y, s, rot, 'cup', AGB[1])
    b += arrow(X + 186, 76, X + 214, 76, MUTED, 1.4, 6)
    b += _drop(X + 250, 76, 26, False)
    b += T(X + 250, 118, '고르게 섞여 있다.', 8.5, MUTED)
    b += T(X + 150, 142, '(나) 응집원 A + 응집소 β → 응집하지 않는다.', 9.5, INK, weight=700)
    b += line(322, 10, 322, 146, '#e1e4ea', 1, '4 3')
    # 범례
    b += _Y(16, 30, 0.9, 0, 'v', AGA[1]) + T(26, 26, '응집소 α', 8.5, AGA[1], 'start', 700)
    b += _Y(X - 2 + 16, 30, 0.9, 0, 'cup', AGB[1]) + T(X + 24, 26, '응집소 β', 8.5, AGB[1], 'start', 700)
    return svg(650, 148, b)


# ── 그림 4: ABO식 혈액형의 응집원과 응집소 ─────────────────
ABO = [('A형', ('A',), '응집원 A', ['a'] * 0 + ['b', 'b', 'b'], '응집소 β'),
       ('B형', ('B',), '응집원 B', ['a', 'a', 'a'], '응집소 α'),
       ('AB형', ('A', 'B'), '응집원 A, B', [], '없음'),
       ('O형', (), '없음', ['a', 'b', 'a', 'b'], '응집소 α, β')]


def _ab_icon(x, y, k, s=1.0, rot=0):
    return _Y(x, y, s, rot, 'v' if k == 'a' else 'cup', AGA[1] if k == 'a' else AGB[1])


def fig_abo():
    b = ''
    b += T(36, 60, '적혈구', 10, INK, weight=700) + T(36, 73, '(응집원)', 9, MUTED)
    b += T(36, 126, '혈장', 10, INK, weight=700) + T(36, 139, '(응집소)', 9, MUTED)
    for k, (name, marks, mlab, abs_, alab) in enumerate(ABO):
        cx = 150 + 143 * k
        b += rect(cx - 30, 4, 60, 22, '#eef0f4', '#6b7385', 11, 1.0) + T(cx, 19.5, name, 11, INK, weight=700)
        b += _rbc(cx, 60, 21, marks, 10 if len(marks) == 2 else 8, 18, s=1.45)
        col = INK if not marks else AGA[1] if marks == ('A',) else AGB[1] if marks == ('B',) else INK
        b += T(cx, 100, mlab, 9.5, col, weight=700 if marks else 400)
        b += rect(cx - 58, 108, 116, 34, PLASMA[0], PLASMA[1], 8, 1.0)
        if abs_:
            n = len(abs_)
            for j, kk in enumerate(abs_):
                x = cx + (j - (n - 1) / 2) * 24
                b += _ab_icon(x, 136, kk, 0.95, (-14, 10, -8, 14)[j % 4])
        else:
            b += T(cx, 129, '응집소가 없다.', 9, MUTED)
        col = AGB[1] if alab == '응집소 β' else AGA[1] if alab == '응집소 α' else INK
        b += T(cx, 158, alab, 9.5, col, weight=700 if abs_ else 400)
    return svg(650, 164, b)


# ── 그림 5: 항A·항B 혈청으로 혈액형 판정 ─────────────────────
TYPING = [('A형', (True, False), '응집원 A'), ('B형', (False, True), '응집원 B'),
          ('AB형', (True, True), '응집원 A, B'), ('O형', (False, False), '응집원 없음')]


def fig_typing():
    b = ''
    for k, (name, (ra, rb), sub) in enumerate(TYPING):
        x0 = 6 + 161 * k
        b += rect(x0, 2, 150, 84, '#fafbfc', '#c3c8d2', 8, 1.0)
        for j, (lab, res) in enumerate((('항A 혈청', ra), ('항B 혈청', rb))):
            cx = x0 + 40 + 70 * j
            b += T(cx, 16, lab, 9, INK)
            b += _drop(cx, 44, 17, res, 7 + 3 * k + j)
            b += T(cx, 78, '응집 ○' if res else '응집 ×', 9, CLUMP if res else MUTED, weight=700 if res else 400)
        b += T(x0 + 75, 103, name, 11.5, INK, weight=700) + T(x0 + 75, 117, sub, 9, MUTED)
    return svg(650, 121, b)


# ── 그림 6: 수혈과 혈액형 ─────────────────────────────────
def fig_transfusion():
    b = ''
    N = {'O': (56, 76), 'A': (176, 30), 'B': (176, 122), 'AB': (296, 76)}
    R = 21
    G = GREEN
    for a, c in (('O', 'A'), ('O', 'B'), ('A', 'AB'), ('B', 'AB'), ('O', 'AB')):
        (x1, y1), (x2, y2) = N[a], N[c]
        ux, uy = _unit(x2 - x1, y2 - y1)
        b += arrow(x1 + ux * (R + 3), y1 + uy * (R + 3), x2 - ux * (R + 3), y2 - uy * (R + 3), G, 1.8, 8)
    for k, (x, y) in N.items():
        b += circle(x, y, R, '#fff', INK, 1.4) + T(x, y + 5, k + '형', 12, INK, weight=700)
    b += T(56, 112, '응집원이 없다.', 9, MUTED) + T(296, 112, '응집소가 없다.', 9, MUTED)
    b += T(176, 164, '(가) 적은 양을 수혈할 수 있는 방향(→)', 9.5, INK, weight=700)
    b += T(176, 178, '같은 혈액형끼리는 모두 수혈할 수 있다.', 8.5, MUTED)
    # (나) A형 혈액을 B형인 사람에게 수혈하면
    X0 = 398
    b += line(X0 - 18, 10, X0 - 18, 180, '#e1e4ea', 1, '4 3')
    b += rect(X0 + 96, 16, 150, 104, PLASMA[0], PLASMA[1], 10, 1.0)
    b += T(X0 + 171, 32, 'B형인 사람의 혈장(응집소 α)', 8.5, PLASMA[1], weight=700)
    r, s = 10, 0.8
    D, _ = _dstar(r, s)
    cells = _lattice(X0 + 150, 62, D, [(0, 2), (0.5, 1)])
    links = [(0, 1, None), (0, 2, None), (1, 2, None)]
    cen = (X0 + 150 + D / 2, 62 + D * 0.3)
    b += _clump(cells, r, s, 'v', AGA[1], AGA[1], _rbc_cell(('A',), r, 8, 22.5), links, cen)
    for (x, y), rot in (((X0 + 120, 104), 20), ((X0 + 226, 60), -25), ((X0 + 228, 106), 40)):
        b += _Y(x, y, s, rot, 'v', AGA[1])
    b += _rbc(X0 + 30, 68, r, ('A',), 8, 22.5)
    b += T(X0 + 30, 96, 'A형 적혈구', 9, INK, weight=700) + T(X0 + 30, 108, '(응집원 A)', 8.5, AGA[1])
    b += arrow(X0 + 46, 68, X0 + 92, 68, MUTED, 1.6, 7) + T(X0 + 69, 60, '수혈', 9, MUTED)
    b += T(X0 + 171, 138, '적혈구가 엉겨 붙는다(응집).', 9, CLUMP, weight=700)
    b += T(X0 + 126, 164, '(나) A형 혈액을 B형인 사람에게 수혈하면', 9.5, INK, weight=700)
    b += T(X0 + 126, 178, '엉긴 적혈구가 가는 혈관을 막을 수 있다.', 8.5, MUTED)
    return svg(650, 184, b)


# ── 탐구 활동: 모의 혈액 판정 결과 ────────────────────────
PLATE = [('(가)', (1, 0, 1)), ('(나)', (0, 1, 0)), ('(다)', (1, 1, 1)), ('(라)', (0, 0, 1))]


def fig_plate():
    b = rect(40, 22, 246, 150, '#f7f8fa', '#9aa3b5', 8, 1.1)
    for j, lab in enumerate(('항A 혈청', '항B 혈청', '항Rh 혈청')):
        b += T(86 + 77 * j, 14, lab, 9, INK, weight=700)
    for i, (name, res) in enumerate(PLATE):
        y = 46 + 35 * i
        b += T(20, y + 4, name, 10, INK, weight=700)
        for j, r in enumerate(res):
            b += circle(86 + 77 * j, y, 15, '#fff', '#c3c8d2', 1.0)
            b += _drop(86 + 77 * j, y, 12.5, bool(r), 20 + 3 * i + j)
    return svg(300, 176, b)


# ── 문제 그림 ─────────────────────────────────────────────
def fig_q_ab():
    b = ''
    k = 3.0
    b += _Y(40, 92, k, 0, 'v', AB) + T(40, 112, '항체 ㉠', 9.5, INK, weight=700)
    b += _Y(122, 92, k, 0, 'cup', AB) + T(122, 112, '항체 ㉡', 9.5, INK, weight=700)
    b += _ag('v', (206, 36), (0, 1), k, AG) + T(206, 72, '항원 X', 9.5, INK, weight=700)
    b += circle(254, 48, _AGR['cup'] * k, OTHER, 'none', 0) + T(254, 72, '항원 Y', 9.5, INK, weight=700)
    b += line(170, 12, 170, 116, '#e1e4ea', 1, '4 3')
    return svg(280, 118, b)


def fig_q_kit():
    b = ''
    for k, (c_on, t_on, lab) in enumerate(((1, 1, '갑'), (1, 0, '을'), (0, 1, '병'))):
        b += _cassette(34 + 64 * k, 4, c_on, t_on, lab, '')
    return svg(200, 146, b)


# ── 집단의 혈액형 구하기: 벤 다이어그램 ──────────────────────
def fig_venn():
    b = rect(4, 4, 292, 150, '#fafbfc', '#9aa3b5', 8, 1.1)
    b += T(14, 20, '전체', 9.5, INK, 'start', 700)
    b += circle(118, 82, 56, AGA[0], AGA[1], 1.4)
    b += circle(182, 82, 56, AGB[0], AGB[1], 1.4)
    b += path('M150,35.9 A56,56 0 0 1 150,128.1 A56,56 0 0 1 150,35.9Z', '#e9ddee', 'none', 0)
    b += circle(118, 82, 56, 'none', AGA[1], 1.4) + circle(182, 82, 56, 'none', AGB[1], 1.4)
    b += T(100, 87, 'A형', 11, AGA[1], weight=700) + T(150, 87, 'AB형', 10.5, INK, weight=700)
    b += T(200, 87, 'B형', 11, AGB[1], weight=700) + T(268, 146, 'O형', 11, INK, weight=700)
    b += T(92, 18, '항A 혈청에 응집', 8.5, AGA[1], 'middle', 700) + T(92, 148, '(응집원 A가 있다)', 8, AGA[1])
    b += T(208, 18, '항B 혈청에 응집', 8.5, AGB[1], 'middle', 700) + T(208, 148, '(응집원 B가 있다)', 8, AGB[1])
    return svg(300, 158, b)
