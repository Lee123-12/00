"""Ⅱ-5 전류의 자기 작용과 에너지 전환: 그림

색 약속: 전류 = 주황(화살표, ⊙ 종이면에서 나오는 방향, ⊗ 종이면으로 들어가는 방향),
자기장(자기력선) = 보라, 힘 = 빨강, 자석의 N극 = 빨강, S극 = 파랑, 회전 방향 = 검은 곡선 화살표
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_5 import FLOW, FLOW_LINE, FLOW_TEXT
from units.fig_u1_6 import block_arrow
from units.fig_u2_1 import _trace, panel
from units.fig_u2_2 import CUR, CUR_TEXT, battery_h, cur, wire
from units.fig_u2_4 import MAG, MAG_TEXT, N_FILL, S_FILL, IRON, compass, mhead

SKIN, SKIN_LINE = '#f7dcc0', '#b98a62'
COPPER = '#b5651d'


# ── 공용 도구 ─────────────────────────────────────────────
def out_dot(x, y, r=7, color=CUR):
    """⊙ 종이면에서 나오는 방향"""
    return circle(x, y, r, '#fff', color, 1.6) + circle(x, y, max(1.6, r * 0.26), color, 'none', 0)


def in_cross(x, y, r=7, color=CUR):
    """⊗ 종이면으로 들어가는 방향"""
    d = r * 0.6
    return (circle(x, y, r, '#fff', color, 1.6) + line(x - d, y - d, x + d, y + d, color, 1.6)
            + line(x - d, y + d, x + d, y - d, color, 1.6))


def wfield(wires, x, y, b0=(0.0, 0.0)):
    """종이면에 수직인 직선 도선들이 만드는 자기장(화면 좌표, y는 아래쪽이 +).
    wires = [(x, y, I)] 이고 I > 0이면 전류가 종이면에서 나온다(⊙). b0 = 함께 있는 균일한 자기장"""
    bx, by = b0
    for wx, wy, cur_i in wires:
        dx, dy = x - wx, y - wy
        r2 = dx * dx + dy * dy
        if r2 < 1e-9:
            continue
        bx += cur_i * dy / r2
        by += -cur_i * dx / r2
    return bx, by


def trace(fn, x, y, box, step=1.2, max_len=4000, stop=(), stop_r=6, close=True, sgn=1):
    """(x, y)에서 자기장 fn(x, y) 방향으로 따라간 점들. 닫힌 곡선이 되면 멈춘다."""
    def d(px, py):
        bx, by = fn(px, py)
        n = math.hypot(bx, by)
        return (sgn * bx / n, sgn * by / n) if n > 1e-12 else None

    sx, sy = x, y
    pts, length = [(x, y)], 0.0
    while length < max_len:
        k1 = d(x, y)
        k2 = k1 and d(x + k1[0] * step / 2, y + k1[1] * step / 2)
        k3 = k2 and d(x + k2[0] * step / 2, y + k2[1] * step / 2)
        k4 = k3 and d(x + k3[0] * step, y + k3[1] * step)
        if not k4:
            break
        x += step * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += step * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        length += step
        pts.append((x, y))
        if any(math.hypot(x - a, y - b) < stop_r for a, b in stop):
            break
        if not (box[0] <= x <= box[2] and box[1] <= y <= box[3]):
            break
        if close and length > 30 * step and math.hypot(x - sx, y - sy) < step * 1.5:
            pts.append((sx, sy))
            break
    return pts


_clip = [0]


def flines(lines, box, w=1.3, at=(0.5,), color=MAG, head=7):
    """점 목록들을 box 안에만 그리고, 보이는 가장 긴 구간의 at 위치에 화살촉을 붙인다."""
    _clip[0] += 1
    cid = f'u25clip{_clip[0]}'
    x0, y0, x1, y1 = box
    paths = heads = ''
    for pts in lines:
        if len(pts) < 2:
            continue
        pp = pts[::2] + [pts[-1]]
        paths += ('<path d="M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pp)
                  + f'" fill="none" stroke="{color}" stroke-width="{w}"/>')
        runs, run = [], []
        for p in pts:
            if x0 + 6 <= p[0] <= x1 - 6 and y0 + 6 <= p[1] <= y1 - 6:
                run.append(p)
            elif run:
                runs.append(run)
                run = []
        if run:
            runs.append(run)
        if not runs:
            continue
        run = max(runs, key=lambda r: sum(math.dist(r[i], r[i - 1]) for i in range(1, len(r))))
        total = sum(math.dist(run[i], run[i - 1]) for i in range(1, len(run)))
        if total < 16:
            continue
        for frac_at in at:
            s, target = 0.0, total * frac_at
            for i in range(1, len(run)):
                seg = math.dist(run[i], run[i - 1])
                s += seg
                if s >= target:
                    (ax, ay), (bx, by) = run[i - 1], run[i]
                    ux, uy = (bx - ax) / (seg or 1), (by - ay) / (seg or 1)
                    heads += mhead(bx + ux * 3, by + uy * 3, ux, uy, head, color)
                    break
    return (f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{paths}{heads}</g>')


def ell_arrow(cx, cy, rx, ry, color=MAG, w=1.4, ccw_front_right=True, heads=True, back_dash=False):
    """비스듬히 본 원(타원) 모양 자기력선. 앞쪽(아래 반)은 실선, 뒤쪽(위 반)은 back_dash면 점선.
    ccw_front_right=True이면 앞쪽에서 오른쪽으로 향한다."""
    b = (f'<path d="M{cx - rx:.1f},{cy:.1f} A{rx},{ry} 0 0 0 {cx + rx:.1f},{cy:.1f}" fill="none" '
         f'stroke="{color}" stroke-width="{w}"/>')
    dash = ' stroke-dasharray="4 3"' if back_dash else ''
    b += (f'<path d="M{cx - rx:.1f},{cy:.1f} A{rx},{ry} 0 0 1 {cx + rx:.1f},{cy:.1f}" fill="none" '
          f'stroke="{color}" stroke-width="{w}"{dash}/>')
    if heads:
        s = 1 if ccw_front_right else -1
        for th in (125, 305):                       # 화면 각도(도): 125 = 앞쪽 왼편, 305 = 뒤쪽 오른편
            t = math.radians(th)
            px, py = cx + rx * math.cos(t), cy + ry * math.sin(t)
            ux, uy = s * rx * math.sin(t), -s * ry * math.cos(t)
            L = math.hypot(ux, uy) or 1
            b += mhead(px + ux / L * 3.5, py + uy / L * 3.5, ux / L, uy / L, 7, color)
    return b


def rot_arrow(cx, cy, r, a0, a1, w=2.2):
    """회전 방향(검은 곡선 화살표)"""
    return arc_arrow(cx, cy, r, a0, a1, INK, w, 9)


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 190, 58, '#fff', color, 9, 2)
                + T(x + 95, 39, title, 12.5, color, weight=700) + T(x + 95, 59, subt, 10.5, MUTED))
    b = node_(4, '① 전류가 만드는 자기장', '직선 도선, 원형 도선, 코일', MAG)
    b += node_(226, '② 자기장 속 전류가 받는 힘', '힘의 방향과 크기', RED)
    b += node_(448, '③ 스피커와 전동기', '전기 에너지 → 소리, 운동', GREEN)
    for x in (194, 416):
        b += arrow(x + 1, 43, x + 31, 43, MUTED, 1.8, 9)
    return svg(642, 86, b)


# ── 1. 전류가 만드는 자기장 ───────────────────────────────
def _oersted(ox, on):
    """위에서 본 나침반과 그 위를 지나는 도선(남북 방향)"""
    cx, cy = ox + 110, 104
    b = panel(ox, 4, 220, 196)
    b += arrow(ox + 24, 66, ox + 24, 30, MUTED, 1.6, 7) + T(ox + 24, 80, '북', 10.5, MUTED, weight=700)
    # 나침반 (크게)
    r = 46
    b += circle(cx, cy, r, '#fff', INK, 1.3)
    for k in range(12):
        a = math.radians(k * 30)
        b += line(cx + (r - 5) * math.cos(a), cy + (r - 5) * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a), GRAY, 1)
    ang = math.radians(-90 - (62 if on else 0))      # 자침 N극이 가리키는 방향(화면 각도)
    ux, uy = math.cos(ang), math.sin(ang)
    px, py = -uy, ux
    tip, tail = (cx + ux * 38, cy + uy * 38), (cx - ux * 38, cy - uy * 38)
    s1, s2 = (cx + px * 6, cy + py * 6), (cx - px * 6, cy - py * 6)
    b += poly([tip, s1, s2], RED) + poly([tail, s1, s2], '#b8c0cc') + circle(cx, cy, 2, INK, 'none', 0)
    # 도선(나침반 위를 남북으로 지난다)
    b += f'<line x1="{cx}" y1="22" x2="{cx}" y2="186" stroke="#55595f" stroke-width="3" opacity="0.55"/>'
    if on:
        b += cur(cx + 16, 178, cx + 16, 140) + T(cx + 26, 168, '전류', 10.5, CUR_TEXT, 'start', 700)
        b += arc_arrow(cx, cy, 58, -100, -142, RED, 1.8, 8)
    return b


def fig_oersted():
    b = _oersted(4, False) + _oersted(240, True)
    b += T(114, 222, '(가) 전류가 흐르지 않을 때', 11.5, INK, weight=700)
    b += T(350, 222, '(나) 북쪽으로 전류가 흐를 때', 11.5, INK, weight=700)
    b += T(126, 40, '도선', 10.5, MUTED, 'start', 700) + T(362, 40, '도선', 10.5, MUTED, 'start', 700)
    return svg(464, 230, b)


def _plate_wire(cx, cy, up=True):
    """수평한 판을 수직으로 뚫고 지나는 도선과 판 위의 자기력선(비스듬히 본 모습)"""
    b = line(cx, cy + 20, cx, cy + 70, '#55595f', 3)                       # 판 아래 도선
    b += poly([(cx - 104, cy + 30), (cx + 64, cy + 30), (cx + 104, cy - 30), (cx - 64, cy - 30)], '#eef1f6', '#9aa7c2', 1.2)
    for rx in (20, 40, 66):
        b += ell_arrow(cx, cy, rx, rx * 0.34, MAG, 1.4, ccw_front_right=up)
    b += line(cx, cy - 96, cx, cy, '#55595f', 3)                            # 판 위 도선
    if up:
        b += cur(cx + 12, cy - 40, cx + 12, cy - 86)
    else:
        b += cur(cx + 12, cy - 86, cx + 12, cy - 40)
    return b


def _circles(cx, cy, out, comp=True):
    """위에서 본 직선 도선 둘레의 자기력선. out=True면 전류가 종이면에서 나온다(⊙)."""
    b = ''
    for r in (17, 30, 50, 80):
        b += circle(cx, cy, r, 'none', MAG, 1.3)
        for a in (45, 225) if r < 60 else (135, 315):
            ax, ay = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
            ux, uy = -math.sin(math.radians(a)), math.cos(math.radians(a))   # 시계 방향 접선(화면)
            if out:
                ux, uy = -ux, -uy
            b += mhead(ax + ux * 3.5, ay + uy * 3.5, ux, uy, 7)
    b += (out_dot if out else in_cross)(cx, cy, 8)
    if comp:
        for a in (0, 90, 180, 270):
            ax, ay = cx + 40 * math.cos(math.radians(a)), cy + 40 * math.sin(math.radians(a))
            ux, uy = -math.sin(math.radians(a)), math.cos(math.radians(a))
            if out:
                ux, uy = -ux, -uy
            b += compass(ax, ay, ux, uy, 8)
    return b


def fig_straight():
    b = panel(4, 4, 246, 214) + panel(258, 4, 186, 214) + panel(452, 4, 184, 214)
    b += _plate_wire(126, 118, True)
    b += T(150, 40, '전류', 10.5, CUR_TEXT, 'start', 700)
    b += T(196, 150, '자기력선', 10.5, MAG_TEXT, 'middle', 700)
    b += T(126, 208, '(가) 비스듬히 위에서 본 모습', 11.5, INK, weight=700)
    clip = lambda ox: f'<clipPath id="u25sc{ox}"><rect x="{ox + 2}" y="6" width="182" height="176"/></clipPath>'
    for ox, out, cap in ((258, True, '(나) 위에서 본 모습'), (452, False, '(다) 전류의 방향이 반대일 때')):
        b += clip(ox) + f'<g clip-path="url(#u25sc{ox})">{_circles(ox + 93, 96, out)}</g>'
        b += T(ox + 93, 208, cap, 11.5, INK, weight=700)
    return svg(640, 222, b)


def _fist(cx, cy, w, h, vertical=False):
    """주먹(네 손가락이 보이는 쪽). vertical=True면 손가락이 세로로 놓인다."""
    b = rect(cx - w / 2, cy - h / 2, w, h, SKIN, SKIN_LINE, 9, 1.3)
    for k in range(1, 4):
        if vertical:
            x = cx - w / 2 + w * k / 4
            b += line(x, cy - h / 2 + 4, x, cy + h / 2 - 3, SKIN_LINE, 1)
        else:
            y = cy - h / 2 + h * k / 4
            b += line(cx - w / 2 + 4, y, cx + w / 2 - 3, y, SKIN_LINE, 1)
    return b


def _loop(x, cy, ry, rx=9, front=True):
    """옆에서 본 코일의 고리 하나. 앞쪽 반은 진하게, 뒤쪽 반은 연하게"""
    back = (f'<path d="M{x},{cy - ry} A{rx},{ry} 0 0 0 {x},{cy + ry}" fill="none" stroke="#d9b48f" stroke-width="1.3"/>')
    fr = (f'<path d="M{x},{cy - ry} A{rx},{ry} 0 0 1 {x},{cy + ry}" fill="none" stroke="{COPPER}" stroke-width="2.2"/>')
    return back + (fr if front else '')


def fig_grip():
    b = panel(4, 4, 310, 200) + panel(326, 4, 310, 200)
    # (가) 직선 도선: 엄지 = 전류, 감아쥔 네 손가락 = 자기장
    cx, cy = 120, 112
    b += line(cx, 22, cx, 182, '#55595f', 3)
    b += (f'<path d="M{cx - 40},{cy} A40,11 0 0 1 {cx + 40},{cy}" fill="none" stroke="{MAG}" stroke-width="1.8"/>')
    b += _fist(cx, cy + 2, 44, 46)
    b += rect(cx - 7, cy - 58, 14, 40, SKIN, SKIN_LINE, 7, 1.3)          # 엄지(도선을 따라 위로)
    b += (f'<path d="M{cx - 40},{cy} A40,11 0 0 0 {cx + 40},{cy}" fill="none" stroke="{MAG}" stroke-width="1.8"/>')
    b += mhead(cx + 8, cy + 11, 1, 0, 9)
    b += cur(cx + 20, cy - 30, cx + 20, cy - 76)
    b += T(cx + 30, cy - 60, '엄지:', 11, CUR_TEXT, 'start', 700) + T(cx + 30, cy - 46, '전류의 방향', 11, CUR_TEXT, 'start', 700)
    b += T(cx + 46, cy + 22, '감아쥔 네 손가락:', 11, MAG_TEXT, 'start', 700)
    b += T(cx + 46, cy + 36, '자기장의 방향', 11, MAG_TEXT, 'start', 700)
    b += T(159, 198, '(가) 직선 도선', 11.5, INK, weight=700)
    # (나) 코일: 감아쥔 네 손가락 = 전류, 엄지 = 코일 안 자기장(N극 쪽)
    ox, cy2 = 326, 96
    xs = [ox + 36 + k * 24 for k in range(8)]
    for k, x in enumerate(xs):
        b += _loop(x, cy2, 36)
    b += cur(xs[1] + 12, cy2 - 14, xs[1] + 12, cy2 + 18) + cur(xs[6] + 12, cy2 - 14, xs[6] + 12, cy2 + 18)
    b += _fist(ox + 128, cy2 + 2, 52, 40, vertical=True)
    b += rect(ox + 150, cy2 - 7, 46, 14, SKIN, SKIN_LINE, 7, 1.3)        # 엄지(오른쪽)
    b += arrow(ox + 236, cy2, ox + 290, cy2, MAG, 2.4, 10) + T(ox + 262, cy2 - 12, 'N극 쪽', 11, RED, weight=700)
    b += T(ox + 24, cy2 + 62, '감아쥔 네 손가락: 전류의 방향', 11, CUR_TEXT, 'start', 700)
    b += T(ox + 24, cy2 + 78, '엄지: 코일 안 자기장의 방향', 11, MAG_TEXT, 'start', 700)
    b += T(ox + 155, 198, '(나) 코일', 11.5, INK, weight=700)
    return svg(640, 208, b)


def _cross_lines(wires, starts, box, both=True, at=(0.25, 0.75)):
    fn = lambda x, y: wfield(wires, x, y)
    stops = [(wx, wy) for wx, wy, _ in wires]
    lines = []
    for sx, sy in starts:
        pts = trace(fn, sx, sy, box, 1.0, 3000, stops, 4)
        if pts[-1] != (sx, sy) and both:          # 닫히지 않았으면 반대쪽으로도 따라간다
            back = trace(fn, sx, sy, box, 1.0, 3000, stops, 4, sgn=-1)
            pts = back[::-1] + pts[1:]
        lines.append(pts)
    return flines(lines, box, 1.3, at)


def fig_loop_coil():
    b = panel(4, 4, 256, 214) + panel(268, 4, 368, 214)
    # (가) 원형 도선의 단면
    cx, cy, a = 132, 102, 40
    wires = [(cx, cy - a, 1), (cx, cy + a, -1)]
    box = (6, 6, 258, 186)
    b += _cross_lines(wires, [(cx, cy + t * a) for t in (-0.84, -0.6, -0.3, 0.0, 0.3, 0.6, 0.84)], box)
    b += (f'<path d="M{cx},{cy - a} A13,{a} 0 0 0 {cx},{cy + a}" fill="none" stroke="#d9b48f" stroke-width="1.4"/>'
          f'<path d="M{cx},{cy - a} A13,{a} 0 0 1 {cx},{cy + a}" fill="none" stroke="{COPPER}" stroke-width="2.4"/>')
    b += cur(cx + 13, cy - 12, cx + 13, cy + 14)
    b += out_dot(cx, cy - a, 7) + in_cross(cx, cy + a, 7)
    b += T(132, 208, '(가) 원형 도선', 11.5, INK, weight=700)
    # (나) 코일(솔레노이드): 바깥 자기장은 양 끝면에 자극이 고르게 퍼져 있는 것으로 보고 따라 그리고,
    #     안쪽은 S극 쪽 끝에서 N극 쪽 끝으로 곧게 이어지는 평행선으로 그린다.
    ox = 268
    n, d, a2, cy2 = 7, 13, 24, 96
    x0 = ox + 184 - (n - 1) * d / 2
    xs = [x0 + k * d for k in range(n)]
    xS, xN = x0 - 2, xs[-1] + 2
    m = 15
    poles = ([(xN, cy2 + a2 * (-0.9 + 1.8 * k / (m - 1)), 1 / m) for k in range(m)]
             + [(xS, cy2 + a2 * (-0.9 + 1.8 * k / (m - 1)), -1 / m) for k in range(m)])
    box2 = (ox + 2, 6, ox + 366, 186)
    outs, ins = [], []
    ext = (box2[0] - 300, box2[1] - 300, box2[2] + 300, box2[3] + 300)
    sinks = [(px, py) for px, py, q in poles if q < 0]
    for h in (-0.76, -0.46, -0.15, 0.15, 0.46, 0.76):
        y = cy2 + h * a2
        pts = _trace(poles, xN + 3, y, 1, 2.5, ext)
        if min(math.dist(pts[-1], q) for q in sinks) < 4:       # S극 쪽 끝으로 돌아왔다
            outs.append([(xN, y)] + pts + [(xS, y)])
        else:                                                   # 멀리 나갔다: 들어오는 쪽도 따로 그린다
            outs.append([(xN, y)] + pts)
            back = _trace(poles, xS - 3, y, -1, 2.5, ext)
            outs.append(back[::-1] + [(xS, y)])
        ins.append([(xS, y), (xN, y)])
    b += flines(outs, box2, 1.3, (0.5,))
    b += flines(ins, box2, 1.3, (0.55,))
    for x in xs:
        b += out_dot(x, cy2 - a2, 5.2) + in_cross(x, cy2 + a2, 5.2)
    b += T(xS - 4, cy2 - a2 - 12, 'S', 15, BLUE, weight=700, halo=True) + T(xN + 4, cy2 - a2 - 12, 'N', 15, RED, weight=700, halo=True)
    b += T(ox + 184, 208, '(나) 코일(솔레노이드)', 11.5, INK, weight=700)
    return svg(640, 222, b)


# ── 2. 자기장 속에서 전류가 받는 힘 ─────────────────────
def _poles_h(x, y, w, h, gap):
    """위에 N극, 아래에 S극이 마주 보는 자석(앞에서 본 모습). (x, y) = N극 왼쪽 위"""
    b = rect(x, y, w, h, N_FILL, INK, 2, 1.3) + T(x + w / 2, y + h / 2 + 5, 'N', 13, '#fff', weight=700)
    b += rect(x, y + h + gap, w, h, S_FILL, INK, 2, 1.3) + T(x + w / 2, y + h + gap + h / 2 + 5, 'S', 13, '#fff', weight=700)
    return b


def fig_swing():
    b = panel(4, 4, 330, 254) + panel(342, 4, 294, 254)
    # (가) 앞에서 본 장치: 전기가 통하는 두 받침대에 도선 그네를 걸었다.
    for x, arm in ((52, 100), (288, 240)):
        b += rect(x - 14, 196, 28, 8, '#9aa3b2', INK, 2, 1)                         # 받침
        b += wire((x, 196), (x, 40), (arm, 40), w=3, color='#7d8798')
        b += circle(arm, 44, 4.5, '#fff', INK, 1.3)                                  # 고리
    b += rect(132, 76, 76, 118, '#c9ced8', '#9aa3b2', 3, 1)                          # 자석의 뒤쪽 연결부
    b += _poles_h(126, 86, 88, 30, 52)
    for x in (148, 192):
        b += arrow(x, 120, x, 160, MAG, 1.6, 7)
    b += wire((100, 48), (100, 145), (240, 145), (240, 48), w=2.4, color='#55595f')  # 도선 그네
    b += cur(106, 74, 106, 108) + cur(140, 137, 200, 137) + cur(234, 108, 234, 74)
    b += wire((52, 204), (52, 222), (150, 222)) + wire((190, 222), (288, 222), (288, 204))
    b += battery_h(170, 222, True) + line(150, 222, 166, 222) + line(174, 222, 190, 222)
    b += T(158, 214, '+', 11, INK, weight=700) + T(184, 214, '−', 11, INK, weight=700)
    b += T(250, 178, '도선 그네', 10.5, MUTED, 'start', 700)
    # (나) 오른쪽 옆에서 본 모습
    px, py = 488, 40
    ang = math.radians(16)
    L = 104
    wx, wy = px + L * math.sin(ang), py + L * math.cos(ang)
    b += _poles_h(px - 34, py + L - 52, 68, 30, 52)
    for x in (px - 18, px + 18):
        b += arrow(x, py + L - 18, x, py + L + 22, MAG, 1.6, 7)
    b += line(px, py, px, py + L, '#9aa3b2', 1.6, '4 3')
    b += line(px, py, wx, wy, '#55595f', 2.4) + circle(px, py, 4.5, '#fff', INK, 1.3)
    b += out_dot(wx, wy, 7)
    b += arrow(wx + 12, wy, wx + 58, wy, RED, 2.8) + T(wx + 36, wy - 10, '힘', 11, RED, weight=700)
    b += T(px + 12, py - 8, '고리', 10.5, MUTED, 'start', 700)
    b += T(px + 76, py + 44, '처음 위치', 10, MUTED, 'start') + line(px + 74, py + 40, px + 4, py + 56, '#b8c0cc', 1)
    return svg(640, 262, b + T(169, 250, '(가) 앞에서 본 장치', 11.5, INK, weight=700)
               + T(489, 250, '(나) 오른쪽 옆에서 본 모습', 11.5, INK, weight=700))


def fig_hand_force():
    b = panel(4, 4, 300, 176)
    ox, oy = 40, 40
    # 오른손 손등(손가락 = 오른쪽, 엄지 = 위쪽, 손바닥은 종이면 안쪽을 향한다)
    b += rect(ox - 14, oy + 52, 40, 46, '#c9d3e6', '#8796b0', 3, 1.2)               # 소매
    b += rect(ox + 70, oy + 47, 70, 13, SKIN, SKIN_LINE, 6.5, 1.2)                     # 검지
    b += rect(ox + 70, oy + 61, 78, 13, SKIN, SKIN_LINE, 6.5, 1.2)                     # 중지
    b += rect(ox + 70, oy + 75, 72, 13, SKIN, SKIN_LINE, 6.5, 1.2)                     # 약지
    b += rect(ox + 70, oy + 89, 60, 12, SKIN, SKIN_LINE, 6, 1.2)                       # 새끼
    b += rect(ox + 22, oy + 46, 60, 56, SKIN, SKIN_LINE, 12, 1.3)                      # 손등
    b += rect(ox + 30, oy - 8, 15, 64, SKIN, SKIN_LINE, 7.5, 1.3)                      # 엄지
    b += cur(ox + 56, oy + 28, ox + 56, oy - 22) + T(ox + 66, oy - 10, '엄지: 전류', 11, CUR_TEXT, 'start', 700)
    b += arrow(ox + 160, oy + 68, ox + 214, oy + 68, MAG, 2.4, 10)
    b += T(ox + 166, oy + 52, '네 손가락:', 11, MAG_TEXT, 'start', 700) + T(ox + 166, oy + 90, '자기장', 11, MAG_TEXT, 'start', 700)
    b += in_cross(ox + 52, oy + 76, 9, RED)
    b += T(ox + 2, oy + 124, '손바닥이 향하는 쪽: 힘', 11, RED, 'start', 700)
    b += T(ox + 2, oy + 138, '(여기서는 종이면으로 들어가는 쪽 ⊗)', 10, MUTED, 'start')
    return svg(308, 184, b)


def fig_combined():
    b = ''
    cyc = 96
    titles = ['(가) 자석의 자기장', '(나) 전류의 자기장', '(다) 합쳐진 자기장']
    for k in range(3):
        ox = 4 + k * 212
        b += panel(ox, 4, 204, 214)
        cx = ox + 102
        box = (ox + 2, 6, ox + 202, 184)
        if k == 0:
            for y in range(26, 180, 22):
                b += line(ox + 8, y, ox + 196, y, MAG, 1.3) + mhead(cx + 4, y, 1, 0, 7)
        elif k == 1:
            for r in (16, 30, 48, 70):
                b += circle(cx, cyc, r, 'none', MAG, 1.3)
                b += mhead(cx + 3, cyc - r, 1, 0, 7) + mhead(cx - 3, cyc + r, -1, 0, 7)
            b += in_cross(cx, cyc, 8)
        else:
            wires = [(cx, cyc, -700.0)]
            fn = lambda x, y, w=wires: wfield(w, x, y, (30.0, 0.0))
            lines = [trace(fn, ox + 4, y, box, 1.0, 900, close=False) for y in range(16, 186, 11)]
            b += flines(lines, box, 1.3, (0.78,))
            b += in_cross(cx, cyc, 8)
            b += arrow(cx, cyc + 14, cx, cyc + 62, RED, 2.8) + T(cx + 10, cyc + 52, '힘', 11, RED, 'start', 700)
            b += T(ox + 196, 22, '촘촘하다', 10.5, MAG_TEXT, 'end', 700, True) + T(ox + 196, 178, '성기다', 10.5, MAG_TEXT, 'end', 700, True)
        b += T(cx, 208, titles[k], 11.5, INK, weight=700)
    return svg(640, 222, b)


# ── 3. 스피커 ─────────────────────────────────────────────
PAPER = '#efe6d8'


def _speaker(ox, oy, labels=True, force=True, current_in_top=True, scale_sound=True):
    """스피커 단면(오른쪽으로 소리가 나간다). (ox, oy) = 뒤판 왼쪽 위 모서리.
    자석: 가운데 기둥 = N극, 바깥 고리 = S극. 코일은 그 사이 틈에 있고 진동판에 붙어 있다."""
    b = ''
    cy = oy + 80
    b += rect(ox, oy, 16, 160, IRON, INK, 2, 1.2)                                       # 뒤판(철)
    b += rect(ox + 16, oy, 58, 36, S_FILL, INK, 2, 1.2) + T(ox + 45, oy + 23, 'S', 12, '#fff', weight=700)
    b += rect(ox + 16, oy + 124, 58, 36, S_FILL, INK, 2, 1.2) + T(ox + 45, oy + 147, 'S', 12, '#fff', weight=700)
    b += rect(ox + 16, oy + 60, 58, 40, N_FILL, INK, 2, 1.2) + T(ox + 40, cy + 5, 'N', 12, '#fff', weight=700)
    for x in (ox + 26, ox + 40):                                                         # 틈의 자기장: N → S
        b += arrow(x, oy + 59, x, oy + 37, MAG, 1.5, 6) + arrow(x, oy + 101, x, oy + 123, MAG, 1.5, 6)
    # 진동판(종이)과 코일을 감은 원통
    ax = ox + 112
    b += poly([(ax, oy + 48), (ax + 86, oy - 14), (ax + 86, oy + 174), (ax, oy + 112)], PAPER, INK, 1.3)
    b += f'<path d="M{ax},{oy + 48} Q{ax + 16},{cy} {ax},{oy + 112}" fill="#e2d6c3" stroke="{INK}" stroke-width="1.2"/>'
    b += line(ox + 50, oy + 48, ax, oy + 48, '#55595f', 1.6) + line(ox + 50, oy + 112, ax, oy + 112, '#55595f', 1.6)
    top, bot = (in_cross, out_dot) if current_in_top else (out_dot, in_cross)
    for x in (ox + 56, ox + 67):
        b += top(x, oy + 48, 4.8) + bot(x, oy + 112, 4.8)
    if force:
        for y in (oy + 48, oy + 112):
            b += (arrow(ox + 76, y - 9, ox + 108, y - 9, RED, 2.4, 9) if current_in_top
                  else arrow(ox + 108, y - 9, ox + 76, y - 9, RED, 2.4, 9))
    if labels:
        b += T(ax + 92, oy - 6, '진동판', 10.5, INK, 'start', 700)
    return b


def fig_speaker():
    b = panel(4, 4, 404, 250) + panel(416, 4, 220, 250)
    ox, oy = 34, 40
    b += _speaker(ox, oy)
    b += T(ox + 30, oy - 10, '영구 자석', 10.5, INK, weight=700)
    b += T(ox + 92, oy + 30, '힘', 11, RED, 'middle', 700)
    b += T(ox + 61, oy + 192, '코일(틈 속)', 10.5, CUR_TEXT, weight=700) + line(ox + 61, oy + 180, ox + 61, oy + 120, '#d9a77a', 1)
    for r in (22, 36, 50):                                                                 # 소리
        b += f'<path d="M{ox + 228 + r * 0.25},{oy + 80 - r} A{r},{r} 0 0 1 {ox + 228 + r * 0.25},{oy + 80 + r}" fill="none" stroke="{GRAY}" stroke-width="1.6"/>'
    b += T(ox + 298, oy + 84, '소리', 11, MUTED, 'start', 700)
    b += wire((ox + 98, oy + 112), (ox + 98, oy + 190), (ox + 150, oy + 190), color=CUR)
    b += wire((ox + 104, oy + 112), (ox + 104, oy + 184), (ox + 150, oy + 184), color=CUR)
    b += T(ox + 156, oy + 191, '전기 신호', 10.5, CUR_TEXT, 'start', 700)
    b += T(206, 248, '(가) 스피커의 단면', 11.5, INK, weight=700)
    # (나) 전류와 진동판의 움직임
    gx, gy = 438, 40
    b += T(gx, gy, '코일에 흐르는 전류', 10.5, CUR_TEXT, 'start', 700)
    b += _wave(gx, gy + 40, 160, 22, 80)
    b += T(gx + 164, gy + 44, '시간', 10, MUTED, 'start')
    gy2 = gy + 104
    b += T(gx, gy2, '진동판의 위치(앞쪽이 +)', 10.5, INK, 'start', 700)
    b += _wave(gx, gy2 + 40, 160, 22, 80, INK)
    b += T(gx + 164, gy2 + 44, '시간', 10, MUTED, 'start')
    b += T(526, 248, '(나) 전류와 진동판의 움직임', 11.5, INK, weight=700)
    return svg(640, 258, b)


def _wave(x, y, w, amp, period, color=CUR):
    pts = ' '.join(f'{x + t:.1f},{y - amp * math.sin(2 * math.pi * t / period):.1f}' for t in range(0, int(w) + 1, 2))
    return (line(x, y, x + w, y, GRAY, 1) + line(x, y - 30, x, y + 30, GRAY, 1)
            + f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="2"/>')


def fig_signal():
    b = ''
    rows = [('(가) 기준', 12, 60, '보통 크기, 보통 높이의 소리'),
            ('(나) 전류의 세기가 크다', 24, 60, '진폭이 커서 큰 소리'),
            ('(다) 전류가 빨리 바뀐다', 12, 30, '진동수가 커서 높은 소리')]
    for k, (cap, amp, per, sub_) in enumerate(rows):
        ox = 4 + k * 212
        b += panel(ox, 4, 204, 128)
        b += _wave(ox + 16, 56, 170, amp, per)
        b += T(ox + 102, 104, cap, 11, INK, weight=700) + T(ox + 102, 120, sub_, 10, MUTED)
    return svg(640, 136, b)


# ── 4. 전동기 ─────────────────────────────────────────────
def _P(X, Y, D, x0, y0):
    """비스듬히 본 그림의 좌표: X 오른쪽, Y 위쪽, D 종이면 안쪽(오른쪽 위로 그린다)"""
    return (x0 + X + 0.5 * D, y0 - Y - 0.4 * D)


def _box3(x1, x2, y1, y2, d1, d2, fill, x0, y0, side_fill):
    """직육면체: 앞면, 윗면, 오른쪽 면"""
    P = lambda X, Y, D: _P(X, Y, D, x0, y0)
    b = poly([P(x1, y2, d1), P(x2, y2, d1), P(x2, y2, d2), P(x1, y2, d2)], side_fill, INK, 1.1)   # 윗면
    b += poly([P(x2, y1, d1), P(x2, y1, d2), P(x2, y2, d2), P(x2, y2, d1)], side_fill, INK, 1.1)  # 오른쪽 면
    b += poly([P(x1, y1, d1), P(x2, y1, d1), P(x2, y2, d1), P(x1, y2, d1)], fill, INK, 1.2)       # 앞면
    return b


def _motor3d(x0, y0, forces=True, names=True, corners=False):
    """비스듬히 본 전동기(폭 약 420). 코일은 수평으로 놓여 있고 회전축은 앞뒤 방향이다.
    오른쪽 브러시가 (+)극에 이어져 있어 전류는 오른쪽 변에서 앞 → 뒤로 흐른다."""
    P = lambda X, Y, D: _P(X, Y, D, x0, y0)
    hw, hd = 56, 50
    FL, FR, BL, BR = P(-hw, 0, -hd), P(hw, 0, -hd), P(-hw, 0, hd), P(hw, 0, hd)
    # N극 자석(왼쪽)
    b = _box3(-150, -112, -46, 46, -46, 46, N_FILL, x0, y0, '#f0aaa4')
    nx, ny = P(-131, 0, -46)
    b += T(nx, ny + 5, 'N', 15, '#fff', weight=700)
    # 회전축
    b += line(*P(0, 0, hd + 30), *P(0, 0, -hd - 24), '#9aa3b2', 3)
    # 코일: 뒤쪽 변, 왼쪽 변, 오른쪽 변, 앞쪽은 정류자로 이어진다
    b += line(*BL, *BR, COPPER, 3) + line(*FL, *BL, COPPER, 3) + line(*FR, *BR, COPPER, 3)
    b += wire(FL, P(-9, 0, -hd), P(-6, 0, -hd - 20), w=2.4, color=COPPER)
    b += wire(FR, P(9, 0, -hd), P(6, 0, -hd - 20), w=2.4, color=COPPER)

    def seg(A, B_, t1, t2):
        return (A[0] + (B_[0] - A[0]) * t1, A[1] + (B_[1] - A[1]) * t1,
                A[0] + (B_[0] - A[0]) * t2, A[1] + (B_[1] - A[1]) * t2)
    # 전류: 오른쪽 변은 앞 → 뒤, 뒤쪽 변은 오른쪽 → 왼쪽, 왼쪽 변은 뒤 → 앞
    tl = (0.3, 0.58) if corners else (0.6, 0.88)
    b += cur(*seg(FR, BR, 0.12, 0.4)) + cur(*seg(BR, BL, 0.2, 0.42)) + cur(*seg(BL, FL, *tl))
    if forces:  # 왼쪽 변은 위로, 오른쪽 변은 아래로
        lx, ly = P(-hw, 0, -hd * 0.45)
        rx_, ry_ = P(hw, 0, hd * 0.3)
        b += arrow(lx, ly - 5, lx, ly - 54, RED, 2.8) + T(lx - 8, ly - 44, '힘', 11, RED, 'end', 700)
        b += arrow(rx_, ry_ + 5, rx_, ry_ + 54, RED, 2.8) + T(rx_ + 8, ry_ + 50, '힘', 11, RED, 'start', 700)
    # S극 자석(오른쪽)
    b += _box3(112, 150, -46, 46, -46, 46, S_FILL, x0, y0, '#a9bde6')
    sx, sy = P(131, 0, -46)
    b += T(sx, sy + 5, 'S', 15, '#fff', weight=700)
    # 정류자와 브러시(앞쪽)
    cx_, cy_ = P(0, 0, -hd - 24)
    r = 10
    b += circle(cx_, cy_, r, '#d9a066', INK, 1.2) + line(cx_, cy_ - r - 1, cx_, cy_ + r + 1, '#fff', 3)
    b += rect(cx_ - r - 11, cy_ - 5, 11, 10, '#4a4f57', INK, 1, 1) + rect(cx_ + r, cy_ - 5, 11, 10, '#4a4f57', INK, 1, 1)
    yb = cy_ + 64
    b += wire((cx_ - r - 11, cy_), (cx_ - 44, cy_), (cx_ - 44, yb), (cx_ - 4, yb))
    b += wire((cx_ + r + 11, cy_), (cx_ + 44, cy_), (cx_ + 44, yb), (cx_ + 4, yb))
    b += battery_h(cx_, yb, False) + T(cx_ - 14, yb - 13, '−', 11, INK, weight=700) + T(cx_ + 14, yb - 13, '+', 11, INK, weight=700)
    # 회전 방향: 앞에서 보아 시계 방향
    ax_, ay_ = P(0, 0, hd + 30)
    if forces:
        b += rot_arrow(ax_, ay_, 24, -170, -20) + T(ax_ + 30, ay_ - 16, '회전', 10.5, INK, 'start', 700)
    if names:
        b += line(cx_ - r - 8, cy_ + 5, cx_ - 58, cy_ + 44, '#9aa3b2', 1)
        b += T(cx_ - 61, cy_ + 50, '브러시', 10.5, MUTED, 'end', 700)
        b += T(cx_, cy_ + 28, '정류자', 10.5, '#9a5b1e', weight=700)
        mx, my = P(-hw * 0.45, 0, hd)
        b += T(mx, my - 8, '코일', 10.5, '#9a5b1e', weight=700)
        b += T(cx_, yb + 24, '전지', 10.5, MUTED, weight=700)
    if corners:  # 전류가 a → b → c → d 로 흐른다
        lab = lambda x, y, t: T(x, y, t, 14, INK, weight=700, halo=True)
        b += lab(FR[0] + 4, FR[1] + 16, 'a') + lab(BR[0] + 2, BR[1] - 9, 'b')
        b += lab(BL[0] - 4, BL[1] - 9, 'c') + lab(FL[0] + 13, FL[1] - 4, 'd')
    return b


def fig_motor():
    b = panel(4, 4, 422, 242) + _motor3d(215, 112)
    b += arrow(20, 24, 60, 24, MAG, 2, 8) + T(66, 28, '자기장', 10.5, MAG_TEXT, 'start', 700)
    return svg(430, 250, b)


def arc_seg(cx, cy, r, a0, a1, color, w):
    x0_, y0_ = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1_, y1_ = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    large = 1 if (a1 - a0) % 360 > 180 else 0
    return f'<path d="M{x0_:.1f},{y0_:.1f} A{r},{r} 0 {large} 1 {x1_:.1f},{y1_:.1f}" fill="none" stroke="{color}" stroke-width="{w}"/>'


def _end_view(ox, alpha, state, cap, names=('P', 'Q'), forces=True, rot=True, h=214):
    """앞(정류자 쪽)에서 본 전동기. alpha = 변 P의 화면 각도(도), state = 'on' 또는 'gap'.
    오른쪽 브러시가 (+)극이므로, 전류가 흐를 때 오른쪽에 있는 변에서는 전류가 종이면으로 들어간다."""
    cx, cy, R = ox + 102, 98, 44
    b = panel(ox, 4, 204, h)
    b += rect(cx - 96, cy - 46, 22, 92, N_FILL, INK, 2, 1.2) + T(cx - 85, cy + 5, 'N', 12, '#fff', weight=700)
    b += rect(cx + 74, cy - 46, 22, 92, S_FILL, INK, 2, 1.2) + T(cx + 85, cy + 5, 'S', 12, '#fff', weight=700)
    for y in (cy - 34, cy + 34):
        b += line(cx - 72, y, cx + 72, y, MAG, 1.1) + mhead(cx + 40, y, 1, 0, 6)
    a = math.radians(alpha)
    Px, Py = cx + R * math.cos(a), cy + R * math.sin(a)
    Qx, Qy = cx - R * math.cos(a), cy - R * math.sin(a)
    b += line(Px, Py, Qx, Qy, COPPER, 2.4)
    # 정류자: 변 P에 이어진 반쪽은 P 쪽에 있다
    r = 11
    for base in (alpha, alpha + 180):
        b += arc_seg(cx, cy, r, base - 72, base + 72, '#c47a33', 4)
    b += rect(cx - r - 9, cy - 4, 7, 8, '#4a4f57', 'none', 1, 0) + rect(cx + r + 2, cy - 4, 7, 8, '#4a4f57', 'none', 1, 0)
    if state == 'on':
        left_is_P = math.cos(a) < 0
        lx, ly, rx_, ry_ = (Px, Py, Qx, Qy) if left_is_P else (Qx, Qy, Px, Py)
        b += out_dot(lx, ly, 8) + in_cross(rx_, ry_, 8)
        if forces:
            b += arrow(lx, ly - 12, lx, ly - 46, RED, 2.6) + arrow(rx_, ry_ + 12, rx_, ry_ + 46, RED, 2.6)
    else:
        b += circle(Px, Py, 8, '#fff', CUR, 1.6) + circle(Qx, Qy, 8, '#fff', CUR, 1.6)
        b += T(cx, cy + 96, '전류가 흐르지 않는다', 10, MUTED, weight=700)
    lab = lambda x, y, t: T(x, y, t, 11.5, INK, weight=700, halo=True)
    off = 18
    lift = lambda ang: 4 + (-6 if abs(math.sin(ang)) < 0.5 else 0)
    b += lab(Px + off * math.cos(a), Py + off * math.sin(a) + lift(a), names[0])
    b += lab(Qx - off * math.cos(a), Qy - off * math.sin(a) + lift(a), names[1])
    if rot:
        b += rot_arrow(cx, cy, 64, -150, -100)
    if cap:
        b += T(cx, 208, cap, 11, INK, weight=700)
    return b


def fig_motor_turn():
    b = _end_view(4, 180, 'on', '(가) 시계 방향으로 돌기 시작')
    b += _end_view(216, 270, 'gap', '(나) 4분의 1 바퀴 돌았을 때')
    b += _end_view(428, 360, 'on', '(다) 반 바퀴 돌았을 때')
    return svg(640, 222, b)


# ── 에너지 전환 ───────────────────────────────────────────

E_FILL, E_LINE, E_TEXT = '#bfe6e2', TEAL, '#0e5f5a'     # 전기 에너지
U_FILL, U_LINE, U_TEXT = '#cfdcf7', BLUE, '#2b4f86'     # 쓸모 있는 에너지(소리, 운동)


def _flow(ox, name, out_label, out_w, heat_w, note):
    cx, cy = ox + 156, 66
    b = panel(ox, 4, 312, 196)
    b += block_arrow(ox + 14, cy, cx - 42, cy, 36, E_FILL, E_LINE)
    b += T(ox + 14, cy - 26, '전기 에너지', 11, E_TEXT, 'start', 700)
    b += block_arrow(cx + 42, cy, ox + 300, cy, out_w, U_FILL, U_LINE)
    b += T(ox + 300, cy - max(out_w * 0.75, out_w / 2 + 5) - 8, out_label, 11, U_TEXT, 'end', 700)
    b += block_arrow(cx, cy + 28, cx, cy + 84, heat_w, FLOW, FLOW_LINE)
    b += T(cx + max(heat_w * 0.75, heat_w / 2 + 5) + 8, cy + 66, '열에너지', 11, FLOW_TEXT, 'start', 700)
    b += rect(cx - 42, cy - 28, 84, 56, '#e9edf3', INK, 6, 1.4) + T(cx, cy + 5, name, 12, INK, weight=700)
    b += T(ox + 156, cy + 112, note, 10, MUTED)
    return b


def fig_energy():
    b = _flow(4, '스피커', '소리 에너지', 4, 32, '전기 에너지의 대부분이 코일에서 열로 바뀐다.')
    b += T(160, 194, '(가) 스피커', 11.5, INK, weight=700)
    b += _flow(324, '전동기', '운동 에너지', 28, 8, '전기 에너지의 대부분이 운동 에너지로 바뀐다.')
    b += T(480, 194, '(나) 전동기', 11.5, INK, weight=700)
    return svg(640, 204, b)


# ── 탐구 활동 ─────────────────────────────────────────────
ENAMEL, BARE = '#9c4a1a', '#efb57a'


def fig_cup_speaker():
    b = panel(4, 4, 292, 206)
    ty, mx = 186, 86
    b += floor(14, 200, ty)
    # 코일의 뒤쪽 반
    ys = (149, 152.5, 156, 159.5)
    for y in ys:
        b += f'<path d="M{mx - 22},{y} A22,4 0 0 1 {mx + 22},{y}" fill="none" stroke="#d9b48f" stroke-width="1.3"/>'
    # 원통형 자석(위 N, 아래 S)
    b += rect(mx - 17, 146, 34, 20, N_FILL, INK, 0, 1.2) + rect(mx - 17, 166, 34, 20, S_FILL, INK, 0, 1.2)
    # 코일의 앞쪽 반
    for y in ys:
        b += f'<path d="M{mx - 22},{y} A22,4 0 0 0 {mx + 22},{y}" fill="none" stroke="{COPPER}" stroke-width="2"/>'
    # 종이컵: 바닥이 자석 위에 얹혀 있다
    b += poly([(mx - 26, 146), (mx + 26, 146), (mx + 40, 66), (mx - 40, 66)], PAPER, INK, 1.3)
    b += f'<ellipse cx="{mx}" cy="66" rx="40" ry="7" fill="#e2d6c3" stroke="{INK}" stroke-width="1.3"/>'
    for r in (14, 24, 34):
        b += arc_seg(mx, 50, r, -140, -40, GRAY, 1.6)
    # 코일 → 오디오 선 → 스마트폰
    b += wire((mx + 22, 154), (150, 154), w=1.8, color=COPPER) + wire((mx + 22, 158), (150, 158), w=1.8, color=COPPER)
    b += rect(150, 151, 12, 10, '#55595f', INK, 2, 1)
    b += f'<path d="M162,156 C190,156 200,176 226,176 L238,176 L238,168" fill="none" stroke="#55595f" stroke-width="3"/>'
    b += rect(214, 84, 48, 84, '#2f3440', INK, 7, 1.3) + rect(219, 92, 38, 64, '#dbe6fb', 'none', 3, 0)
    b += T(238, 132, '♪', 22, BLUE, weight=700)
    # 이름표
    b += T(mx - 46, 110, '종이컵', 10.5, INK, 'end', 700)
    b += line(mx - 24, 158, mx - 44, 150, '#9aa3b2', 1) + T(mx - 47, 150, '코일', 10.5, CUR_TEXT, 'end', 700)
    b += line(mx - 18, 176, mx - 44, 176, '#9aa3b2', 1) + T(mx - 47, 180, '자석', 10.5, INK, 'end', 700)
    b += T(156, 144, '오디오 선', 10, MUTED, 'start', 700)
    b += T(238, 78, '스마트폰', 10.5, INK, weight=700)
    return svg(300, 214, b)


def _wire_end(cx, cy, half):
    """돋보기로 본 에나멜선 끝. half=True면 피복을 한쪽(아래쪽) 면만 벗겼다."""
    b = circle(cx, cy, 19, '#fff', GRAY, 1.2)
    if half:
        b += rect(cx - 14, cy - 5, 28, 5, ENAMEL, 'none', 0, 0) + rect(cx - 14, cy, 28, 5, BARE, 'none', 0, 0)
    else:
        b += rect(cx - 14, cy - 5, 28, 10, BARE, 'none', 0, 0)
    return b + rect(cx - 14, cy - 5, 28, 10, 'none', INK, 0, 1)


def fig_clip_motor():
    b = panel(4, 4, 292, 220)
    cy, bx1, bx2, by = 98, 66, 232, 186
    # 건전지(가로로 눕힘, 오른쪽이 (+)극)
    b += line(14, by + 22, 286, by + 22, INK, 1.4)
    b += rect(bx1, by - 22, bx2 - bx1, 44, '#d8dde6', INK, 6, 1.3) + rect(bx2, by - 7, 7, 14, '#b8c0cc', INK, 2, 1.1)
    b += T(bx1 + 14, by + 5, '−', 13, INK, weight=700) + T(bx2 - 14, by + 5, '+', 13, INK, weight=700)
    b += T(150, by + 14, '건전지', 10.5, MUTED, weight=700)
    # 자석(건전지 위)
    b += rect(130, by - 36, 40, 7, N_FILL, INK, 0, 1.1) + rect(130, by - 29, 40, 7, S_FILL, INK, 0, 1.1)
    b += T(176, by - 27, '자석', 10.5, INK, 'start', 700)
    # 클립 받침대: 건전지의 두 극에 닿아 있다
    for x in (bx1 - 3, bx2 + 10):
        b += wire((x, by + 6), (x, cy + 7), w=2.4, color='#8a94a6') + circle(x, cy, 6, 'none', '#8a94a6', 2.4)
    # 코일(에나멜선을 여러 번 감음)과 축
    for d in (-2, 0, 2):
        b += circle(150 + d * 0.6, cy + d * 0.4, 30 + d, 'none', ENAMEL, 1.5)
    b += line(120, cy, bx1 - 14, cy, ENAMEL, 2.4) + line(180, cy, bx2 + 21, cy, ENAMEL, 2.4)
    b += line(bx1 - 14, cy, bx1 + 6, cy, BARE, 2.4)
    b += line(bx2, cy - 0.6, bx2 + 21, cy - 0.6, ENAMEL, 1.2) + line(bx2, cy + 0.6, bx2 + 21, cy + 0.6, BARE, 1.2)
    b += T(150, cy + 46, '에나멜선 코일', 10.5, '#9a5b1e', weight=700)
    # 돋보기로 본 축의 양 끝
    b += _wire_end(46, 44, False) + _wire_end(254, 44, True)
    b += line(52, 62, bx1 - 6, cy - 6, '#9aa3b2', 1) + line(248, 62, bx2 + 14, cy - 6, '#9aa3b2', 1)
    b += T(46, 18, '모두 벗김', 10.5, INK, weight=700) + T(254, 18, '한쪽 면만 벗김', 10.5, INK, weight=700)
    return svg(300, 228, b)


# ── 예제 그림 ─────────────────────────────────────────────
def helix(x0, cy, R, n, pitch, rx=9, tube=True, inner=''):
    """원통에 감은 코일을 옆에서 본 모습. 왼쪽 아래 끝에서 시작해 오른쪽 아래 끝에서 끝난다.
    전류가 왼쪽 끝으로 들어가면 앞쪽 가닥에서 아래로 흐르고, 코일 안의 자기장은 오른쪽을 향한다.
    inner = 코일 속에 있는 것(자석, 철심). 뒤쪽 가닥과 앞쪽 가닥 사이에 그린다.
    반환: (svg, 앞쪽 가닥 가운데 점 목록)"""
    t0, N = math.pi, 48 * n
    pts = []
    for i in range(N + 1):
        t = t0 + 2 * math.pi * n * i / N
        pts.append((x0 + pitch * (t - t0) / (2 * math.pi) + rx * math.sin(t), cy - R * math.cos(t), math.sin(t) > 1e-9))
    runs, run = [], [pts[0]]
    for q in pts[1:]:
        run.append(q)
        if q[2] != run[-2][2] and len(run) > 2:
            runs.append(run)
            run = [q]
    runs.append(run)
    pl = lambda r, c, w: wire(*[(x, y) for x, y, _ in r], w=w, color=c)
    b = ''.join(pl(r, '#d9b48f', 1.2) for r in runs if not r[len(r) // 2][2])
    if tube:
        xe = x0 + n * pitch
        b += (f'<path d="M{x0 - 8},{cy - R + 3} L{xe + 8},{cy - R + 3} A{rx + 2},{R - 3} 0 0 1 {xe + 8},{cy + R - 3} '
              f'L{x0 - 8},{cy + R - 3} A{rx + 2},{R - 3} 0 0 1 {x0 - 8},{cy - R + 3} Z" fill="#e9edf3" fill-opacity="0.82" '
              f'stroke="#b8c0cc" stroke-width="1"/>')
    b += inner
    b += ''.join(pl(r, COPPER, 2.2) for r in runs if r[len(r) // 2][2])
    mids = [(x0 + pitch * (k - 0.25) + rx, cy) for k in range(1, n + 1)]
    return b, mids


def fig_ex_wire():
    b = panel(4, 4, 232, 176)
    cx, cy = 104, 104
    b += circle(cx, cy, 10, '#c9ced8', '#55595f', 1.6) + T(cx, cy + 30, '도선', 10.5, MUTED, weight=700)
    b += compass(cx + 72, cy, 0, -1, 14) + T(cx + 72, cy + 30, 'P', 12, INK, weight=700)
    b += compass(cx, cy - 66, -1, 0, 14) + T(cx + 24, cy - 62, 'Q', 12, INK, 'start', 700)
    b += T(120, 172, '도선은 종이면에 수직으로 놓여 있다.', 10, MUTED)
    return svg(240, 184, b)


def fig_ex_coil():
    b = panel(4, 4, 312, 196)
    x0, cy, R, n, p = 50, 70, 32, 7, 22
    coil, _ = helix(x0, cy, R, n, p, rx=4)
    xe = x0 + n * p
    b += coil
    b += wire((x0, cy + R), (x0, 140), (128, 140), (128, 150)) + wire((xe, cy + R), (xe, 140), (184, 140), (184, 150))
    b += rect(110, 150, 92, 32, '#e9edf3', INK, 4, 1.3) + T(156, 171, '전원 장치', 10.5, INK, weight=700)
    b += circle(128, 150, 3, INK, 'none', 0) + circle(184, 150, 3, INK, 'none', 0)
    b += T(120, 146, 'a', 11.5, INK, 'end', 700) + T(192, 146, 'b', 11.5, INK, 'start', 700)
    b += compass(xe + 54, cy, 1, 0, 14) + T(xe + 54, cy + 30, '나침반', 10, MUTED, weight=700)
    return svg(320, 204, b)


def fig_ex_force():
    b = panel(4, 4, 252, 176)
    for i in range(6):
        for j in range(4):
            b += in_cross(32 + i * 40, 30 + j * 44, 4.5, MAG)
    b += line(40, 54, 140, 54, '#55595f', 2.6) + cur(64, 54, 112, 54) + T(30, 58, 'a', 12, INK, 'end', 700)
    b += line(206, 162, 206, 40, '#55595f', 2.6) + cur(206, 128, 206, 80) + T(218, 104, 'b', 12, INK, 'start', 700)
    b += line(40, 142, 160, 142, '#55595f', 2.6) + cur(132, 142, 76, 142) + T(30, 146, 'c', 12, INK, 'end', 700)
    return svg(260, 184, b)


def fig_ex_speaker():
    b = panel(4, 4, 256, 222)
    ox, oy = 24, 34
    b += _speaker(ox, oy, labels=True, force=False)
    b += T(ox + 61, oy + 186, '코일', 10.5, CUR_TEXT, weight=700) + line(ox + 61, oy + 174, ox + 61, oy + 120, '#d9a77a', 1)
    return svg(264, 230, b)


def fig_ex_motor():
    return svg(212, 162, _end_view(4, 180, 'on', '', names=('A', 'B'), forces=False, rot=False, h=150))


# ── 단원 마무리 문제 그림 ───────────────────────────────────
def fig_q_wires():
    b = ''
    for k, (cap, same) in enumerate((('(가)', True), ('(나)', False))):
        ox = 4 + k * 158
        b += panel(ox, 4, 150, 116)
        cy, X, Y = 54, ox + 30, ox + 120
        Pm = (X + Y) / 2
        b += out_dot(X, cy, 10) + (out_dot if same else in_cross)(Y, cy, 10)
        b += T(X, cy - 18, 'X', 12, INK, weight=700) + T(Y, cy - 18, 'Y', 12, INK, weight=700)
        b += circle(Pm, cy, 3, INK, 'none', 0) + T(Pm, cy - 10, 'P', 12, INK, weight=700)
        b += dim(X, Pm, cy + 30, 'd') + dim(Pm, Y, cy + 30, 'd')
        b += T(ox + 75, 112, cap, 11.5, INK, weight=700)
    return svg(312, 124, b)


def fig_q_coil():
    b = panel(4, 4, 312, 172)
    x0, cy, R, n, p = 60, 84, 30, 7, 22
    coil, _ = helix(x0, cy, R, n, p, rx=4)
    xe = x0 + n * p
    b += coil
    b += wire((x0, cy + R), (x0, 150), (x0 + 70, 150)) + wire((xe, cy + R), (xe, 150), (x0 + 84, 150))
    b += battery_h(x0 + 77, 150, True) + line(x0 + 70, 150, x0 + 73, 150) + line(x0 + 81, 150, x0 + 84, 150)
    b += T(x0 + 64, 142, '+', 11, INK, weight=700) + T(x0 + 92, 142, '−', 11, INK, weight=700)
    for (x, y, t) in ((x0 + n * p / 2, cy - R - 24, 'a'), (xe + 50, cy, 'b')):
        b += circle(x, y, 13, '#fff', INK, 1.1) + circle(x, y, 1.6, INK, 'none', 0)
        b += T(x + 20, y + 5, t, 12, INK, 'start', 700)
    return svg(320, 180, b)


def fig_q_swing():
    b = panel(4, 4, 232, 162)
    px, py, L = 112, 18, 92
    ang = math.radians(21)
    wx, wy = px + L * math.sin(ang), py + L * math.cos(ang)
    x, y, w, h, gap = px - 50, py + L - 44, 100, 24, 46
    b += rect(x, y, w, h, S_FILL, INK, 2, 1.3) + T(px, y + h / 2 + 5, 'S', 13, '#fff', weight=700)
    b += rect(x, y + h + gap, w, h, N_FILL, INK, 2, 1.3) + T(px, y + h + gap + h / 2 + 5, 'N', 13, '#fff', weight=700)
    for xx in (px - 30, px - 10, px + 10):
        b += arrow(xx, y + h + gap - 2, xx, y + h + 3, MAG, 1.3, 6)
    b += line(px, py, px, py + L, '#9aa3b2', 1.6, '4 3') + line(px, py, wx, wy, '#55595f', 2.4)
    b += circle(px, py, 4.5, '#fff', INK, 1.3)
    b += circle(wx, wy, 7, '#c9ced8', '#55595f', 1.6)
    b += arc_arrow(px, py, L + 14, 92, 71, INK, 1.6, 8)
    b += T(px - 12, py + 26, '처음 위치', 10, MUTED, 'end')
    return svg(240, 170, b)


def fig_q_motor():
    """전동기(꼭짓점 a, b, c, d). 여백을 잘라 0.85배로 줄여 그린다."""
    b = panel(32, 12, 366, 214) + _motor3d(215, 112, forces=False, names=False, corners=True)
    b += arrow(46, 30, 84, 30, MAG, 2, 8) + T(90, 35, '자기장', 12.5, MAG_TEXT, 'start', 700)
    k = 0.85
    return f'<svg width="{370 * k:.0f}" height="{218 * k:.0f}" viewBox="30 10 370 218" xmlns="http://www.w3.org/2000/svg">{b}</svg>'
