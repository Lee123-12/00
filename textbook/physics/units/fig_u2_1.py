"""Ⅱ-1 전기장과 전위차: 그림

색 약속: 힘 = 빨강, 속도 = 파랑, 변위 = 보라, 전기장(전기력선) = 청록, 등전위선 = 회색 점선
(+)전하 = 연한 빨강 원, (−)전하 = 연한 파랑 원
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_4 import vdim

EF = TEAL                           # 전기장, 전기력선
EF_TEXT = '#0f6b66'
POS_FILL, NEG_FILL = '#f8cdc7', '#cfdcf7'
PLATE_POS, PLATE_NEG = '#f3b2aa', '#b3c8f1'
EQUI = '#8a94a6'                    # 등전위선
DUST = '#8d8577'


# ── 공용 도구 ─────────────────────────────────────────────
def charge(x, y, sign, r=11, label=None, below=True, size=11.5):
    """점전하. sign > 0이면 (+), sign < 0이면 (−)."""
    fill, st = (POS_FILL, RED) if sign > 0 else (NEG_FILL, BLUE)
    s = r * 0.48
    b = circle(x, y, r, fill, st, 1.5) + line(x - s, y, x + s, y, st, 2)
    if sign > 0:
        b += line(x, y - s, x, y + s, st, 2)
    if label:
        b += T(x, y + r + 14 if below else y - r - 6, label, size, INK, weight=700)
    return b


def electron(x, y, r=6):
    return circle(x, y, r, NEG_FILL, BLUE, 1.2) + line(x - 3, y, x + 3, y, BLUE, 1.5)


def head(x, y, ux, uy, size=7, color=EF):
    """(x, y)에 꼭짓점이 있고 (ux, uy) 방향을 가리키는 작은 화살촉"""
    px, py = -uy, ux
    bx, by = x - ux * size, y - uy * size
    hw = size * 0.45
    return poly([(x, y), (bx + px * hw, by + py * hw), (bx - px * hw, by - py * hw)], color)


def field_arrow(x1, y1, x2, y2, w=1.4, at=0.5):
    """전기력선 한 줄(직선)과 화살촉 (at = 화살촉 위치, 0 시작 ~ 1 끝)"""
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    mx, my = x1 + (x2 - x1) * at + ux * 3.5, y1 + (y2 - y1) * at + uy * 3.5
    return line(x1, y1, x2, y2, EF, w) + head(mx, my, ux, uy)


def _efield(charges, x, y):
    ex = ey = 0.0
    for cx, cy, q in charges:
        dx, dy = x - cx, y - cy
        r2 = dx * dx + dy * dy
        if r2 < 1e-6:
            continue
        r3 = r2 ** 1.5
        ex += q * dx / r3
        ey += q * dy / r3
    return ex, ey


def _trace(charges, x, y, sgn, stop_r, bound, step=1.0, max_steps=6000):
    """(x, y)에서 시작해 전기장 방향(sgn=1) 또는 반대 방향(sgn=-1)으로 따라간 점들"""
    sinks = [(cx, cy) for cx, cy, q in charges if q * sgn < 0]

    def d(px, py):
        ex, ey = _efield(charges, px, py)
        L = math.hypot(ex, ey)
        return (sgn * ex / L, sgn * ey / L) if L > 1e-12 else None

    pts = [(x, y)]
    for _ in range(max_steps):
        k1 = d(x, y)
        if not k1:
            break
        k2 = d(x + k1[0] * step / 2, y + k1[1] * step / 2)
        k3 = d(x + k2[0] * step / 2, y + k2[1] * step / 2) if k2 else None
        k4 = d(x + k3[0] * step, y + k3[1] * step) if k3 else None
        if not k4:
            break
        x += step * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += step * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        pts.append((x, y))
        if any(math.hypot(x - sx, y - sy) < stop_r for sx, sy in sinks):
            break
        if not (bound[0] <= x <= bound[2] and bound[1] <= y <= bound[3]):
            break
    return pts


_clip_no = [0]


def field_lines(charges, box, per_q=12, offset=0.0, r0=11, arrow_max=46, w=1.3):
    """점전하들(charges = [(x, y, 전하량)])이 만드는 전기력선. box = (x0, y0, x1, y1) 안만 그린다.
    (+)전하에서 출발하고, (+)전하가 없으면 (−)전하에서 거꾸로 따라간다.
    전기력선 수는 전하량에 비례한다 (전하량 1당 per_q개)."""
    _clip_no[0] += 1
    cid = f'u21clip{_clip_no[0]}'
    x0, y0, x1, y1 = box
    ext = (x0 - 600, y0 - 600, x1 + 600, y1 + 600)
    pos = [c for c in charges if c[2] > 0]
    src, sgn = (pos, 1) if pos else ([c for c in charges if c[2] < 0], -1)
    paths, heads = '', ''
    for cx, cy, q in src:
        n = round(abs(q) * per_q)
        for k in range(n):
            a = 2 * math.pi * (k + offset) / n
            pts = _trace(charges, cx + r0 * math.cos(a), cy + r0 * math.sin(a), sgn, r0, ext)
            pts = pts[::3] + [pts[-1]]
            paths += '<path d="M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts) + \
                     f'" fill="none" stroke="{EF}" stroke-width="{w}"/>'
            # 보이는 부분의 가운데쯤(출발점에서 arrow_max 이내)에 화살촉
            inside = [p for p in pts if x0 + 4 <= p[0] <= x1 - 4 and y0 + 4 <= p[1] <= y1 - 4]
            if len(inside) < 3:
                continue
            vis = 0.0
            for i in range(1, len(pts)):
                if pts[i] in inside and pts[i - 1] in inside:
                    vis += math.dist(pts[i], pts[i - 1])
            target, s = min(vis / 2, arrow_max), 0.0
            for i in range(1, len(pts)):
                if pts[i] in inside and pts[i - 1] in inside:
                    s += math.dist(pts[i], pts[i - 1])
                    if s >= target:
                        (ax, ay), (bx, by) = pts[i - 1], pts[i]
                        L = math.dist(pts[i - 1], pts[i]) or 1
                        ux, uy = (bx - ax) / L * sgn, (by - ay) / L * sgn
                        heads += head(bx + ux * 3, by + uy * 3, ux, uy)
                        break
    return (f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{paths}{heads}</g>')


def plate(x1, x2, y, sign, h=10, marks=True):
    """가로로 놓인 금속판. sign > 0이면 (+)판."""
    fill, st = (PLATE_POS, RED) if sign > 0 else (PLATE_NEG, BLUE)
    b = rect(x1, y, x2 - x1, h, fill, INK, 1, 1.2)
    if marks:
        n = int((x2 - x1) // 34)
        for k in range(n):
            mx = x1 + (x2 - x1) * (k + 0.5) / n
            b += line(mx - 3, y + h / 2, mx + 3, y + h / 2, st, 1.6)
            if sign > 0:
                b += line(mx, y + h / 2 - 3, mx, y + h / 2 + 3, st, 1.6)
    return b


def vplate(x, y1, y2, sign, w=10, marks=True):
    """세로로 세운 금속판"""
    fill, st = (PLATE_POS, RED) if sign > 0 else (PLATE_NEG, BLUE)
    b = rect(x, y1, w, y2 - y1, fill, INK, 1, 1.2)
    if marks:
        n = int((y2 - y1) // 30)
        for k in range(n):
            my = y1 + (y2 - y1) * (k + 0.5) / n
            b += line(x + w / 2 - 3, my, x + w / 2 + 3, my, st, 1.6)
            if sign > 0:
                b += line(x + w / 2, my - 3, x + w / 2, my + 3, st, 1.6)
    return b


def battery_v(x, y, label='', size=11.5):
    """세로 방향 전지 기호. (x, y)가 가운데. 위쪽 긴 선이 (+)극."""
    return (line(x - 12, y - 4, x + 12, y - 4, INK, 1.8) + line(x - 6, y + 4, x + 6, y + 4, INK, 3)
            + T(x + 18, y + 4, label, size, INK, 'start', 700))


def panel(x, y, w, h):
    return rect(x, y, w, h, '#fbfcfe', '#d5dbe6', 6, 1)


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node(x, title, sub, color):
        return (rect(x, 14, 140, 58, '#fff', color, 9, 2)
                + T(x + 70, 39, title, 12.5, color, weight=700) + T(x + 70, 59, sub, 10.5, MUTED))
    b = node(4, '① 전하와 전기력', '쿨롱 법칙', RED)
    b += node(170, '② 전기장', '전하가 만드는 힘의 공간', EF)
    b += node(336, '③ 전위차', '평행판: Δ' + I('V') + ' = ' + I('Ed'), BLUE)
    b += node(502, '④ 전하의 운동과 활용', '전자총, 정전기 집진기', INK)
    for x in (144, 310, 476):
        b += arrow(x + 1, 43, x + 25, 43, MUTED, 1.8, 9)
    return svg(646, 86, b)


# ── 1. 전하와 전기력 ──────────────────────────────────────
def fig_forces():
    b = panel(6, 6, 300, 120) + panel(334, 6, 300, 120)
    # (가) 같은 종류: 전하량이 달라도 힘의 크기는 같다
    b += charge(110, 52, 1, label='+' + I('q')) + charge(206, 52, 1, r=13, label='+2' + I('q'))
    b += arrow(97, 52, 45, 52, RED, 2.6) + arrow(221, 52, 273, 52, RED, 2.6)
    b += T(70, 42, I('F'), 13, RED, weight=700) + T(248, 42, I('F'), 13, RED, weight=700)
    b += T(158, 94, '전하량이 달라도 두 힘의 크기는 같다', 10.5, MUTED)
    b += T(156, 116, '(가) 같은 종류: 서로 밀어낸다 (척력)', 11.5, INK, weight=700)
    # (나) 다른 종류
    b += charge(434, 52, 1, label='+' + I('q')) + charge(534, 52, -1, label='−' + I('q'))
    b += arrow(447, 52, 482, 52, RED, 2.6) + arrow(521, 52, 486, 52, RED, 2.6)
    b += T(462, 40, I('F'), 13, RED, weight=700) + T(506, 40, I('F'), 13, RED, weight=700)
    b += T(484, 116, '(나) 다른 종류: 서로 당긴다 (인력)', 11.5, INK, weight=700)
    return svg(640, 132, b)


def fig_coulomb_r():
    b = ''
    rows = [(80, 72, I('F'), ''), (160, 18, I('F') + ' / 4', '(1/4배)'), (240, 8, I('F') + ' / 9', '(1/9배)')]
    for i, (gap, L, lab, note) in enumerate(rows):
        y = 26 + i * 50
        x1, x2 = 110, 110 + gap
        b += charge(x1, y, 1, r=10) + charge(x2, y, 1, r=10)
        hd = 7 if L < 20 else None
        b += arrow(x1 - 11, y, x1 - 11 - L, y, RED, 2.4, hd) + arrow(x2 + 11, y, x2 + 11 + L, y, RED, 2.4, hd)
        b += line(x1, y + 14, x1, y + 22, MUTED, 1) + line(x2, y + 14, x2, y + 22, MUTED, 1)
        b += arrow((x1 + x2) / 2, y + 18, x1 + 1, y + 18, MUTED, 1, 6) + arrow((x1 + x2) / 2, y + 18, x2 - 1, y + 18, MUTED, 1, 6)
        b += T((x1 + x2) / 2, y + 31, ['', '2', '3'][i] + I('r'), 11, MUTED, weight=700)
        b += T(392, y + 5, lab, 13, RED, 'start', 700) + T(436, y + 5, note, 10.5, MUTED, 'start')
    # 오른쪽: F-r 그래프
    ox, oy, sx, top = 498, 150, 38, 26
    b += arrow(ox, oy, ox + 136, oy, INK, 1.2, 7) + arrow(ox, oy, ox, top - 8, INK, 1.2, 7)
    b += T(ox + 138, oy + 15, I('r'), 12, INK) + T(ox - 6, top - 6, I('F'), 12, INK, 'end')
    fmax = oy - top - 22
    pts = []
    for k in range(0, 101):
        r = 0.9 + k * (3.25 - 0.9) / 100
        pts.append((ox + r * sx, oy - fmax / r ** 2))
    b += '<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{RED}" stroke-width="2"/>'
    for r, lab in ((1, I('F')), (2, I('F') + '/4'), (3, I('F') + '/9')):
        px, py = ox + r * sx, oy - fmax / r ** 2
        b += line(px, oy, px, py, MUTED, 1, '3 3') + line(ox, py, px, py, MUTED, 1, '3 3') + circle(px, py, 3, RED, RED, 1)
        b += T(px, oy + 15, ['', '', '2', '3'][r] + I('r'), 11, MUTED)
        b += T(px + 7, py - 5, lab, 10.5, RED, 'start', 700)
    return svg(640, 166, b)


def _label_along(x1, y1, x2, y2, text, off=14, color=RED, size=12.5):
    """화살표 (x1,y1)→(x2,y2)의 가운데 옆(진행 방향의 왼쪽이면 off > 0)에 글자"""
    L = math.hypot(x2 - x1, y2 - y1) or 1
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    mx, my = (x1 + x2) / 2 + uy * off, (y1 + y2) / 2 - ux * off
    return T(mx, my + 4, text, size, color, weight=700)


def fig_field_idea():
    b = panel(6, 6, 300, 192) + panel(334, 6, 300, 192)
    # (가) 지구와 중력장
    ex, ey, er = 150, 100, 32
    b += circle(ex, ey, er, '#cfe6d2', GREEN, 1.6) + T(ex, ey + 4, '지구', 12, '#1d5e3a', weight=700)
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        r1, r2 = er + 36, er + 9
        b += arrow(ex + r1 * math.cos(a), ey + r1 * math.sin(a), ex + r2 * math.cos(a), ey + r2 * math.sin(a), EF, 1.6, 8)
    mx, my = 252, 40
    b += rect(mx - 11, my - 11, 22, 22, WOOD, INK, 3, 1.2) + T(mx, my + 5, I('m'), 12, INK)
    L = math.hypot(ex - mx, ey - my)
    ux, uy = (ex - mx) / L, (ey - my) / L
    a1, a2 = (mx + ux * 15, my + uy * 15), (mx + ux * 56, my + uy * 56)
    b += arrow(*a1, *a2, RED, 2.6) + _label_along(*a1, *a2, I('mg'), -16)
    b += T(24, 30, '중력장 ' + I('g'), 12, EF_TEXT, 'start', 700)
    b += T(156, 186, '(가) 지구가 만든 중력장 속의 물체', 11.5, INK, weight=700)
    # (나) 전하와 전기장
    qx, qy = 478, 100
    b += charge(qx, qy, 1, r=14)
    b += T(qx - 22, qy - 20, '+' + I('Q'), 12, INK, 'end', 700)
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        r1, r2 = 21, 52
        b += arrow(qx + r1 * math.cos(a), qy + r1 * math.sin(a), qx + r2 * math.cos(a), qy + r2 * math.sin(a), EF, 1.6, 8)
    # (+) 시험 전하는 바깥쪽으로, (−) 시험 전하는 안쪽으로 힘을 받는다
    px, py = 582, 46
    L = math.hypot(px - qx, py - qy)
    ux, uy = (px - qx) / L, (py - qy) / L
    a1, a2 = (px + ux * 10, py + uy * 10), (px + ux * 42, py + uy * 42)
    b += charge(px, py, 1, r=9) + arrow(*a1, *a2, RED, 2.4) + _label_along(*a1, *a2, I('qE'), -14)
    b += T(px - 13, py - 6, '+' + I('q'), 11.5, INK, 'end', 700)
    nx, ny = 386, 148
    L = math.hypot(nx - qx, ny - qy)
    ux, uy = (qx - nx) / L, (qy - ny) / L
    a1, a2 = (nx + ux * 10, ny + uy * 10), (nx + ux * 40, ny + uy * 40)
    b += charge(nx, ny, -1, r=9) + arrow(*a1, *a2, RED, 2.4) + _label_along(*a1, *a2, I('qE'), 14)
    b += T(nx - 13, ny + 5, '−' + I('q'), 11.5, INK, 'end', 700)
    b += T(352, 30, '전기장 ' + I('E'), 12, EF_TEXT, 'start', 700)
    b += T(484, 186, '(나) 전하 +' + I('Q') + '가 만든 전기장 속의 전하', 11.5, INK, weight=700)
    return svg(640, 204, b)


def fig_lines():
    b = ''
    specs = [
        ('(가) 양(+)전하', [(75, 75, 1)], 0.0),
        ('(나) 음(−)전하', [(75, 75, -1)], 0.0),
        ('(다) 양전하와 음전하', [(40, 75, 1), (110, 75, -1)], 0.0),
        ('(라) 두 양전하', [(44, 75, 1), (106, 75, 1)], 0.5),
    ]
    for i, (title, cs, off) in enumerate(specs):
        ox = 2 + i * 160
        b += panel(ox, 2, 150, 150)
        abs_cs = [(ox + x, 2 + y, q) for x, y, q in cs]
        b += field_lines(abs_cs, (ox + 1, 3, ox + 149, 151), per_q=12, offset=off, arrow_max=40)
        for x, y, q in abs_cs:
            b += charge(x, y, q, r=10)
        b += T(ox + 75, 172, title, 11.5, INK, weight=700)
    return svg(640, 180, b)


# ── 3. 전위차 ─────────────────────────────────────────────
def fig_plates():
    b = plate(80, 360, 30, 1) + plate(80, 360, 170, -1)
    for x in (100, 140, 180, 260, 300, 340):
        b += field_arrow(x, 42, x, 168)
    b += field_arrow(220, 42, 220, 168)
    # (+)전하는 아래로, (−)전하는 위로 qE
    b += charge(160, 80, 1, r=10) + arrow(160, 91, 160, 130, RED, 2.6)
    b += T(160, 147, I('qE'), 12.5, RED, weight=700, halo=True)
    b += charge(280, 136, -1, r=10) + arrow(280, 125, 280, 86, RED, 2.6)
    b += T(280, 77, I('qE'), 12.5, RED, weight=700, halo=True)
    # 전원
    b += line(80, 35, 34, 35, INK, 1.4) + line(34, 35, 34, 96, INK, 1.4) + line(34, 104, 34, 175, INK, 1.4)
    b += line(34, 175, 80, 175, INK, 1.4)
    b += line(22, 96, 46, 96, INK, 1.8) + line(28, 104, 40, 104, INK, 3)
    b += T(16, 104, I('V'), 13, INK, 'end', 700)
    b += vdim(374, 40, 170, I('d'), MUTED, size=13)
    # 오른쪽 범례와 설명
    b += field_arrow(420, 44, 462, 44) + T(472, 48, '전기장 ' + I('E') + ' (전기력선)', 11.5, EF_TEXT, 'start', 700)
    b += arrow(420, 72, 462, 72, RED, 2.4) + T(472, 76, '전기력 ' + I('F') + ' = ' + I('qE'), 11.5, RED, 'start', 700)
    for i, t in enumerate(['전기력선이 나란하고 간격이 같다.', '→ 전기장의 세기와 방향이', '    어디서나 같다 (균일한 전기장).',
                           '(+)전하: 전기장 방향으로 힘', '(−)전하: 전기장 반대 방향으로 힘']):
        b += T(420, 108 + i * 18 + (8 if i > 2 else 0), t, 11, INK if i < 3 else MUTED, 'start')
    return svg(640, 196, b)


def fig_analogy():
    b = panel(6, 6, 300, 226) + panel(334, 6, 300, 226)
    # (가) 중력장: 물체를 높이 h만큼 들어 올린다
    b += floor(30, 280, 184)
    for x in (44,):
        b += arrow(x, 40, x, 76, EF, 1.5, 8)
    b += T(44, 32, I('g'), 12, EF_TEXT, weight=700)
    b += rect(118, 160, 30, 24, WOOD, INK, 3, 1.2, ' opacity="0.35" stroke-dasharray="4 3"')
    b += rect(118, 70, 30, 24, WOOD, INK, 3, 1.2) + T(133, 87, I('m'), 12, INK)
    b += arrow(133, 70, 133, 38, RED, 2.4) + T(139, 46, I('F') + ' = ' + I('mg'), 11.5, RED, 'start', 700)
    b += arrow(133, 94, 133, 126, RED, 2.4) + T(139, 120, I('mg'), 11.5, RED, 'start', 700)
    b += arrow(186, 172, 186, 86, PURPLE, 2.2) + T(194, 134, I('h'), 13, PURPLE, 'start', 700)
    b += T(212, 76, '위치 에너지', 11, '#1d5e3a', 'start', 700) + T(212, 92, I('mgh') + ' 증가', 11, '#1d5e3a', 'start', 700)
    b += T(156, 202, '높이 0 (기준면)', 10.5, MUTED)
    b += T(156, 222, '(가) 물체를 높이 ' + I('h') + '만큼 들어 올린다: ' + I('W') + ' = ' + I('mgh'), 11.5, INK, weight=700)
    # (나) 전기장: (+)전하를 전기장과 반대 방향으로 d만큼 옮긴다
    b += plate(356, 612, 26, 1) + plate(356, 612, 174, -1)
    for x in (372, 600):
        b += field_arrow(x, 38, x, 172)
    b += T(380, 56, I('E'), 12, EF_TEXT, 'start', 700)
    b += circle(432, 160, 10, POS_FILL, RED, 1.2, '3 2')
    b += charge(432, 70, 1, r=10)
    b += arrow(432, 59, 432, 42, RED, 2.4) + T(438, 52, I('F') + ' = ' + I('qE'), 11.5, RED, 'start', 700)
    b += arrow(432, 81, 432, 114, RED, 2.4) + T(438, 108, I('qE'), 11.5, RED, 'start', 700)
    b += arrow(484, 160, 484, 74, PURPLE, 2.2) + T(492, 122, I('d'), 13, PURPLE, 'start', 700)
    b += T(508, 76, '전기적 위치', 11, '#1d5e3a', 'start', 700) + T(508, 92, '에너지 ' + I('qEd'), 11, '#1d5e3a', 'start', 700)
    b += T(508, 108, '증가', 11, '#1d5e3a', 'start', 700)
    b += T(484, 202, '(−)판: 전위 0 (기준)', 10.5, MUTED)
    b += T(484, 222, '(나) (+)전하를 ' + I('d') + '만큼 옮긴다: ' + I('W') + ' = ' + I('qEd'), 11.5, INK, weight=700)
    return svg(640, 238, b)


def fig_equipotential():
    x1, x2, top, bot = 110, 400, 30, 170
    b = plate(x1, x2, top - 10, 1) + plate(x1, x2, bot, -1)
    for x in (140, 200, 260, 320, 380):
        b += field_arrow(x, top + 2, x, bot - 2, at=0.36)
    for k, v in ((1, '75 V'), (2, '50 V'), (3, '25 V')):
        y = top + k * 35
        b += line(x1, y, x2, y, EQUI, 1.3, '6 4') + T(x2 + 10, y + 4, v, 11.5, MUTED, 'start', 700)
    b += T(x2 + 10, top - 1, '100 V', 11.5, RED, 'start', 700) + T(x2 + 10, bot + 9, '0 V', 11.5, BLUE, 'start', 700)
    # 자
    b += line(84, top, 84, bot, INK, 1.2)
    for k in range(5):
        y = bot - k * 35
        b += line(78, y, 90, y, INK, 1.2) + T(72, y + 4, f'{k} cm', 10.5, MUTED, 'end')
    b += T(254, 196, '점선(등전위선) 위의 점들은 전위가 같다', 10.5, MUTED)
    # 오른쪽: 전위-거리 그래프
    ox, oy = 500, 170
    b += arrow(ox, oy, ox + 132, oy, INK, 1.2, 7) + arrow(ox, oy, ox, top - 12, INK, 1.2, 7)
    b += T(ox + 4, top - 12, '전위(V)', 10.5, INK, 'start') + T(ox + 126, oy + 30, '(−)판에서의 거리', 10.5, INK, 'end')
    for k in range(5):
        gx, gy = ox + k * 28, oy - k * 35
        b += T(gx, oy + 14, str(k), 10, MUTED) + T(ox - 6, gy + 4, str(25 * k), 10, MUTED, 'end')
        if k:
            b += line(ox, gy, gx, gy, '#c5ccd8', 1, '3 3') + line(gx, oy, gx, gy, '#c5ccd8', 1, '3 3')
    b += line(ox, oy, ox + 112, oy - 140, BLUE, 2.4)
    b += T(ox + 120, oy + 14, '(cm)', 10, MUTED, 'start')
    return svg(640, 204, b)


def fig_lightning():
    b = ''
    # 구름
    for cx, cy, rx, ry in ((150, 52, 70, 30), (220, 40, 62, 32), (290, 52, 70, 30), (220, 66, 120, 24)):
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#c9ced8"/>'
    for k in range(9):
        x = 128 + k * 23
        b += line(x - 4, 86, x + 4, 86, BLUE, 2)
    b += T(366, 50, '구름 아랫부분: (−)전하', 11, BLUE, 'start', 700)
    # 땅과 건물
    b += rect(20, 212, 420, 14, '#e3d6bf', 'none', 0, 0) + line(20, 212, 440, 212, INK, 1.6)
    for k in range(10):
        x = 40 + k * 40
        b += line(x - 4, 220, x + 4, 220, RED, 1.8) + line(x, 216, x, 224, RED, 1.8)
    b += T(446, 222, '땅: (+)전하', 11, RED, 'start', 700)
    b += rect(300, 132, 44, 80, '#dfe3ea', INK, 1, 1.2)
    for r in range(3):
        for c in range(2):
            b += rect(308 + c * 18, 144 + r * 20, 10, 12, '#b9c6dc', 'none', 0, 0)
    b += line(322, 132, 322, 118, INK, 2) + poly([(322, 110), (318, 119), (326, 119)], INK)
    b += T(332, 126, '피뢰침', 11, INK, 'start', 700)
    # 번개
    pts = [(226, 88), (252, 104), (240, 108), (282, 118), (270, 122), (321, 111)]
    b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#f2c230" stroke-width="5" stroke-linejoin="round"/>'
    b += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="#b8860b" stroke-width="1.4" stroke-linejoin="round"/>'
    # 전위차
    b += arrow(70, 150, 70, 92, MUTED, 1.4, 8) + arrow(70, 150, 70, 208, MUTED, 1.4, 8)
    b += T(80, 146, '전위차', 11, INK, 'start', 700) + T(80, 162, '수억 V', 11, INK, 'start', 700)
    return svg(560, 232, b)


# ── 4. 전하의 운동과 활용 ─────────────────────────────────
def fig_electron_gun():
    b = vplate(66, 40, 160, -1) + vplate(300, 40, 92, 1) + vplate(300, 108, 160, 1)
    # 필라멘트
    zz = ' '.join(f'{52 - (k % 2) * 8},{60 + k * 10}' for k in range(9))
    b += f'<polyline points="{zz}" fill="none" stroke="{ORANGE}" stroke-width="2"/>'
    b += T(40, 34, '가열한 필라멘트', 10.5, ORANGE, 'middle', 700)
    for y in (50, 66, 134, 150):
        b += field_arrow(298, y, 78, y, 1.2)
    # 가속되는 전자
    for x, L in ((100, 8), (148, 16), (196, 22), (244, 27)):
        b += electron(x, 100) + arrow(x + 7, 100, x + 7 + L, 100, BLUE, 2, 7)
    b += arrow(150, 82, 186, 82, RED, 2.2, 9) + T(192, 86, '전기력', 10.5, RED, 'start', 700)
    for x in (352, 412, 472):
        b += electron(x, 100) + arrow(x + 7, 100, x + 7 + 30, 100, BLUE, 2, 7)
    # 형광 스크린
    b += rect(540, 40, 12, 120, '#d8f0c8', INK, 2, 1.2)
    b += f'<circle cx="540" cy="100" r="10" fill="#b7f27a" opacity="0.8"/>'
    b += T(546, 176, '형광 스크린', 10.5, INK, 'middle', 700)
    # 전원
    b += line(71, 160, 71, 186, INK, 1.3) + line(71, 186, 176, 186, INK, 1.3)
    b += line(176, 176, 176, 196, INK, 3) + line(184, 172, 184, 200, INK, 1.8)
    b += line(184, 186, 305, 186, INK, 1.3) + line(305, 186, 305, 160, INK, 1.3)
    b += T(180, 214, '전압 ' + I('V'), 11.5, INK, 'middle', 700)
    b += T(62, 176, '(−)', 11, BLUE, 'end', 700) + T(314, 176, '(+)', 11, RED, 'start', 700)
    b += T(186, 123, '점점 빨라진다', 10.5, BLUE, 'middle', 700) + T(430, 123, '일정한 속력', 10.5, BLUE, 'middle', 700)
    b += T(190, 30, '전기장 ' + I('E'), 11, EF_TEXT, 'middle', 700)
    return svg(600, 222, b)


def fig_precipitator():
    b = vplate(190, 34, 214, 1, w=12) + vplate(430, 34, 214, 1, w=12)
    # 가운데 (−) 전극선
    b += line(316, 20, 316, 214, INK, 2.2)
    for y in range(50, 210, 30):
        b += line(310, y, 322, y, BLUE, 2)
    b += line(316, 20, 470, 20, INK, 1.2) + T(476, 24, '(−) 전극: 높은 전압', 11, BLUE, 'start', 700)
    for y in (60, 140):
        b += field_arrow(204, y, 306, y, 1.2) + field_arrow(428, y, 326, y, 1.2)
    # 들어오는 연기와 먼지
    for x, y in ((250, 236), (290, 244), (340, 238), (378, 246), (270, 222), (360, 222)):
        b += circle(x, y, 3.5, DUST, 'none', 0)
    for x in (264, 316, 368):
        b += arrow(x, 260, x, 228, '#9aa7c2', 2, 8)
    b += T(316, 276, '먼지가 섞인 연기', 11, INK, 'middle', 700)
    # 전자를 얻은 먼지가 판으로 끌려간다
    for x, y, dirn in ((290, 186, -1), (344, 168, 1), (282, 110, -1), (352, 92, 1)):
        b += circle(x, y, 4.5, NEG_FILL, BLUE, 1.2) + line(x - 2.5, y, x + 2.5, y, BLUE, 1.3)
        b += arrow(x + dirn * 7, y, x + dirn * 30, y, RED, 1.8, 7)
    for y in range(52, 206, 14):
        b += circle(206, y, 3, DUST, 'none', 0) + circle(426, y + 7, 3, DUST, 'none', 0)
    # 깨끗한 공기
    for x in (264, 368):
        b += arrow(x, 46, x, 8, '#8fb4e8', 2.4, 9)
    b += T(316, 10, '깨끗한 공기', 11, BLUE, 'middle', 700)
    b += T(180, 110, '(+) 집진판', 11, RED, 'end', 700) + T(180, 126, '먼지가 달라붙는다', 10.5, INK, 'end')
    b += T(452, 110, '(+) 집진판', 11, RED, 'start', 700)
    return svg(640, 284, b)


# ── 예제와 문제 그림 ──────────────────────────────────────
def neutral(x, y, name, r=11):
    """부호를 감춘 전하 (문제용)"""
    return circle(x, y, r, '#e3e7ee', INK, 1.4) + T(x, y + 4.5, name, 12, INK, weight=700)


def fig_ex_dipole():
    box = (2, 2, 298, 168)
    cs = [(112, 86, 1), (190, 86, -1)]
    b = panel(2, 2, 296, 166) + field_lines(cs, box, per_q=12, offset=0.0, arrow_max=34)
    b += neutral(112, 86, 'A') + neutral(190, 86, 'B')
    b += circle(151, 86, 3.5, INK, INK, 1) + T(151, 78, 'P', 12, INK, weight=700, halo=True)
    b += circle(52, 26, 3.5, INK, INK, 1) + T(62, 30, 'Q', 12, INK, 'start', 700, halo=True)
    return svg(300, 170, b)


def fig_ex_equi():
    x1, x2, top, bot = 70, 262, 22, 142
    b = plate(x1, x2, top - 10, 1) + plate(x1, x2, bot, -1)
    for x in (88, 148, 208, 250):
        b += field_arrow(x, top + 2, x, bot - 2, 1.1, at=0.18)
    for k, v in ((1, '80 V'), (2, '40 V')):
        y = top + k * 40
        b += line(x1, y, x2, y, EQUI, 1.3, '6 4') + T(x2 + 8, y + 4, v, 11, MUTED, 'start', 700)
    b += T(x2 + 8, top - 1, '120 V', 11, RED, 'start', 700) + T(x2 + 8, bot + 9, '0 V', 11, BLUE, 'start', 700)
    for name, x, y in (('A', 118, top + 40), ('B', 230, top + 40), ('C', 178, top + 80)):
        b += circle(x, y, 3.5, INK, INK, 1) + T(x, y - 7, name, 12, INK, weight=700, halo=True)
    b += vdim(50, top, bot, '3 cm', MUTED, 'left', 11)
    return svg(312, 158, b)


def fig_q_line():
    b = line(30, 50, 560, 50, INK, 1.4) + arrow(540, 50, 566, 50, INK, 1.4, 8) + T(570, 54, I('x'), 13, INK, 'start')
    for k in range(4):
        x = 90 + k * 130
        b += line(x, 46, x, 54, INK, 1.2)
        b += T(x, 74, ['0', I('d'), '2' + I('d'), '3' + I('d')][k], 12, INK)
    b += charge(90, 50, 1, r=11) + T(90, 30, 'A (+' + I('q') + ')', 12, INK, weight=700)
    b += charge(480, 50, 1, r=14) + T(480, 27, 'B (+4' + I('q') + ')', 12, INK, weight=700)
    return svg(600, 84, b)


def fig_q_unequal():
    box = (2, 2, 358, 178)
    cs = [(130, 92, 2), (232, 92, -1)]
    b = panel(2, 2, 356, 176) + field_lines(cs, box, per_q=8, offset=0.0, arrow_max=36)
    b += neutral(130, 92, 'A', 12) + neutral(232, 92, 'B')
    return svg(360, 180, b)
