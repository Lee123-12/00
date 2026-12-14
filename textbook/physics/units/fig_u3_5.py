"""Ⅲ-5 에너지띠와 반도체: 그림

색 약속: 원자가 띠(전자가 채워진 띠) = 파랑, 전도띠(빈 띠) = 연한 회청색, 띠 간격 = 회색 양쪽 화살표,
전자 = 파랑 (−) 원(띠 그림에서는 파랑 점), 양공 = 흰 바탕에 빨강 (+) 원(띠 그림에서는 빨강 테두리 흰 점),
p형 = 연한 빨강, n형 = 연한 파랑, 전류 = 주황 화살표, 규소(Si) = 회색 원, 붕소(B) = 주황 원, 인(P) = 초록 원,
빛(광자) = 실제 빛의 색 물결 꾸러미.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import panel, electron
from units.fig_u2_2 import wire, battery_h, battery_v, bulb, ac_source, cur
from units.fig_u3_1 import pl, RAY
from units.fig_u3_3 import photon
from units.fig_u3_4 import wl_color

VB_FILL, VB_LINE, VB_FINE = '#a9c2ee', '#4a6fb3', '#c3d4f3'     # 원자가 띠(채워진 띠)
CB_FILL, CB_LINE, CB_FINE = '#f2f5fa', '#8592ab', '#dde2ec'     # 전도띠(빈 띠)
P_FILL, P_LINE = '#fbe3e0', '#c0504d'                            # p형
N_FILL, N_LINE = '#dfe9fa', '#4a6fb3'                            # n형
JUNC = '#fbfbfd'                                                 # 접합면 근처
SI_FILL, B_FILL, PH_FILL = '#e3e6ec', '#fddcb5', '#cfeed6'      # 규소, 붕소, 인
BOND = '#9aa3b5'
_clip_n = [0]


def _clip_id():
    _clip_n[0] += 1
    return f'u35c{_clip_n[0]}'


# ── 공용 도구 ─────────────────────────────────────────────
def edot(x, y, r=3.4):
    """에너지띠 그림 속 전자"""
    return circle(x, y, r, BLUE, 'none', 0)


def hdot(x, y, r=3.4):
    """에너지띠 그림 속 양공"""
    return circle(x, y, r, '#fff', RED, 1.3)


def hole(x, y, r=6):
    """양공: 흰 바탕에 빨강 (+)"""
    s = r * 0.5
    return (circle(x, y, r, '#fff', RED, 1.2, '2 1.4') + line(x - s, y, x + s, y, RED, 1.4)
            + line(x, y - s, x, y + s, RED, 1.4))


def band(x, y, w, h, fill=0.0, fine=6):
    """에너지띠 하나(아주 촘촘한 준위의 모임). fill: 아래에서부터 전자가 채워진 비율(0~1)."""
    b = rect(x, y, w, h, CB_FILL, 'none', 0, 0)
    fy = y + h * (1 - fill)
    if fill > 0:
        b += rect(x, fy, w, y + h - fy, VB_FILL, 'none', 0, 0)
    for k in range(1, fine):
        yy = y + h * k / fine
        b += line(x + 2, yy, x + w - 2, yy, VB_FINE if yy > fy else CB_FINE, 0.7)
    b += rect(x, y, w, h, 'none', VB_LINE if fill >= 1 else CB_LINE, 2, 1.2)
    return b


def darrow(x, y1, y2, color=MUTED, w=1.3, head=6):
    """양쪽 화살표(띠 간격)"""
    m = (y1 + y2) / 2
    return arrow(x, m, x, y1, color, w, head) + arrow(x, m, x, y2, color, w, head)


def e_axis(x, y1, y2, label='에너지', size=9.5):
    """세로 에너지 축(아래 y1 → 위 y2)"""
    return arrow(x, y1, x, y2, INK, 1.3, 7) + T(x, y2 - 6, label, size, INK, weight=700)


def diode_sym(x1, x2, y, size=16, color=INK, rev=False):
    """가로 도선 위의 다이오드 기호. 삼각형 꼭짓점 쪽(막대)이 n형. rev=True면 오른쪽에서 왼쪽이 순방향."""
    m = (x1 + x2) / 2
    s = size / 2
    if not rev:
        tri = [(m - s, y - s), (m - s, y + s), (m + s, y)]
        bar = line(m + s, y - s, m + s, y + s, color, 2)
        b = line(x1, y, m - s, y, color, 1.6) + line(m + s, y, x2, y, color, 1.6)
    else:
        tri = [(m + s, y - s), (m + s, y + s), (m - s, y)]
        bar = line(m - s, y - s, m - s, y + s, color, 2)
        b = line(x1, y, m - s, y, color, 1.6) + line(m + s, y, x2, y, color, 1.6)
    return b + poly(tri, color, color, 1) + bar


def diode_sym_v(x, y1, y2, size=16, color=INK, down=True):
    """세로 도선 위의 다이오드 기호. down=True면 위에서 아래가 순방향."""
    m = (y1 + y2) / 2
    s = size / 2
    if down:
        tri = [(x - s, m - s), (x + s, m - s), (x, m + s)]
        bar = line(x - s, m + s, x + s, m + s, color, 2)
    else:
        tri = [(x - s, m + s), (x + s, m + s), (x, m - s)]
        bar = line(x - s, m - s, x + s, m - s, color, 2)
    return line(x, y1, x, m - s, color, 1.6) + line(x, m + s, x, y2, color, 1.6) + poly(tri, color, color, 1) + bar


def atom(x, y, name, r=13):
    fill = {'Si': SI_FILL, 'B': B_FILL, 'P': PH_FILL}[name]
    st = {'Si': '#7d8799', 'B': '#c4832f', 'P': '#3f9a5c'}[name]
    return circle(x, y, r, fill, st, 1.3) + T(x, y + 4.2, name, 11, INK, weight=700)


def lattice(cx, cy, sp=52, center='Si', holes=(), stub=22, r=13):
    """3×3 결정의 평면 그림. 이웃한 원자 사이의 결합(회색 선)마다 전자 2개(파랑 점)가 있다.
    holes: 전자 하나가 빠진 결합의 목록. 결합은 ((i, j), 방향) — 방향 'r'(오른쪽) 또는 'd'(아래)."""
    b = ''
    xs = [cx - sp, cx, cx + sp]
    ys = [cy - sp, cy, cy + sp]
    bonds = []
    for j in range(3):
        for i in range(3):
            x, y = xs[i], ys[j]
            # 오른쪽, 아래쪽 결합
            if i < 2:
                bonds.append(((i, j), 'r', (x, y), (xs[i + 1], y)))
            if j < 2:
                bonds.append(((i, j), 'd', (x, y), (x, ys[j + 1])))
            # 결정 밖으로 이어지는 결합
            if i == 0:
                bonds.append(((i, j), 'L', (x - stub - r, y), (x, y)))
            if i == 2:
                bonds.append(((i, j), 'R', (x, y), (x + stub + r, y)))
            if j == 0:
                bonds.append(((i, j), 'U', (x, y - stub - r), (x, y)))
            if j == 2:
                bonds.append(((i, j), 'D', (x, y), (x, y + stub + r)))
    for key, d, (x1, y1), (x2, y2) in bonds:
        b += line(x1, y1, x2, y2, BOND, 1.4)
    for key, d, (x1, y1), (x2, y2) in bonds:
        if d in ('r', 'd'):
            mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        elif d == 'L':
            mx, my = x2 - r - stub * 0.45, y1
        elif d == 'R':
            mx, my = x1 + r + stub * 0.45, y1
        elif d == 'U':
            mx, my = x1, y2 - r - stub * 0.45
        else:
            mx, my = x1, y1 + r + stub * 0.45
        horiz = d in ('r', 'L', 'R')
        ox, oy = (0, 4.6) if horiz else (4.6, 0)
        if (key, d) in holes:
            b += edot(mx - ox, my - oy, 3.2) + hole(mx + ox * 1.25, my + oy * 1.25, 5.2)
        else:
            b += edot(mx - ox, my - oy, 3.2) + edot(mx + ox, my + oy, 3.2)
    for j in range(3):
        for i in range(3):
            name = center if (i == 1 and j == 1) else 'Si'
            b += atom(xs[i], ys[j], name, r)
    return b


def pn_block(x, y, w, h, gap_l, gap_r, holes_xy=(), elec_xy=(), labels=True):
    """p형(왼쪽)과 n형(오른쪽)을 붙인 덩어리. gap_l~gap_r는 전하를 옮길 것이 없는 접합면 근처."""
    m = x + w / 2
    b = rect(x, y, m - x, h, P_FILL, 'none', 0, 0) + rect(m, y, x + w - m, h, N_FILL, 'none', 0, 0)
    b += rect(gap_l, y, gap_r - gap_l, h, JUNC, 'none', 0, 0)
    b += line(gap_l, y, gap_l, y + h, '#b9c0cd', 0.8, '3 2') + line(gap_r, y, gap_r, y + h, '#b9c0cd', 0.8, '3 2')
    b += line(m, y, m, y + h, MUTED, 1.2)
    b += rect(x, y, w, h, 'none', INK, 2, 1.3)
    for hx, hy in holes_xy:
        b += hole(hx, hy, 6)
    for ex, ey in elec_xy:
        b += electron(ex, ey, 6)
    if labels:
        b += T((x + m) / 2, y - 7, 'p형', 11, P_LINE, weight=700) + T((m + x + w) / 2, y - 7, 'n형', 11, N_LINE, weight=700)
    return b


def _scatter(x1, x2, y1, y2, n, seed):
    """덩어리 속 전자·양공 자리(겹치지 않게 고르게)."""
    pts = []
    cols = max(1, round(math.sqrt(n * (x2 - x1) / max(1, (y2 - y1)))))
    rows = math.ceil(n / cols)
    k = 0
    for j in range(rows):
        for i in range(cols):
            if k >= n:
                break
            jit = ((seed * 7 + k * 13) % 5 - 2) * 1.6
            px = x1 + (i + 0.5 + (0.25 if j % 2 else -0.15)) * (x2 - x1) / cols + jit
            py = y1 + (j + 0.5) * (y2 - y1) / rows + ((k * 5 + seed) % 3 - 1) * 1.5
            pts.append((px, py))
            k += 1
    return pts


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 142, 58, '#fff', color, 9, 2)
                + T(x + 71, 39, title, 12.5, color, weight=700) + T(x + 71, 59, subt, 10.5, MUTED))
    b = node_(4, '① 에너지띠', '도체·반도체·부도체', BLUE)
    b += node_(170, '② 반도체', '순수·p형·n형', PURPLE)
    b += node_(336, '③ p-n 접합', '다이오드, 정류', ORANGE)
    b += node_(502, '④ 빛과 반도체', 'LED, 태양 전지', GREEN)
    for x in (146, 312, 478):
        b += arrow(x + 1, 43, x + 23, 43, MUTED, 1.8, 8)
    b += T(75, 94, '구별: 띠 간격의 크기', 10.5, BLUE, weight=700)
    b += T(406, 94, '원리: 전자와 양공의 이동', 10.5, ORANGE, weight=700)
    b += line(8, 82, 144, 82, BLUE, 1.2) + line(176, 82, 640, 82, ORANGE, 1.2)
    return svg(648, 102, b)


# ── 1. 고체의 에너지띠 ───────────────────────────────────
def fig_band_form():
    b = ''
    W = 206
    caps = ('(가) 원자 1개', '(나) 원자 2개', '(다) 원자가 아주 많을 때(고체)')
    for k in range(3):
        x0 = 4 + k * (W + 7)
        b += panel(x0, 4, W, 166)
        cx = x0 + W / 2 - 8
        # 원자
        if k == 0:
            b += circle(cx, 24, 9, SI_FILL, '#7d8799', 1.1)
        elif k == 1:
            b += circle(cx - 12, 24, 9, SI_FILL, '#7d8799', 1.1) + circle(cx + 12, 24, 9, SI_FILL, '#7d8799', 1.1)
        else:
            for j in range(3):
                for i in range(10):
                    b += circle(cx - 49 + 11 * i + (5.5 if j % 2 else 0), 14 + 10 * j, 4.2, SI_FILL, '#7d8799', 0.8)
        lx1, lx2 = x0 + 46, x0 + 136
        if k == 0:
            b += line(lx1, 66, lx2, 66, CB_LINE, 1.8) + line(lx1, 134, lx2, 134, VB_LINE, 1.8)
            b += edot(lx1 + 36, 130) + edot(lx1 + 54, 130)
            b += T(lx2 + 6, 70, '빈 준위', 9, MUTED, 'start') + T(lx2 + 6, 138, '전자가 있는', 9, MUTED, 'start')
            b += T(lx2 + 6, 151, '준위', 9, MUTED, 'start')
            b += e_axis(x0 + 20, 156, 52)
        elif k == 1:
            for yy in (61, 71):
                b += line(lx1, yy, lx2, yy, CB_LINE, 1.6)
            for yy in (129, 139):
                b += line(lx1, yy, lx2, yy, VB_LINE, 1.6) + edot(lx1 + 36, yy - 4) + edot(lx1 + 54, yy - 4)
            b += T(lx2 + 6, 70, '준위가 둘로', 9, MUTED, 'start') + T(lx2 + 6, 83, '갈라진다', 9, MUTED, 'start')
        else:
            b += band(lx1, 52, lx2 - lx1, 28, 0.0) + band(lx1, 120, lx2 - lx1, 28, 1.0)
            b += darrow(lx1 + (lx2 - lx1) / 2, 81, 119)
            b += T(lx2 + 6, 70, '전도띠', 10, INK, 'start', 700)
            b += T(lx1 + (lx2 - lx1) / 2 + 7, 104, '띠 간격', 9.5, MUTED, 'start', 700)
            b += T(lx2 + 6, 138, '원자가 띠', 10, BLUE, 'start', 700)
        b += T(x0 + W / 2, 188, caps[k], 11, INK, weight=700)
    return svg(640, 194, b)


def fig_bands():
    b = ''
    W = 206
    caps = ('(가) 도체', '(나) 반도체', '(다) 부도체')
    exs = ('구리, 알루미늄 같은 금속', '규소(Si), 저마늄(Ge)', '유리, 고무, 다이아몬드')
    bx1, bw = 40, 78
    for k in range(3):
        x0 = 4 + k * (W + 7)
        b += panel(x0, 4, W, 170)
        x1 = x0 + bx1
        if k == 0:
            b += band(x1, 62, bw, 92, 0.5, 10)
            b += T(x1 + bw + 8, 96, '일부만', 10, INK, 'start', 700) + T(x1 + bw + 8, 110, '채워진 띠', 10, INK, 'start', 700)
            # 바로 위 빈 준위로 쉽게 옮겨 간다
            b += f'<path d="M{x1 + 24},{110} q 6,-14 14,-16" fill="none" stroke="{BLUE}" stroke-width="1.4"/>'
            b += arrow(x1 + 34, 95.5, x1 + 39, 93.5, BLUE, 1.4, 6)
            b += edot(x1 + 20, 112) + edot(x1 + 41, 92)
            b += T(x0 + W / 2, 40, '전자가 바로 위 빈 준위로', 9, MUTED) + T(x0 + W / 2, 52, '쉽게 옮겨 가 움직인다', 9, MUTED)
            b += e_axis(x0 + 18, 156, 30)
        else:
            top = 70 if k == 1 else 22
            b += band(x1, top, bw, 26, 0.0) + band(x1, 128, bw, 26, 1.0)
            b += darrow(x1 + bw + 14, top + 27, 127)
            gm = (top + 26 + 128) / 2
            b += T(x1 + bw + 22, gm, '띠 간격', 9.5, MUTED, 'start', 700)
            b += T(x1 + bw + 22, gm + 13, '좁다' if k == 1 else '매우 넓다', 9.5, MUTED, 'start')
            b += T(x1 + bw + 8, top + 17, '전도띠', 9.5, MUTED, 'start', 700)
            b += T(x1 + bw + 8, 145, '원자가 띠', 9.5, '#24407a', 'start', 700)
            if k == 1:
                for ex in (x1 + 14, x1 + 40, x1 + 62):
                    b += edot(ex, top + 22) + hdot(ex, 132)
                b += T(x0 + W / 2, 40, '상온에서도 일부 전자가', 9, MUTED) + T(x0 + W / 2, 52, '전도띠로 올라간다', 9, MUTED)
        b += T(x0 + W / 2, 192, caps[k], 11, INK, weight=700)
        b += T(x0 + W / 2, 207, exs[k], 9, MUTED)
    return svg(640, 212, b)


def fig_ex_bands():
    """예제: 세 물질 A, B, C의 에너지띠(이름은 밝히지 않음)"""
    b = ''
    W = 102
    cfg = (('A', 'semi'), ('B', 'metal'), ('C', 'ins'))
    for k, (name, kind) in enumerate(cfg):
        x0 = 2 + k * (W + 6)
        x1, bw = x0 + 16, 70
        if kind == 'metal':
            b += band(x1, 40, bw, 92, 0.5, 10)
        else:
            top = 70 if kind == 'semi' else 16
            b += band(x1, top, bw, 24, 0.0, 5) + band(x1, 108, bw, 24, 1.0, 5)
            if kind == 'semi':
                for ex in (x1 + 14, x1 + 35, x1 + 56):
                    b += edot(ex, top + 19) + hdot(ex, 113)
        b += T(x1 + bw / 2, 152, name, 12, INK, weight=700)
    b += e_axis(6, 132, 22, '', 9)
    return svg(324, 160, b)


# ── 2. 반도체: 순수 반도체와 불순물 반도체 ─────────────────
def fig_silicon():
    b = ''
    b += panel(4, 4, 312, 186)
    b += lattice(132, 96, 52)
    b += T(250, 74, '원자가 전자', 9.5, INK, 'start', 700) + T(250, 88, '4개씩', 9.5, INK, 'start', 700)
    b += T(250, 106, '이웃 원자와', 9, MUTED, 'start') + T(250, 119, '전자 2개씩', 9, MUTED, 'start')
    b += T(250, 132, '나누어 결합', 9, MUTED, 'start')
    b += T(160, 208, '(가) 순수한 규소 결정', 11, INK, weight=700)
    b += panel(324, 4, 312, 186)
    cx, cy = 444, 96
    b += lattice(cx, cy, 52, holes=(((1, 1), 'r'),))
    hx, hy = cx + 26 + 5.98, cy + 5.75
    # 떨어져 나간 전자: 결합 사이의 빈 곳에서 자유롭게 움직인다
    ex, ey = cx + 26, cy - 28
    b += electron(ex, ey, 7)
    b += arrow(hx - 2, hy - 13, ex + 1, ey + 10, BLUE, 1.3, 6)
    b += T(560, 40, '자유 전자', 10, BLUE, 'start', 700) + line(557, 37, ex + 8, ey - 4, BLUE, 1, '3 2')
    b += T(560, 122, '양공', 10, RED, 'start', 700) + line(557, 119, hx + 6, hy + 2, RED, 1, '3 2')
    b += T(560, 74, '열·빛 에너지를', 9, MUTED, 'start') + T(560, 87, '받으면', 9, MUTED, 'start')
    b += T(480, 208, '(나) 전자가 결합에서 떨어져 나간 모습', 11, INK, weight=700)
    return svg(640, 214, b)


def fig_doping():
    b = ''
    # (가) n형
    b += rect(4, 4, 312, 186, '#f3f7fe', '#c9d6ee', 6, 1)
    b += lattice(132, 96, 52, center='P')
    ex, ey = 152, 70
    b += electron(ex, ey, 7)
    b += T(250, 58, '남는 전자', 10, BLUE, 'start', 700) + line(247, 55, ex + 8, ey - 3, BLUE, 1, '3 2')
    b += T(250, 92, '인(P): 원자가', 9.5, INK, 'start', 700) + T(250, 106, '전자 5개', 9.5, INK, 'start', 700)
    b += T(250, 126, '결합하고 1개가', 9, MUTED, 'start') + T(250, 139, '남아 자유롭게', 9, MUTED, 'start')
    b += T(250, 152, '움직인다', 9, MUTED, 'start')
    b += T(160, 208, '(가) n형 반도체: 규소 + 인(P)', 11, N_LINE, weight=700)
    # (나) p형
    b += rect(324, 4, 312, 186, '#fef5f4', '#efcdc9', 6, 1)
    b += lattice(452, 96, 52, center='B', holes=(((1, 1), 'r'),))
    hx, hy = 452 + 26 + 5.98, 96 + 5.75
    b += T(570, 58, '양공', 10, RED, 'start', 700) + line(567, 55, hx + 5, hy - 5, RED, 1, '3 2')
    b += T(570, 92, '붕소(B):', 9.5, INK, 'start', 700) + T(570, 106, '원자가', 9.5, INK, 'start', 700)
    b += T(570, 120, '전자 3개', 9.5, INK, 'start', 700)
    b += T(570, 140, '결합 하나에', 9, MUTED, 'start') + T(570, 153, '빈자리', 9, MUTED, 'start')
    b += T(480, 208, '(나) p형 반도체: 규소 + 붕소(B)', 11, P_LINE, weight=700)
    return svg(640, 214, b)


# ── 3. p-n 접합 다이오드 ─────────────────────────────────
def fig_pn():
    b = ''
    b += panel(4, 4, 392, 150)
    x, y, w, h = 30, 44, 340, 66
    hs = [p for p in _scatter(x + 8, x + w / 2 - 34, y + 6, y + h - 6, 12, 1)]
    es = [p for p in _scatter(x + w / 2 + 34, x + w - 8, y + 6, y + h - 6, 12, 2)]
    b += pn_block(x, y, w, h, x + w / 2 - 26, x + w / 2 + 26, hs, es, labels=False)
    b += T(x + w / 4, y - 9, 'p형: 양공이 많다', 10.5, P_LINE, weight=700)
    b += T(x + 3 * w / 4, y - 9, 'n형: 전자가 많다', 10.5, N_LINE, weight=700)
    b += T(x + w / 2, y + h + 18, '접합면 근처: 전자와 양공이 만나 사라져', 9.5, MUTED)
    b += T(x + w / 2, y + h + 31, '전하를 옮길 것이 없다', 9.5, MUTED)
    b += T(200, 172, '(가) p-n 접합', 11, INK, weight=700)
    # (나) 기호와 실제 모습
    b += panel(404, 4, 232, 150)
    b += diode_sym(424, 616, 50, 22)
    b += T(470, 34, 'p형', 10.5, P_LINE, weight=700) + T(572, 34, 'n형', 10.5, N_LINE, weight=700)
    b += arrow(470, 76, 572, 76, ORANGE, 2.2, 9) + T(521, 92, '전류가 흐르는 방향', 9.5, '#a35a12', weight=700)
    # 실제 다이오드
    b += line(424, 124, 480, 124, '#9aa3b5', 2) + line(564, 124, 616, 124, '#9aa3b5', 2)
    b += rect(480, 114, 84, 20, '#2f3442', 'none', 9, 0) + rect(546, 114, 8, 20, '#d8dde6', 'none', 0, 0)
    b += T(550, 146, '띠 = n형 쪽', 9, MUTED, weight=700)
    b += T(520, 172, '(나) 다이오드 기호와 실제 모습', 11, INK, weight=700)
    return svg(640, 178, b)


def _hill(x1, x2, yb, height, e_n=4, jump=False, label=None):
    """접합면을 지나는 전자의 에너지(전도띠 아래끝). p형 쪽이 height만큼 높다."""
    m = (x1 + x2) / 2
    pts = []
    for k in range(61):
        xx = x1 + (x2 - x1) * k / 60
        t = (xx - m) / 18
        yy = yb - height / (1 + math.exp(4 * t))
        pts.append((xx, yy))
    b = pl(pts, INK, 1.6)
    for k in range(e_n):
        b += edot(m + 30 + 14 * k, yb - 4.5, 3.6)
    if jump:
        b += f'<path d="M{m + 30},{yb - 10} Q {m},{yb - height - 26} {m - 34},{yb - height - 6}" fill="none" stroke="{BLUE}" stroke-width="1.3" stroke-dasharray="4 3"/>'
        b += arrow(m - 26, yb - height - 10, m - 35, yb - height - 6, BLUE, 1.3, 6)
    b += T(x1 - 4, yb - height + 4, 'p', 9.5, P_LINE, 'end', 700) + T(x2 + 4, yb + 4, 'n', 9.5, N_LINE, 'start', 700)
    if label:
        b += T(m, yb + 18, label, 9, MUTED)
    return b


def fig_bias():
    b = ''
    for k in range(2):
        x0 = 4 + k * 320
        fwd = (k == 0)
        b += panel(x0, 4, 312, 252)
        x, y, w, h = x0 + 66, 34, 180, 46
        m = x + w / 2
        if fwd:
            hs = _scatter(x + 30, m - 4, y + 6, y + h - 6, 6, 3)
            es = _scatter(m + 4, x + w - 30, y + 6, y + h - 6, 6, 4)
            b += pn_block(x, y, w, h, m - 3, m + 3, hs, es)
            b += arrow(x + 8, y + h / 2, x + 24, y + h / 2, RED, 1.8, 7) + arrow(x + w - 8, y + h / 2, x + w - 24, y + h / 2, BLUE, 1.8, 7)
        else:
            hs = _scatter(x + 6, m - 40, y + 6, y + h - 6, 6, 3)
            es = _scatter(m + 40, x + w - 6, y + 6, y + h - 6, 6, 4)
            b += pn_block(x, y, w, h, m - 36, m + 36, hs, es)
            b += arrow(m - 40, y + h + 9, m - 62, y + h + 9, RED, 1.6, 6) + arrow(m + 40, y + h + 9, m + 62, y + h + 9, BLUE, 1.6, 6)
        # 회로
        yb = 138
        b += wire((x, y + h / 2), (x0 + 30, y + h / 2), (x0 + 30, yb), (x0 + 282, yb), (x0 + 282, y + h / 2), (x + w, y + h / 2))
        b += rect(x0 + 102, yb - 14, 16, 28, '#fbfcfe', 'none', 0, 0)
        b += battery_h(x0 + 110, yb, plus_left=fwd)
        b += T(x0 + 98 if fwd else x0 + 122, yb - 18, '+', 12, RED, weight=700)
        b += T(x0 + 122 if fwd else x0 + 98, yb - 18, '−', 12, BLUE, weight=700)
        b += rect(x0 + 205, yb - 12, 24, 24, '#fbfcfe', 'none', 0, 0)
        b += bulb(x0 + 217, yb, 11, 0.8 if fwd else 0.0)
        if fwd:
            b += cur(x0 + 30, yb - 30, x0 + 30, y + h / 2 + 22)
            b += T(x0 + 156, yb + 32, '전류가 잘 흐른다', 10, '#a35a12', weight=700)
        else:
            b += T(x0 + 156, yb + 32, '전류가 거의 흐르지 않는다', 10, MUTED, weight=700)
        # 에너지 언덕
        b += _hill(x0 + 90, x0 + 230, 232, 14 if fwd else 46, jump=fwd)
        b += T(x0 + 20, 196, '전자의', 8.5, MUTED, 'start') + T(x0 + 20, 207, '에너지', 8.5, MUTED, 'start')
        b += T(x0 + 252, 214 if fwd else 196, '언덕이 낮아져' if fwd else '언덕이 높아져', 9, INK, 'start', 700)
        b += T(x0 + 252, 227 if fwd else 209, '넘어간다' if fwd else '넘지 못한다', 9, INK, 'start', 700)
        b += T(x0 + 156, 274, '(가) 순방향: p형에 (+)극' if fwd else '(나) 역방향: p형에 (−)극', 11, INK, weight=700)
    return svg(640, 280, b)


def fig_rectify():
    b = ''
    b += panel(4, 4, 250, 150)
    # 회로: 왼쪽 교류 전원, 위 다이오드, 오른쪽 전구
    b += wire((40, 70), (40, 30), (100, 30))
    b += diode_sym(100, 156, 30, 18)
    b += wire((156, 30), (214, 30), (214, 66))
    b += bulb(214, 80, 11, 0.6) + wire((214, 94), (214, 130), (40, 130), (40, 92))
    b += ac_source(40, 81, 12)
    b += T(128, 52, '다이오드', 9.5, INK, weight=700) + T(184, 84, '전구', 9.5, INK, 'end', 700)
    b += T(58, 112, '교류 전원', 9.5, INK, 'start', 700)
    b += T(129, 174, '(가) 다이오드를 연결한 회로', 11, INK, weight=700)
    # 그래프
    b += panel(262, 4, 374, 150)
    gx, gw = 312, 290

    def graph(oy, amp, half, color, label):
        g = line(gx, oy, gx + gw + 8, oy, MUTED, 1) + arrow(gx, oy + amp + 6, gx, oy - amp - 10, MUTED, 1, 6)
        g += T(gx + gw + 10, oy + 14, '시간', 8.5, MUTED, 'end')
        pts = []
        for i in range(241):
            t = i / 240 * 2.0          # 두 주기
            v = math.sin(2 * math.pi * t)
            if half:
                v = max(0.0, v)
            pts.append((gx + gw * i / 240, oy - amp * v))
        g += pl(pts, color, 2)
        g += T(gx - 8, oy - amp - 2, label, 9.5, INK, 'end', 700)
        return g
    b += graph(46, 24, False, TEAL, '')
    b += T(gx + 6, 18, '전원의 전압', 9.5, TEAL, 'start', 700)
    b += graph(122, 24, True, ORANGE, '')
    b += T(gx + 6, 94, '전구에 흐르는 전류', 9.5, '#a35a12', 'start', 700)
    b += T(gx + gw * 0.375, 140, '흐르지 않는다', 8.5, MUTED) + T(gx + gw * 0.875, 140, '흐르지 않는다', 8.5, MUTED)
    b += T(449, 174, '(나) 전압과 전류', 11, INK, weight=700)
    return svg(640, 180, b)


# ── 4. 빛을 내고 받는 반도체 ─────────────────────────────
def fig_led():
    b = ''
    b += panel(4, 4, 312, 176)
    # 띠: 왼쪽 p형, 오른쪽 n형 (순방향 전압이 걸린 모습)
    x1, x2 = 36, 296
    b += band(x1, 44, x2 - x1, 26, 0.0, 5) + band(x1, 118, x2 - x1, 26, 1.0, 5)
    b += T(x1 + 6, 61, '전도띠', 9, MUTED, 'start', 700) + T(x1 + 6, 139, '원자가 띠', 9, '#24407a', 'start', 700)
    for ex in (192, 212, 232, 252, 272):
        b += edot(ex, 64)
    for hx in (80, 100, 120):
        b += hdot(hx, 124)
    b += arrow(186, 58, 176, 58, BLUE, 1.4, 6) + arrow(126, 130, 136, 130, RED, 1.4, 6)
    # 전자가 양공으로 떨어지며 빛을 낸다
    b += edot(156, 64) + hdot(156, 124)
    b += arrow(156, 69, 156, 118, INK, 1.6, 7)
    b += photon(162, 96, 216, 96, 9, wl_color(620), 4.2, 1.8)
    b += T(222, 100, '빛', 10, '#c0392b', 'start', 700)
    b += T(70, 100, '띠 간격', 9, MUTED, 'start', 700)
    b += darrow(112, 71, 117, MUTED, 1.1, 5)
    b += T(92, 34, 'p형 쪽', 10, P_LINE, weight=700) + T(236, 34, 'n형 쪽', 10, N_LINE, weight=700)
    b += line(166, 24, 166, 170, '#c3c9d4', 1, '3 3')
    b += T(160, 198, '(가) 전자가 양공과 만나며 빛을 낸다', 11, INK, weight=700)
    # (나) 띠 간격과 빛의 색
    b += panel(324, 4, 312, 176)
    cfg = (('빨강 LED', 620, 38, '약 2.0 eV'), ('초록 LED', 530, 46, '약 2.3 eV'), ('파랑 LED', 460, 54, '약 2.7 eV'))
    for k, (name, lam, gap, ev) in enumerate(cfg):
        cx = 380 + k * 96
        vb = 126
        b += band(cx - 26, vb, 52, 16, 1.0, 3) + band(cx - 26, vb - gap - 16, 52, 16, 0.0, 3)
        b += arrow(cx - 8, vb - gap - 4, cx - 8, vb + 2, INK, 1.3, 6)
        b += photon(cx - 4, vb - gap / 2 - 2, cx + 30, vb - gap / 2 - 2 - 14, 9 * lam / 620, wl_color(lam), 3.6, 1.7)
        b += T(cx, 160, name, 9.5, INK, weight=700) + T(cx, 173, ev, 9, MUTED)
    b += arrow(354, 24, 600, 24, MUTED, 1.2, 7)
    b += T(477, 18, '띠 간격이 클수록 파장이 짧은 빛', 9, MUTED, weight=700)
    b += T(480, 198, '(나) 띠 간격과 빛의 색', 11, INK, weight=700)
    return svg(640, 204, b)


def fig_solar():
    b = ''
    b += panel(4, 4, 400, 196)
    x, w = 64, 226
    ny, nh, py, ph = 66, 28, 94, 62
    b += rect(x, ny, w, nh, N_FILL, 'none', 0, 0) + rect(x, py, w, ph, P_FILL, 'none', 0, 0)
    b += line(x, py, x + w, py, MUTED, 1.2) + rect(x, ny, w, nh + ph, 'none', INK, 2, 1.3)
    b += T(x + w + 8, ny + 18, 'n형', 10.5, N_LINE, 'start', 700) + T(x + w + 8, py + 36, 'p형', 10.5, P_LINE, 'start', 700)
    # 위 전극(가는 띠)과 아래 전극
    for gx in (x + 28, x + 104, x + 180):
        b += rect(gx, ny - 6, 10, 6, '#8a94a6', 'none', 1, 0)
    b += rect(x, py + ph, w, 7, '#8a94a6', 'none', 0, 0)
    # 햇빛
    for sx in (x + 50, x + 126, x + 202):
        b += photon(sx - 26, 14, sx, py - 2, 8, '#e0a800', 3.4, 1.7)
    b += T(x + 2, 24, '햇빛', 10, '#a87b00', 'start', 700)
    # 접합면에서 생긴 전자와 양공이 갈라진다
    for sx in (x + 66, x + 142, x + 218 - 12):
        b += electron(sx, py - 9, 5.5) + hole(sx, py + 11, 5.5)
    for sx in (x + 66, x + 142, x + 206):
        b += arrow(sx - 10, py - 8, sx - 10, ny + 6, BLUE, 1.4, 6) + arrow(sx - 10, py + 10, sx - 10, py + 32, RED, 1.4, 6)
    # 바깥 회로
    xb = 364
    b += wire((x + w - 18, ny - 6), (x + w - 18, 38), (xb, 38), (xb, 74))
    b += bulb(xb, 88, 11, 0.6)
    b += wire((xb, 102), (xb, py + ph + 18), (x + w / 2, py + ph + 18), (x + w / 2, py + ph + 7))
    b += cur(xb, py + ph + 4, xb, 118)
    b += T(xb, 126 - 70, '', 9, INK)
    b += T(xb + 4, 136, '전구', 9.5, INK, 'start', 700)
    b += T(x - 6, ny + 18, '(−)극', 9.5, BLUE, 'end', 700) + T(x - 6, py + 36, '(+)극', 9.5, RED, 'end', 700)
    b += T(204, 218, '(가) 태양 전지의 구조', 11, INK, weight=700)
    # (나) 에너지띠로 본 모습
    b += panel(412, 4, 224, 196)
    x1, x2 = 452, 620
    b += band(x1, 44, x2 - x1, 26, 0.0, 5) + band(x1, 130, x2 - x1, 26, 1.0, 5)
    b += T(x1 + 4, 40, '전도띠', 9, MUTED, 'start', 700) + T(x1 + 4, 172, '원자가 띠', 9, '#24407a', 'start', 700)
    b += photon(418, 110, 520, 110, 8, '#e0a800', 3.4, 1.7)
    b += T(426, 100, '빛', 10, '#a87b00', 'start', 700)
    b += hdot(530, 136) + edot(530, 64)
    b += arrow(530, 128, 530, 70, INK, 1.5, 7)
    b += T(540, 96, '전자가 전도띠로', 9, INK, 'start', 700) + T(540, 108, '올라가고 양공이', 9, INK, 'start', 700)
    b += T(540, 120, '남는다', 9, INK, 'start', 700)
    b += T(524, 218, '(나) 에너지띠로 본 모습', 11, INK, weight=700)
    return svg(640, 224, b)


# ── 문제 그림 ─────────────────────────────────────────────
def fig_ex_circuit():
    """예제: 전지, 전구 R, 두 가지(다이오드 D₁ + 전구 P, 다이오드 D₂ + 전구 Q)"""
    b = ''
    yt, yb = 24, 156
    xl, xa, xb = 34, 170, 262
    b += wire((xl, 78), (xl, yt), (xb, yt), (xb, 58))
    b += wire((xa, yt), (xa, 58))
    b += diode_sym_v(xa, 58, 92, 16, down=True) + diode_sym_v(xb, 58, 92, 16, down=False)
    b += wire((xa, 92), (xa, 108)) + wire((xb, 92), (xb, 108))
    b += bulb(xa, 120, 11) + bulb(xb, 120, 11)
    b += wire((xa, 132), (xa, yb)) + wire((xb, 132), (xb, yb), (xl, yb), (xl, 102))
    b += battery_v(xl, 90, plus_top=True)
    b += T(xl - 18, 78, '+', 12, RED, weight=700) + T(xl - 18, 108, '−', 12, BLUE, weight=700)
    b += bulb(102, yt, 11) + T(102, yt + 26, 'R', 11, INK, weight=700)
    b += T(xa - 14, 79, 'D₁', 10.5, INK, 'end', 700) + T(xb + 14, 79, 'D₂', 10.5, INK, 'start', 700)
    b += T(xa - 16, 124, 'P', 11, INK, 'end', 700) + T(xb + 16, 124, 'Q', 11, INK, 'start', 700)
    return svg(300, 166, b)


def fig_ex_pn():
    """예제: 반도체 X, Y를 접합한 다이오드와 전지, 전구(켜짐)"""
    b = ''
    x, y, w, h = 70, 14, 180, 40
    m = x + w / 2
    b += rect(x, y, m - x, h, '#eef0f4', 'none', 0, 0) + rect(m, y, x + w - m, h, '#eef0f4', 'none', 0, 0)
    b += line(m, y, m, y + h, MUTED, 1.2) + rect(x, y, w, h, 'none', INK, 2, 1.3)
    b += T((x + m) / 2, y + h / 2 + 5, 'X', 13, INK, weight=700) + T((m + x + w) / 2, y + h / 2 + 5, 'Y', 13, INK, weight=700)
    yb = 96
    b += wire((x, y + h / 2), (34, y + h / 2), (34, yb), (286, yb), (286, y + h / 2), (x + w, y + h / 2))
    b += rect(102, yb - 14, 16, 28, '#fff', 'none', 0, 0) + battery_h(110, yb, plus_left=True)
    b += T(98, yb - 18, '+', 12, RED, weight=700) + T(122, yb - 18, '−', 12, BLUE, weight=700)
    b += rect(205, yb - 12, 24, 24, '#fff', 'none', 0, 0) + bulb(217, yb, 11, 0.7)
    return svg(320, 128, b)


def fig_q_bands_t():
    """마무리 문제: 같은 반도체의 낮은 온도와 높은 온도의 에너지띠"""
    b = ''
    for k, (name, n) in enumerate((('(가)', 1), ('(나)', 4))):
        x0 = 6 + k * 150
        x1, bw = x0 + 22, 96
        b += band(x1, 22, bw, 24, 0.0, 5) + band(x1, 90, bw, 24, 1.0, 5)
        xs = [x1 + 12 + i * (bw - 24) / 3 for i in range(4)][:n] if n > 1 else [x1 + bw / 2]
        for ex in xs:
            b += edot(ex, 41) + hdot(ex, 95)
        b += T(x1 + bw / 2, 136, name, 11.5, INK, weight=700)
    return svg(300, 142, b)


def fig_q_dope():
    """마무리 문제: 규소에 원소 X, Y를 넣은 결정의 일부"""
    b = ''
    b += rect(4, 4, 196, 166, '#fbfcfe', '#d5dbe6', 6, 1)
    b += _mini_lattice(102, 84, 'X', hole_=True)
    b += T(102, 186, '(가)', 11, INK, weight=700)
    b += rect(212, 4, 196, 166, '#fbfcfe', '#d5dbe6', 6, 1)
    b += _mini_lattice(310, 84, 'Y', extra=True)
    b += T(310, 186, '(나)', 11, INK, weight=700)
    return svg(412, 192, b)


def _mini_lattice(cx, cy, name, hole_=False, extra=False, sp=46):
    """중심 원자만 이름을 바꾼 작은 결정(문제용). 이름 글자 원자는 흰색."""
    b = ''
    r = 12
    pts = [(cx + sp * i, cy + sp * j) for j in (-1, 0, 1) for i in (-1, 0, 1)]
    for (x, y) in pts:
        if x < cx + sp:
            b += line(x, y, x + sp, y, BOND, 1.3)
        if y < cy + sp:
            b += line(x, y, x, y + sp, BOND, 1.3)
    for (x, y) in pts:
        if x < cx + sp:
            mx, my = x + sp / 2, y
            if hole_ and (x, y) == (cx, cy):
                b += edot(mx, my - 4.3, 3) + hole(mx, my + 5.2, 4.8)
            else:
                b += edot(mx, my - 4.3, 3) + edot(mx, my + 4.3, 3)
        if y < cy + sp:
            mx, my = x, y + sp / 2
            b += edot(mx - 4.3, my, 3) + edot(mx + 4.3, my, 3)
    for (x, y) in pts:
        if (x, y) == (cx, cy):
            b += circle(x, y, r, '#fff', INK, 1.4) + T(x, y + 4.2, name, 11, INK, weight=700)
        else:
            b += atom(x, y, 'Si', r)
    if extra:
        b += electron(cx + 20, cy - 24, 6)
    return b


def led_sym_v(x, y1, y2, size=16, down=True, color=INK):
    """세로 도선 위의 발광 다이오드 기호(다이오드 기호 + 바깥으로 나가는 작은 화살표 두 개)"""
    b = diode_sym_v(x, y1, y2, size, color, down)
    m = (y1 + y2) / 2
    for dy in (-5, 3):
        b += arrow(x + 10, m + dy, x + 20, m + dy - 7, color, 1.1, 4.5)
    return b


def fig_q_led_ac():
    """마무리 문제: 교류 전원에 서로 반대 방향으로 연결한 LED A, B"""
    b = ''
    yt, yb = 26, 150
    xs, xa, xb = 36, 150, 232
    b += ac_source(xs, 88, 13)
    b += wire((xs, 75), (xs, yt), (xb, yt), (xb, 60)) + wire((xa, yt), (xa, 60))
    b += led_sym_v(xa, 60, 116, 16, down=True) + led_sym_v(xb, 60, 116, 16, down=False)
    b += wire((xa, 116), (xa, yb)) + wire((xb, 116), (xb, yb), (xs, yb), (xs, 101))
    b += T(xa - 14, 92, 'A', 11.5, INK, 'end', 700) + T(xb - 14, 92, 'B', 11.5, INK, 'end', 700)
    b += T(xs + 20, 92, '교류', 9.5, MUTED, 'start') + T(xs + 20, 105, '전원', 9.5, MUTED, 'start')
    return svg(272, 160, b)
