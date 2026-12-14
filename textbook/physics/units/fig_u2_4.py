"""Ⅱ-4 자성체와 그 활용: 그림

색 약속: 자기장(자기력선) = 보라(MAG), 자석의 N극 = 빨강, S극 = 파랑, 힘 = 빨강 화살표,
원자 자석과 자기 구역의 자기화 방향 = 검은 화살표, 전자 = 연한 파랑 원, 전류 = 주황
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import _trace, _efield, electron, panel
from units.fig_u2_2 import CUR, CUR_TEXT, battery_h, battery_v, cur, wire

MAG, MAG_TEXT = '#6a45b8', '#55379a'     # 자기장, 자기력선
N_FILL, S_FILL = '#e3736b', '#6f8fd3'    # 자석의 N극, S극
IRON = '#9aa3b2'                          # 철(강자성체)
CLIP = '#7d8798'


# ── 공용 도구 ─────────────────────────────────────────────
def bar_magnet(x, y, w, h, n_left=True, size=12, labels=True):
    """(x, y) = 왼쪽 위 모서리. n_left이면 왼쪽 절반이 N극"""
    lf, rf = (N_FILL, S_FILL) if n_left else (S_FILL, N_FILL)
    b = rect(x, y, w / 2, h, lf, 'none', 0, 0) + rect(x + w / 2, y, w / 2, h, rf, 'none', 0, 0)
    b += rect(x, y, w, h, 'none', INK, 2, 1.3)
    if labels:
        ln, rn = ('N', 'S') if n_left else ('S', 'N')
        b += T(x + w * 0.25, y + h / 2 + size * 0.36, ln, size, '#fff', weight=700)
        b += T(x + w * 0.75, y + h / 2 + size * 0.36, rn, size, '#fff', weight=700)
    return b


def v_magnet(x, y, w, h, n_top=True, size=11, labels=True):
    """세로로 세운 막대자석. (x, y) = 왼쪽 위 모서리"""
    tf, bf = (N_FILL, S_FILL) if n_top else (S_FILL, N_FILL)
    b = rect(x, y, w, h / 2, tf, 'none', 0, 0) + rect(x, y + h / 2, w, h / 2, bf, 'none', 0, 0)
    b += rect(x, y, w, h, 'none', INK, 2, 1.3)
    if labels:
        tn, bn = ('N', 'S') if n_top else ('S', 'N')
        b += T(x + w / 2, y + h * 0.25 + size * 0.36, tn, size, '#fff', weight=700)
        b += T(x + w / 2, y + h * 0.75 + size * 0.36, bn, size, '#fff', weight=700)
    return b


def compass(x, y, ux, uy, r=9):
    """나침반. 빨간 쪽이 자침의 N극이고 (ux, uy) 방향을 가리킨다."""
    L = math.hypot(ux, uy) or 1
    ux, uy = ux / L, uy / L
    px, py = -uy, ux
    w = 2.7
    tip, tail = (x + ux * (r - 2), y + uy * (r - 2)), (x - ux * (r - 2), y - uy * (r - 2))
    side1, side2 = (x + px * w, y + py * w), (x - px * w, y - py * w)
    return (circle(x, y, r, '#fff', INK, 1.1) + poly([tip, side1, side2], RED)
            + poly([tail, side1, side2], '#b8c0cc') + circle(x, y, 1.2, INK, 'none', 0))


def mhead(x, y, ux, uy, size=7, color=MAG):
    px, py = -uy, ux
    bx, by = x - ux * size, y - uy * size
    hw = size * 0.45
    return poly([(x, y), (bx + px * hw, by + py * hw), (bx - px * hw, by - py * hw)], color)


_clip = [0]


def mag_lines(poles, starts, box, w=1.3, stop_r=5, keep=None, at=0.5, step_skip=2, back=()):
    """자극(poles = [(x, y, 세기)], N극은 +, S극은 −)이 만드는 자기력선.
    starts = [(x, y)] 에서 출발해 자기장 방향으로 따라간다. box 안만 그린다.
    keep(x, y)가 주어지면 그 조건을 만족하는 점까지만 그린다(예: 초전도체 표면 위쪽).
    화살촉은 보이는 부분 가운데(at)에 붙인다."""
    _clip[0] += 1
    cid = f'u24clip{_clip[0]}'
    x0, y0, x1, y1 = box
    ext = (x0 - 500, y0 - 500, x1 + 500, y1 + 500)
    paths = heads = ''
    jobs = [(sx, sy, 1) for sx, sy in starts] + [(sx, sy, -1) for sx, sy in back]
    for sx, sy, sgn in jobs:
        pts = _trace(poles, sx, sy, sgn, stop_r, ext)
        if sgn < 0:
            pts = pts[::-1]          # 자기장 방향으로 다시 놓는다 (S극으로 들어간다)
        if keep:
            pts = [p for p in pts if keep(*p)]
        if len(pts) < 2:
            continue
        pts = pts[::step_skip] + [pts[-1]]
        paths += ('<path d="M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts)
                  + f'" fill="none" stroke="{MAG}" stroke-width="{w}"/>')
        # 보이는 부분 중 가장 긴 구간의 가운데에 화살촉
        runs, cur_run = [], []
        for p in pts:
            if x0 + 6 <= p[0] <= x1 - 6 and y0 + 6 <= p[1] <= y1 - 6:
                cur_run.append(p)
            elif cur_run:
                runs.append(cur_run)
                cur_run = []
        if cur_run:
            runs.append(cur_run)
        if not runs:
            continue
        run = max(runs, key=lambda r: sum(math.dist(r[i], r[i - 1]) for i in range(1, len(r))))
        total = sum(math.dist(run[i], run[i - 1]) for i in range(1, len(run)))
        if total < 14:
            continue
        s, target = 0.0, total * at
        for i in range(1, len(run)):
            seg = math.dist(run[i], run[i - 1])
            s += seg
            if s >= target:
                (ax, ay), (bx, by) = run[i - 1], run[i]
                ux, uy = (bx - ax) / (seg or 1), (by - ay) / (seg or 1)
                heads += mhead(bx + ux * 3, by + uy * 3, ux, uy)
                break
    return (f'<clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{paths}{heads}</g>')


def ring(cx, cy, r0, n, a0=0, skip=()):
    """(cx, cy) 둘레 반지름 r0의 점 n개 (각도 a0부터). skip에 든 각도(도)는 뺀다."""
    out = []
    for k in range(n):
        a = a0 + 360 * k / n
        if any(abs((a - s + 180) % 360 - 180) < 1e-6 for s in skip):
            continue
        out.append((cx + r0 * math.cos(math.radians(a)), cy + r0 * math.sin(math.radians(a))))
    return out


def fan(cx, cy, r0, angles):
    return [(cx + r0 * math.cos(math.radians(a)), cy + r0 * math.sin(math.radians(a))) for a in angles]


def bfield(poles, x, y):
    return _efield(poles, x, y)


def amag(x, y, ang, L=14, w=1.8, color=INK):
    """원자 자석: 가운데가 (x, y)이고 ang(도) 방향을 가리키는 작은 화살표"""
    ux, uy = math.cos(math.radians(ang)), -math.sin(math.radians(ang))
    return arrow(x - ux * L / 2, y - uy * L / 2, x + ux * L / 2, y + uy * L / 2, color, w, 5.5)


def ext_field(x1, x2, ys, w=1.2):
    """왼쪽에서 오른쪽으로 향하는 외부 자기장(평행한 자기력선)"""
    out = ''
    for y in ys:
        out += line(x1, y, x2, y, MAG, w) + mhead(x2, y, 1, 0, 6)
    return out


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 190, 58, '#fff', color, 9, 2)
                + T(x + 95, 39, title, 12.5, color, weight=700) + T(x + 95, 59, subt, 10.5, MUTED))
    b = node_(4, '① 자기장과 원자 자석', '자성은 전자의 운동에서 생긴다', MAG)
    b += node_(226, '② 자성체의 종류', '강자성체, 상자성체, 반자성체', BLUE)
    b += node_(448, '③ 자성체의 활용', '자석, 정보 저장, 자기 부상', GREEN)
    for x in (194, 416):
        b += arrow(x + 1, 43, x + 31, 43, MUTED, 1.8, 9)
    return svg(642, 86, b)


# ── 1. 자석과 자기장 ──────────────────────────────────────
def fig_bar_field():
    x, y, w, h = 250, 96, 150, 34
    cy = y + h / 2
    poles = [(x + 12, cy, 1), (x + w - 12, cy, -1)]
    starts = fan(x + 12, cy, 6, [36, 62, 90, 120, 152, 180, 208, 240, 270, 298, 324])
    back = fan(x + w - 12, cy, 6, [0])
    b = mag_lines(poles, starts, (4, 19, 636, 207), back=back)
    b += bar_magnet(x, y, w, h, True, 15)
    for px, py in ((178, cy), (472, cy), (325, 34), (325, 192), (214, 52), (436, 52), (214, 174), (436, 174)):
        bx, by = bfield(poles, px, py)
        b += compass(px, py, bx, by, 10)
    b += T(178, cy + 28, '나침반', 10.5, MUTED, weight=700)
    return svg(640, 196, f'<g transform="translate(0,-15)">{b}</g>')


def _pair(ox, inner_left_n, inner_right_n):
    """자석 두 개를 마주 놓은 패널. inner_*_n: 마주 보는 쪽 끝이 N극인지"""
    y, w, h = 88, 100, 28
    cy = y + h / 2
    xl, xr = ox + 22, ox + 306 - 22 - w
    l_in, r_in = (1 if inner_left_n else -1), (1 if inner_right_n else -1)
    poles = [(xl + 10, cy, -l_in), (xl + w - 10, cy, l_in), (xr + 10, cy, r_in), (xr + w - 10, cy, -r_in)]
    starts = []
    for px, py, q in poles:
        if q > 0:
            starts += fan(px, py, 6, range(0, 360, 30))
    b = mag_lines(poles, starts, (ox + 2, 18, ox + 304, 182), 1.2)
    b += bar_magnet(xl, y, w, h, not inner_left_n, 13) + bar_magnet(xr, y, w, h, inner_right_n, 13)
    return b


def fig_two_magnets():
    b = panel(4, 16, 306, 196) + panel(330, 16, 306, 196)
    b += _pair(4, True, False) + _pair(330, True, True)
    b += T(157, 200, '(가) 다른 극끼리: 서로 당긴다', 11.5, INK, weight=700)
    b += T(483, 200, '(나) 같은 극끼리: 서로 민다', 11.5, INK, weight=700)
    return svg(640, 204, f'<g transform="translate(0,-12)">{b}</g>')


def fig_cut():
    b = ''
    y, h = 34, 26
    b += bar_magnet(14, y, 132, h, True, 12)
    b += arrow(156, y + h / 2, 190, y + h / 2, MUTED, 1.8, 8)
    for k in range(2):
        b += bar_magnet(198 + k * 70, y, 62, h, True, 11)
    b += arrow(338, y + h / 2, 368, y + h / 2, MUTED, 1.8, 8)
    for k in range(4):
        b += bar_magnet(376 + k * 34, y, 30, h, True, 8.5)
    b += arrow(518, y + h / 2, 546, y + h / 2, MUTED, 1.8, 8)
    # 원자 자석
    b += rect(554, y - 12, 76, 50, '#f4f1fb', '#cfc5ea', 4, 1)
    for i in range(3):
        for j in range(4):
            b += amag(566 + j * 17, y - 2 + i * 15, 0, 12, 1.5, MAG)
    b += T(80, 88, '막대자석', 11, INK, weight=700)
    b += T(264, 88, '반으로 자르면', 11, INK, weight=700)
    b += T(442, 88, '더 잘게 자르면', 11, INK, weight=700)
    b += T(592, 88, '원자 자석', 11, MAG_TEXT, weight=700)
    b += T(320, 110, '아무리 잘라도 조각마다 N극과 S극이 함께 생긴다.', 11, MUTED)
    return svg(640, 118, b)


def _orbit_panel(cx, cy):
    b = f'<ellipse cx="{cx}" cy="{cy}" rx="52" ry="17" fill="none" stroke="#9aa7c2" stroke-width="1.4"/>'
    b += arrow(cx, cy + 46, cx, cy - 58, MAG, 2.4, 9)
    b += circle(cx, cy, 7, '#f8cdc7', RED, 1.2) + T(cx, cy + 3.5, '+', 9, RED, weight=700)
    # 전자: 앞쪽(아래 호)에서 왼쪽으로 돈다
    b += electron(cx + 6, cy + 17, 6) + arrow(cx - 8, cy + 18.5, cx - 34, cy + 14.5, BLUE, 1.6, 6)
    b += T(cx + 12, cy - 52, '자기장', 10.5, MAG_TEXT, 'start', 700)
    b += T(cx - 58, cy + 36, '전자', 10, BLUE, 'start', 700)
    return b


def fig_atom_magnet():
    b = panel(4, 4, 204, 196) + panel(218, 4, 204, 196) + panel(432, 4, 204, 196)
    # (가) 궤도 운동
    b += _orbit_panel(90, 104)
    b += T(164, 92, '=', 14, MUTED, weight=700) + v_magnet(176, 72, 16, 46, True, 9)
    b += T(106, 188, '(가) 전자의 궤도 운동', 11.5, INK, weight=700)
    # (나) 스핀
    cx, cy = 300, 104
    b += arrow(cx, cy + 44, cx, cy - 58, MAG, 2.4, 9)
    b += circle(cx, cy, 17, '#cfdcf7', BLUE, 1.4) + line(cx - 6, cy, cx + 6, cy, BLUE, 1.8)
    b += f'<path d="M{cx + 24},{cy - 4} A26,8 0 1 1 {cx - 20},{cy + 7}" fill="none" stroke="{BLUE}" stroke-width="1.5"/>'
    b += arrow(cx - 14, cy + 8, cx - 26, cy + 5, BLUE, 1.5, 6)
    b += T(cx + 12, cy - 52, '자기장', 10.5, MAG_TEXT, 'start', 700)
    b += T(378, 92, '=', 14, MUTED, weight=700) + v_magnet(390, 72, 16, 46, True, 9)
    b += T(320, 188, '(나) 전자의 스핀', 11.5, INK, weight=700)
    # (다) 짝을 이룬 두 전자
    for cx2, up in ((500, True), (568, False)):
        y1, y2 = (cy + 40, cy - 46) if up else (cy - 46, cy + 40)
        b += arrow(cx2, y1, cx2, y2, MAG, 2.2, 8)
        b += circle(cx2, cy, 15, '#cfdcf7', BLUE, 1.4) + line(cx2 - 5, cy, cx2 + 5, cy, BLUE, 1.8)
    b += T(534, 168, '자기장이 서로 상쇄된다', 10.5, MAG_TEXT, weight=700)
    b += T(534, 188, '(다) 짝을 이룬 두 전자', 11.5, INK, weight=700)
    return svg(640, 204, b)


# ── 2. 자성체의 종류 ──────────────────────────────────────
_DOMAINS = [  # 0~1 좌표의 다각형 자기 구역
    [(0, 0), (0.36, 0), (0.30, 0.52), (0, 0.48)],
    [(0.36, 0), (0.70, 0), (0.62, 0.44), (0.30, 0.52)],
    [(0.70, 0), (1, 0), (1, 0.50), (0.62, 0.44)],
    [(0, 0.48), (0.30, 0.52), (0.38, 1), (0, 1)],
    [(0.30, 0.52), (0.62, 0.44), (0.70, 1), (0.38, 1)],
    [(0.62, 0.44), (1, 0.50), (1, 1), (0.70, 1)],
]


def _ferro_sample(x, y, w, h, angles, faint=False):
    b = rect(x, y, w, h, '#e6e9ef', INK, 2, 1.4)
    for poly_, ang in zip(_DOMAINS, angles):
        pts = [(x + u * w, y + v * h) for u, v in poly_]
        p = ' '.join(f'{px:.1f},{py:.1f}' for px, py in pts)
        st = '#b3bccb' if faint else '#7d8798'
        b += f'<polygon points="{p}" fill="none" stroke="{st}" stroke-width="1"{" stroke-dasharray=&quot;3 3&quot;" if faint else ""}/>'
        gx = sum(px for px, _ in pts) / len(pts)
        gy = sum(py for _, py in pts) / len(pts)
        b += amag(gx, gy, ang, 22, 2.4)
    return b


def _field_frame(ox, x, y, w, h):
    """패널 양옆의 자석(N극 왼쪽, S극 오른쪽)과 그 사이의 외부 자기장"""
    b = ext_field(ox + 30, ox + 190, [y - 10, y + h / 2, y + h + 10])
    b += rect(ox + 8, y - 24, 16, h + 48, N_FILL, INK, 2, 1.2) + T(ox + 16, y + h / 2 + 4, 'N', 11, '#fff', weight=700)
    b += rect(ox + 196, y - 24, 16, h + 48, S_FILL, INK, 2, 1.2) + T(ox + 204, y + h / 2 + 4, 'S', 11, '#fff', weight=700)
    return b


def fig_ferro():
    b = panel(4, 4, 204, 206) + panel(4 + 214, 4, 204, 206) + panel(4 + 428, 4, 204, 206)
    x, y, w, h = 46, 62, 130, 86
    b += _ferro_sample(4 + x - 4, y, w, h, [200, 75, 315, 30, 250, 140])
    b += T(106, 40, '외부 자기장 없음', 11, MUTED, weight=700)
    b += T(106, 178, '자기 구역의 방향이 제각각', 10.5, MUTED)
    b += T(106, 198, '(가) 처음', 11.5, INK, weight=700)
    ox = 218
    b += _field_frame(ox - 4, ox + x - 4, y, w, h)
    b += _ferro_sample(ox + x - 4, y, w, h, [0, 0, 0, 0, 0, 0], faint=True)
    b += T(ox + 102, 40, '외부 자기장 →', 11, MAG_TEXT, weight=700)
    b += T(ox + 102, 178, '자기장 방향으로 정렬', 10.5, MAG_TEXT, weight=700)
    b += T(ox + 102, 198, '(나) 외부 자기장 속', 11.5, INK, weight=700)
    ox = 432
    b += _ferro_sample(ox + x - 4, y, w, h, [0, 6, 0, -8, 0, 0], faint=True)
    b += T(ox + 102, 40, '외부 자기장 없앰', 11, MUTED, weight=700)
    b += T(ox + 102, 178, '정렬이 대부분 유지된다', 10.5, RED, weight=700)
    b += T(ox + 102, 198, '(다) 외부 자기장을 없앤 뒤', 11.5, INK, weight=700)
    return svg(640, 214, b)


_RAND = [35, 160, 280, 95, 210, 320, 15, 130, 245, 60, 190, 300, 110, 255, 350]
_NEAR = [20, -25, 10, -15, 30, 5, -30, 15, -5, 25, -20, 0, 35, -10, 12]


def _atoms(x, y, kind, stage):
    """원자 15개(3줄 × 5개). kind = 'para' 또는 'dia', stage = 0(처음), 1(외부 자기장 속), 2(없앤 뒤)"""
    b = ''
    for i in range(3):
        for j in range(5):
            k = i * 5 + j
            ax, ay = x + j * 30, y + i * 22
            b += circle(ax, ay, 8, '#f1effa' if kind == 'para' else '#eef1f6', '#b9b0d8' if kind == 'para' else '#b8c0cc', 1)
            if kind == 'para':
                ang = _NEAR[k] if stage == 1 else _RAND[(k * 7 + stage * 3) % 15]
                b += amag(ax, ay, ang, 14, 1.7)
            elif stage == 1:
                b += amag(ax, ay, 180, 10, 1.5)
    return b


def fig_para_dia():
    b = ''
    col = [(84, '외부 자기장 없음'), (270, '외부 자기장 속 →'), (456, '외부 자기장을 없앰')]
    for cx, t in col:
        b += T(cx + 60, 18, t, 11, MAG_TEXT if '→' in t else MUTED, weight=700)
    rows = [(28, 'para', '상자성체'), (124, 'dia', '반자성체')]
    for y, kind, name in rows:
        b += T(36, y + 40, name, 12, INK, weight=700)
        b += T(36, y + 58, '약하게 ' + ('같은' if kind == 'para' else '반대'), 9.5, MUTED) + T(36, y + 70, '방향으로', 9.5, MUTED)
        for c, (cx, _) in enumerate(col):
            b += rect(cx - 6, y, 180, 84, '#fbfcfe', '#d5dbe6', 6, 1)
            if c == 1:
                b += ext_field(cx + 2, cx + 166, [y + 7, y + 77], 1.1)
            b += _atoms(cx + 24, y + 20, kind, c)
    return svg(640, 212, b)


def _hang(ox, name, sub, fill, force, label, color):
    """자석 위에 실로 매단 물체와 자석이 물체에 작용하는 힘"""
    cx = ox + 102
    b = line(ox + 40, 26, ox + 164, 26, INK, 2.4)
    for k in range(7):
        b += line(ox + 46 + k * 18, 26, ox + 38 + k * 18, 18, GRAY, 1)
    b += line(cx, 26, cx, 84, INK, 1.2)
    b += rect(cx - 28, 84, 56, 22, fill, INK, 3, 1.3) + T(cx, 99, name, 10.5, INK, weight=700)
    b += v_magnet(cx - 15, 136, 30, 56, True, 11)
    if force > 0:       # 아래로(자석 쪽으로) 끌린다
        b += arrow(cx + 38, 92, cx + 38, 92 + force, RED, 2.6)
    else:               # 위로 밀린다
        b += arrow(cx + 38, 100, cx + 38, 100 + force, RED, 2.6)
    l1, l2 = label.split(' ')
    ty = 104 if force > 0 else 82
    b += T(cx + 48, ty, l1, 10.5, color, 'start', 700) + T(cx + 48, ty + 14, l2, 10.5, color, 'start', 700)
    b += T(cx - 26, 152, '강한', 9.5, MUTED, 'end') + T(cx - 26, 164, '자석', 9.5, MUTED, 'end')
    b += T(cx, 214, sub, 11.5, INK, weight=700)
    return b


def fig_response():
    b = panel(4, 4, 204, 222) + panel(218, 4, 204, 222) + panel(432, 4, 204, 222)
    b += _hang(4, '철', '(가) 강자성체', IRON, 34, '강하게 끌린다', RED)
    b += _hang(218, '알루미늄', '(나) 상자성체', '#dfe3ea', 14, '약하게 끌린다', RED)
    b += _hang(432, '구리', '(다) 반자성체', '#e8b48a', -14, '약하게 밀린다', RED)
    return svg(640, 230, b)


def fig_super():
    b = panel(4, 4, 254, 206) + panel(270, 4, 366, 206)
    # (가) 떠 있는 자석
    cx = 131
    b += f'<path d="M{cx - 78},118 L{cx - 70},168 L{cx + 70},168 L{cx + 78},118" fill="#eef4fb" stroke="{INK}" stroke-width="1.4"/>'
    b += rect(cx - 52, 130, 104, 14, '#4a5162', INK, 3, 1.2) + T(cx, 141, '초전도체', 9.5, '#fff', weight=700)
    for k, dx in enumerate((-58, -30, 4, 36, 60)):
        b += f'<path d="M{cx + dx},{124 - (k % 2) * 4} q6,-8 0,-16 q-6,-8 0,-16" fill="none" stroke="#b9c6d8" stroke-width="1.3"/>'
    b += bar_magnet(cx - 30, 58, 60, 18, True, 9.5)
    b += arrow(cx, 112, cx, 84, RED, 2.4) + T(cx + 8, 102, '밀어내는 힘', 10, RED, 'start', 700)
    b += T(cx, 190, '(가) 초전도체 위에 뜬 자석', 11.5, INK, weight=700)
    b += T(cx, 30, '액체 질소로 차갑게 한 초전도체', 10, MUTED)
    # (나) 자기장이 초전도체 속으로 들어가지 못한다
    sy = 150                                   # 초전도체 윗면
    mx, my = 453, 92
    poles = [(mx - 26, my, 1), (mx + 26, my, -1), (mx - 26, 2 * sy - my, 1), (mx + 26, 2 * sy - my, -1)]
    starts = fan(mx - 26, my, 5, [30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330])
    b += mag_lines(poles, starts, (272, 6, 634, sy), 1.3, keep=lambda x, y: y <= sy + 0.5,
                   back=fan(mx + 26, my, 5, [0, 330, 30]))
    b += rect(292, sy, 322, 30, '#4a5162', INK, 2, 1.2) + T(453, sy + 20, '초전도체', 10.5, '#fff', weight=700)
    b += bar_magnet(mx - 38, my - 10, 76, 20, True, 10)
    b += T(453, 198, '(나) 자기력선이 초전도체 속으로 들어가지 못한다', 11, INK, weight=700)
    return svg(640, 214, b)


def _coil(x1, x2, cy, r, core):
    """가로로 놓인 코일(원통에 감은 도선). core=True면 철심이 들어 있다."""
    b = ''
    if core:
        b += rect(x1 - 18, cy - r + 4, x2 - x1 + 36, 2 * r - 8, IRON, INK, 2, 1.2)
    else:
        b += rect(x1 - 4, cy - r + 4, x2 - x1 + 8, 2 * r - 8, 'none', '#b8c0cc', 2, 1, ' stroke-dasharray="4 3"')
    n = 9
    for k in range(n):
        xa = x1 + (x2 - x1) * k / (n - 1)
        b += line(xa - 5, cy + r, xa + 5, cy - r, '#b5651d', 2.2)
    return b


def _clips(x, y, n):
    b = ''
    for k in range(n):
        cx = x + (k % 3) * 13 - 8
        cy = y + (k // 3) * 22
        b += rect(cx, cy, 8, 18, 'none', CLIP, 3, 1.3) + line(cx + 4, cy + 4, cx + 4, cy + 13, CLIP, 1.1)
    return b


def fig_electromagnet():
    b = panel(4, 4, 306, 196) + panel(330, 4, 306, 196)
    for ox, core, n, cap in ((4, False, 1, '(가) 코일만 있을 때'), (330, True, 6, '(나) 철심을 넣었을 때')):
        x1, x2, cy = ox + 70, ox + 200, 70
        b += wire((x1 - 6, cy + 22), (x1 - 6, 140), (ox + 131, 140)) + wire((ox + 139, 140), (x2 + 6, 140), (x2 + 6, cy + 22))
        b += battery_h(ox + 135, 140, True)
        b += _coil(x1, x2, cy, 22, core)
        b += cur(ox + 100, 140, ox + 80, 140)
        b += _clips(x2 + (30 if core else 18), cy - 8, n)
        b += T(ox + 153, 190, cap, 11.5, INK, weight=700)
    b += T(160, 30, '코일', 10.5, '#b5651d', weight=700) + T(486, 30, '철심(강자성체)', 10.5, INK, weight=700)
    b += T(274, 120, '클립 1개', 10.5, MUTED, weight=700) + T(604, 128, '클립 여러 개', 10.5, RED, 'end', 700)
    return svg(640, 204, b)


def fig_hdd():
    b = panel(4, 4, 250, 206) + panel(264, 4, 372, 206)
    # (가) 하드디스크
    cx, cy = 116, 100
    b += circle(cx, cy, 72, '#dfe3ea', INK, 1.4)
    for r in (60, 48, 36, 26):
        b += circle(cx, cy, r, 'none', '#b8c0cc', 0.9)
    b += circle(cx, cy, 12, '#9aa3b2', INK, 1.2)
    b += line(226, 170, 150, 62, INK, 5) + circle(226, 170, 9, '#9aa3b2', INK, 1.2)
    b += rect(140, 52, 16, 10, '#c63d3d', INK, 2, 1)
    b += T(198, 44, '헤드', 10.5, RED, 'start', 700)
    b += f'<path d="M{cx - 82},{cy - 30} A88,88 0 0 1 {cx - 30},{cy - 82}" fill="none" stroke="{MUTED}" stroke-width="1.4"/>'
    b += arrow(cx - 38, cy - 79, cx - 28, cy - 83, MUTED, 1.4, 6) + T(cx - 70, cy - 70, '회전', 10, MUTED, 'end', 700)
    b += T(130, 196, '(가) 하드디스크의 구조', 11.5, INK, weight=700)
    # (나) 기록면의 단면
    y0, cw = 118, 40
    dirs = [0, 0, 180, 0, 180, 180, 0, 180]
    x0 = 290
    for k, d in enumerate(dirs):
        b += rect(x0 + k * cw, y0, cw, 26, '#e6e9ef', INK, 0, 1)
        b += amag(x0 + k * cw + cw / 2, y0 + 13, d, 26, 2.2)
    b += rect(x0, y0 + 26, cw * len(dirs), 14, '#c9ced8', INK, 0, 1)
    b += T(x0 + cw * len(dirs) / 2, y0 + 37, '원판', 9.5, INK)
    # 헤드(전자석)
    hx = x0 + 2.5 * cw
    b += f'<path d="M{hx - 18},{y0 - 6} L{hx - 18},{y0 - 40} L{hx + 18},{y0 - 40} L{hx + 18},{y0 - 6}" fill="none" stroke="{INK}" stroke-width="7"/>'
    for k in range(4):
        b += line(hx - 24 + k * 0.5, y0 - 34 + k * 6, hx - 12, y0 - 37 + k * 6, '#b5651d', 2)
    b += T(hx + 28, y0 - 30, '헤드(전자석)', 10.5, RED, 'start', 700)
    b += T(450, y0 + 64, '기록층(강자성체): 작은 구역마다 자기화 방향으로 정보를 저장', 10, MUTED)
    b += T(450, 196, '(나) 원판 표면의 단면', 11.5, INK, weight=700)
    return svg(640, 214, b)


def _can(x, y, fill, label=''):
    b = rect(x - 9, y - 14, 18, 28, fill, INK, 3, 1.1) + line(x - 9, y - 9, x + 9, y - 9, INK, 0.8)
    return b + (T(x, y + 4, label, 8.5, INK, weight=700) if label else '')


def fig_separator():
    b = ''
    # 컨베이어 벨트
    y = 80
    b += rect(40, y, 400, 12, '#5b6578', INK, 6, 1.2)
    b += circle(46, y + 6, 14, '#9aa3b2', INK, 1.3)
    b += circle(440, y + 6, 22, N_FILL, INK, 1.5) + T(440, y + 10, '자석', 9.5, '#fff', weight=700)
    for k, (x, iron) in enumerate(((110, True), (160, False), (210, True), (260, False), (310, True), (360, False))):
        b += _can(x, y - 15, IRON if iron else '#eef1f6', '철' if iron else '알')
    b += arrow(150, 40, 250, 40, MUTED, 1.8, 8) + T(200, 32, '벨트가 움직이는 방향', 10, MUTED)
    # 알루미늄 캔: 그대로 날아가 떨어진다
    b += f'<path d="M462,64 Q520,62 548,150" fill="none" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="4 3"/>'
    b += _can(548, 150, '#eef1f6', '알')
    # 철 캔: 자석 롤러에 붙어 돌아가다 아래로 떨어진다
    b += f'<path d="M452,110 Q440,140 420,170" fill="none" stroke="{MUTED}" stroke-width="1.3" stroke-dasharray="4 3"/>'
    b += _can(440, 118, IRON, '철') + _can(416, 176, IRON, '철')
    b += wire((380, 192), (380, 232), (456, 232), (456, 192), w=1.6) + T(418, 250, '철 캔', 11, INK, weight=700)
    b += wire((510, 168), (510, 232), (590, 232), (590, 168), w=1.6) + T(550, 250, '알루미늄 캔', 11, INK, weight=700)
    b += T(472, 36, '자석이 든 롤러', 10.5, RED, 'start', 700) + line(470, 40, 452, 70, RED, 1)
    return svg(640, 258, b)


# ── 예제·문제 그림 ─────────────────────────────────────────
def fig_nail():
    """탐구 활동: 쇠못에 에나멜선을 감아 만든 전자석"""
    cy = 40
    copper = '#b5651d'
    # 건전지와 도선
    b = wire((52, cy + 9), (52, 122), (86, 122)) + wire((153, 122), (168, 122), (168, cy + 8), (160, cy + 9))
    b += rect(86, 112, 62, 20, '#f2f4f7', INK, 3, 1.3) + rect(148, 117, 5, 10, '#d5dbe6', INK, 1, 1)
    b += T(96, 126, '−', 11, INK, weight=700) + T(139, 126.5, '+', 11, INK, weight=700) + T(117, 126, '1.5 V', 9.5, MUTED)
    b += T(117, 150, '건전지', 10.5, INK, weight=700)
    # 쇠못
    b += rect(26, cy - 12, 7, 24, IRON, INK, 1.5, 1.2) + rect(33, cy - 5, 140, 10, IRON, INK, 0, 1.2)
    b += poly([(173, cy - 5), (190, cy), (173, cy + 5)], IRON, INK, 1.2)
    # 코일
    for k in range(12):
        xa = 56 + k * 9.2
        b += line(xa - 4, cy + 9, xa + 4, cy - 9, copper, 2)
    b += T(30, cy - 18, '쇠못', 10.5, INK, weight=700)
    b += T(108, cy - 16, '에나멜선 (50번 감기)', 10.5, copper, weight=700)
    # 못 끝에 매달린 클립
    for k in range(3):
        b += rect(183 + k * 2, cy + 2 + k * 20, 8, 18, 'none', CLIP, 3, 1.3) + line(187 + k * 2, cy + 6 + k * 20, 187 + k * 2, cy + 15 + k * 20, CLIP, 1.1)
    b += T(202, cy + 66, '클립', 10.5, MUTED, 'start', 700)
    return svg(236, 158, b)


def fig_ex_field():
    x, y, w, h = 98, 84, 104, 26
    cy = y + h / 2
    poles = [(x + 10, cy, 1), (x + w - 10, cy, -1)]
    starts = fan(x + 10, cy, 5, [42, 84, 128, 160, 200, 232, 276, 318])
    b = mag_lines(poles, starts, (2, 2, 298, 176), 1.2, back=fan(x + w - 10, cy, 5, [0]))
    b += bar_magnet(x, y, w, h, True, 12)
    for px, py, name in ((78, 80, 'A'), (34, 26, 'B'), (150, 46, 'C')):
        b += circle(px, py, 3.2, INK, 'none', 0) + T(px - 7 if name == 'C' else px + 8, py - 5, name, 12, INK, 'end' if name == 'C' else 'start', 700)
    return svg(300, 178, b)


def fig_q_two():
    y, w, h = 70, 96, 26
    cy = y + h / 2
    xl, xr = 12, 300 - 12 - w
    poles = [(xl + 10, cy, 1), (xl + w - 10, cy, -1), (xr + 10, cy, -1), (xr + w - 10, cy, 1)]
    starts = fan(xl + 10, cy, 5, range(0, 360, 30)) + fan(xr + w - 10, cy, 5, range(0, 360, 30))
    b = mag_lines(poles, starts, (2, 2, 298, 150), 1.2)
    for xx in (xl, xr):
        b += rect(xx, y, w, h, '#c9ced8', INK, 2, 1.3)
    b += T(xl + w - 14, cy + 5, 'A', 13, INK, weight=700) + T(xr + 14, cy + 5, 'B', 13, INK, weight=700)
    return svg(300, 152, b)


def _mini(x, y, mode):
    """원자 자석 2줄 × 5개. mode: 'right', 'near', 'rand', 'left', 'none'"""
    b = rect(x, y, 170, 62, '#fbfcfe', '#d5dbe6', 5, 1)
    for i in range(2):
        for j in range(5):
            k = i * 5 + j
            ax, ay = x + 25 + j * 30, y + 18 + i * 26
            b += circle(ax, ay, 8, '#f3f4f8', '#b8c0cc', 1)
            if mode == 'right':
                b += amag(ax, ay, 0, 14, 1.7)
            elif mode == 'near':
                b += amag(ax, ay, _NEAR[k], 14, 1.7)
            elif mode == 'rand':
                b += amag(ax, ay, _RAND[(k * 4 + 1) % 15], 14, 1.7)
            elif mode == 'left':
                b += amag(ax, ay, 180, 10, 1.5)
    return b


def fig_q_atoms():
    b = T(150, 16, '외부 자기장 속 (자기장 방향 →)', 10.5, MAG_TEXT, weight=700) + T(372, 16, '외부 자기장을 없앤 뒤', 10.5, MUTED, weight=700)
    for r, (name, m1, m2) in enumerate((('X', 'right', 'right'), ('Y', 'near', 'rand'), ('Z', 'left', 'none'))):
        y = 26 + r * 70
        b += T(34, y + 37, name, 14, INK, weight=700)
        b += _mini(66, y, m1) + _mini(288, y, m2)
    return svg(470, 238, b)


def fig_q_scale():
    b = line(30, 16, 30, 222, INK, 3) + line(30, 18, 150, 18, INK, 3) + rect(14, 222, 180, 8, '#c9ced8', INK, 1, 1)
    # 용수철저울
    b += line(120, 18, 120, 30, INK, 1.4) + rect(106, 30, 28, 70, '#eef1f6', INK, 4, 1.3)
    for k in range(6):
        b += line(110, 40 + k * 10, 117, 40 + k * 10, MUTED, 1)
    b += line(120, 100, 120, 120, INK, 1.4)
    b += T(142, 66, '용수철저울', 10, MUTED, 'start', 700)
    b += rect(104, 120, 32, 24, '#dfe3ea', INK, 3, 1.3) + T(120, 137, '물체', 10, INK, weight=700)
    b += v_magnet(108, 166, 24, 56, True, 10) + T(142, 200, '자석', 10, MUTED, 'start', 700)
    return svg(210, 234, b)
