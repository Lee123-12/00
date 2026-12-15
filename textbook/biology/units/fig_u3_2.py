"""Ⅲ-2 세포 분열과 생식세포 형성: 그림

색 약속: 염색체는 Ⅲ-1과 같이 아버지에게서 받은 것 PAT 파랑, 어머니에게서 받은 것 MAT 빨강으로 칠해
상동 염색체가 어디로 가는지 보이게 한다. 세포 CYTO·MEMB, 핵 NUC, 방추사 SPIN 회색 가는 선, 중심체 진회색 점.
시기 색: G1기 PH['G1'] 연초록, S기 연파랑, G2기 연노랑, 분열기(M기) 연빨강.
분열 종류 색: 체세포 분열 MIT_C 청록, 감수 1분열 M1_C 보라, 감수 2분열 M2_C 주황(이름표·그래프 띠).
DNA 상대량 그래프는 G1기 세포를 2로 놓고 파랑 선(DNA_C)으로 그린다.
그림 도구: chrom(세로 염색체, rep=복제됨), _ys(세로로 쌓는 동원체 위치), meta(중기 세포), ana_sis(후기: 염색 분체 분리),
ana_hom(후기: 상동 염색체 분리), telo(말기), cellrods(염색체가 든 세포), prophase(전기), interphase(간기),
_sector(세포 주기 띠), _dna_axes·_dna_line(DNA 상대량 그래프).
"""
import math
import random

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _lw
from units.fig_u3_1 import CHR, PAT, MAT, THEME, kchrom, rod, xchrom, _cellc, _cv

SPIN = '#a3abbb'
CENT = '#5b6578'
MIT_C = ('#dcefed', TEAL)
M1_C = ('#ece4f7', '#6a4ca3')
M2_C = ('#fde9d3', '#c46a1c')
PH = {'G1': ('#e3f1dc', '#4f8a3a'), 'S': ('#dbe6fb', BLUE), 'G2': ('#fbf0c9', '#a07a12'), 'M': ('#f9dada', RED)}
DNA_C = BLUE

SZ = {'L': (8, 11), 'S': (3.5, 6.5), 'M': (6, 8)}
W = 4.0


def n_(s=''):
    return f'{I("n")}{s}'


# ── 염색체와 세포 ─────────────────────────────────────────
def chrom(x, yc, k, c, rep=True, s=1.0, marks=()):
    """세로 염색체. (x, yc) = 동원체. rep=True면 복제된 염색체(두 염색 분체), False면 염색 분체 하나."""
    lp, lq = SZ[k]
    lp, lq = lp * s, lq * s
    L = lp + lq
    if rep:
        return kchrom(x, yc, L, lp / L, W * s, c, gap=0.4 * s, marks=marks)
    return rod(x, yc, lp, lq, W * s, c, marks=marks)


def cwidth(rep, s=1.0):
    return (2 * W + 0.4) * s if rep else W * s


def _ys(groups, cy, g=4, s=1.0):
    """세로로 쌓은 염색체 묶음들의 동원체 y. groups = [(종류, [색, ...]), ...]"""
    Ls = [(SZ[k][0] * s, SZ[k][1] * s) for k, _ in groups]
    H = sum(a + b for a, b in Ls) + g * (len(groups) - 1)
    y = cy - H / 2
    out = []
    for a, b in Ls:
        out.append(y + a)
        y += a + b + g
    return out


def _poles(cx, cy, r):
    return (cx - r + 7, cy), (cx + r - 7, cy)


def _cent(x, y):
    return circle(x, y, 2.0, CENT, 'none', 0)


def meta(cx, cy, r, groups, rep=True, s=1.0, g=4, spindle=True, gap=2.2):
    """중기 세포: 염색체(또는 2가 염색체)가 세포 가운데에 세로로 늘어선다. 방추사는 양극(왼쪽·오른쪽)에서 온다."""
    b = _cellc(cx, cy, r)
    (lx, ly), (rx, ry) = _poles(cx, cy, r)
    wd = cwidth(rep, s)
    for (k, cs), yc in zip(groups, _ys(groups, cy, g, s)):
        n = len(cs)
        tot = n * wd + (n - 1) * gap * s
        xs = [cx - tot / 2 + wd / 2 + i * (wd + gap * s) for i in range(n)]
        if spindle:
            b += line(lx, ly, xs[0] - wd / 2, yc, SPIN, 0.6) + line(rx, ry, xs[-1] + wd / 2, yc, SPIN, 0.6)
        for x, c in zip(xs, cs):
            b += chrom(x, yc, k, c, rep, s)
    if spindle:
        b += _cent(lx, ly) + _cent(rx, ry)
    return b


def ana_sis(cx, cy, r, groups, s=1.0, d=15, g=4):
    """후기(체세포 분열·감수 2분열): 한 염색체의 두 염색 분체가 나뉘어 양극으로 간다."""
    b = _cellc(cx, cy, r)
    (lx, ly), (rx, ry) = _poles(cx, cy, r)
    for (k, cs), yc in zip(groups, _ys(groups, cy, g, s)):
        c = cs[0]
        for sg, (px, py) in ((-1, (lx, ly)), (1, (rx, ry))):
            x = cx + sg * d
            b += line(px, py, x, yc, SPIN, 0.6) + chrom(x, yc, k, c, False, s)
    return b + _cent(lx, ly) + _cent(rx, ry)


def ana_hom(cx, cy, r, groups, s=1.0, d=12, g=4):
    """감수 1분열 후기: 2가 염색체를 이루던 상동 염색체가 나뉘어 양극으로 간다(염색 분체는 붙은 채로)."""
    b = _cellc(cx, cy, r)
    (lx, ly), (rx, ry) = _poles(cx, cy, r)
    wd = cwidth(True, s)
    for (k, (cl, cr)), yc in zip(groups, _ys(groups, cy, g, s)):
        for sg, c, (px, py) in ((-1, cl, (lx, ly)), (1, cr, (rx, ry))):
            x = cx + sg * (d + wd / 2)
            b += line(px, py, x - sg * wd / 2, yc, SPIN, 0.6) + chrom(x, yc, k, c, True, s)
    return b + _cent(lx, ly) + _cent(rx, ry)


def _pinch(cx, cy, r, d, sw=1.5):
    """세포질 분열 중인 세포: 두 원을 겹쳐 가운데가 잘록한 모양."""
    b = circle(cx - d, cy, r, CYTO, MEMB, sw * 2) + circle(cx + d, cy, r, CYTO, MEMB, sw * 2)
    return b + circle(cx - d, cy, r, CYTO, 'none', 0) + circle(cx + d, cy, r, CYTO, 'none', 0)


def row(cx, cy, items, rep=False, s=1.0, gap=3.0):
    """염색체를 가로로 나란히 놓는다. items = [(종류, 색)]. 동원체 높이는 염색체 길이에 맞춰 가운데를 맞춘다."""
    wd = cwidth(rep, s)
    tot = len(items) * wd + (len(items) - 1) * gap
    b = ''
    for i, (k, c) in enumerate(items):
        lp, lq = SZ[k]
        x = cx - tot / 2 + wd / 2 + i * (wd + gap)
        b += chrom(x, cy + (lp - lq) / 2 * s, k, c, rep, s)
    return b


def telo(cx, cy, r, d, left, right, rep=False, s=1.0):
    """말기: 양극에 모인 염색체 둘레에 핵막이 다시 생기고 세포질이 나뉜다."""
    b = _pinch(cx, cy, r, d)
    for sg, items in ((-1, left), (1, right)):
        x = cx + sg * (d + 2)
        b += ellipse(x, cy, r * 0.62, r * 0.6, NUC[0], NUC[1], 0.9, dash='3 2')
        b += row(x, cy, items, rep, s, 1.6)
    return b


def cellrods(cx, cy, r, items, rep=False, s=1.0, nucleus=True, gap=2.4):
    """염색체가 든 세포(간기 앞뒤의 딸세포·생식세포). 핵 안에 염색체를 나란히 그린다."""
    b = _cellc(cx, cy, r)
    if nucleus:
        b += ellipse(cx, cy, r * 0.66, r * 0.64, NUC[0], NUC[1], 0.9)
    return b + row(cx, cy, items, rep, s, gap)


def _chromatin(cx, cy, rx, ry, seed, n=7, c=CHR[1]):
    rng = random.Random(seed)
    b = ''
    for _ in range(n):
        x, y = cx + rng.uniform(-rx * 0.5, rx * 0.5), cy + rng.uniform(-ry * 0.5, ry * 0.5)
        pts = []
        for _ in range(6):
            pts.append((x, y))
            x = max(cx - rx * 0.8, min(cx + rx * 0.8, x + rng.uniform(-6, 6)))
            y = max(cy - ry * 0.8, min(cy + ry * 0.8, y + rng.uniform(-5, 5)))
        b += smooth(pts, 'none', c, 0.8, closed=False)
    return b


def interphase(cx, cy, r, seed=3):
    b = _cellc(cx, cy, r)
    b += ellipse(cx, cy, r * 0.58, r * 0.54, NUC[0], NUC[1], 1.0)
    return b + _chromatin(cx, cy, r * 0.58, r * 0.54, seed)


def prophase(cx, cy, r, spots, s=1.0):
    """전기: 응축된 X자 염색체, 핵막이 사라지는 중(점선). spots = [(dx, dy, 종류, 색, 돌림)]"""
    b = _cellc(cx, cy, r) + ellipse(cx, cy, r * 0.7, r * 0.66, 'none', NUC[1], 0.9, dash='3 3')
    for dx, dy, k, c, rot in spots:
        lp, lq = SZ[k]
        b += xchrom(cx + dx, cy + dy, lp * s * 0.95, lq * s * 0.95, W * s * 0.95, c, 12, 0.8, rot)
    return b


def _lab(x, y, name, desc, color=INK, size=10):
    b = T(x, y, name, size, color, weight=700)
    for i, dline in enumerate(desc.split('|') if desc else []):
        b += T(x, y + 13 + i * 12, dline, 8.8, MUTED)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('세포 주기와 체세포 분열', [['간기(G1기·S기·G2기)', '분열기'], ['염색 분체 분리', '2n → 2n']]),
    ('생식세포 형성', [['감수 1분열', '2가 염색체'], ['감수 2분열', '2n → n']]),
    ('연속성과 다양성', [['수정', '염색체 수 유지'], ['상동 염색체 분리', '2ⁿ가지 조합']]),
]


def _mtext(s):
    """개념 지도 글자 속 n을 기울임꼴로."""
    return s.replace('2n', f'2{I("n")}').replace('→ n', f'→ {I("n")}').replace('2ⁿ', f'2<tspan dy="-4" font-size="7">{I("n")}</tspan><tspan dy="4">​</tspan>')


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
                b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, THEME[0], THEME[1], 11, 0.9) + T(cx + cw / 2, y + 15, _mtext(s), 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, THEME[1], 2, 8)
    b += T(650, 113, '생식세포 형성과 수정으로 생기는 유전적 다양성은 Ⅲ-3에서 배울 생물 진화의 바탕이 된다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 그림 1: 세포 주기와 DNA 상대량 ──────────────────────────
def _pt(cx, cy, r, a):
    t = math.radians(a - 90)
    return cx + r * math.cos(t), cy + r * math.sin(t)


def _sector(cx, cy, r1, r2, a0, a1, fill, stroke, sw=1.2):
    """세포 주기 띠 한 칸. 각도는 위(12시)에서 시계 방향."""
    x0, y0 = _pt(cx, cy, r2, a0)
    x1, y1 = _pt(cx, cy, r2, a1)
    x2, y2 = _pt(cx, cy, r1, a1)
    x3, y3 = _pt(cx, cy, r1, a0)
    lg = 1 if a1 - a0 > 180 else 0
    d = (f'M{x0:.1f},{y0:.1f} A{r2},{r2} 0 {lg} 1 {x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f} '
         f'A{r1},{r1} 0 {lg} 0 {x3:.1f},{y3:.1f} Z')
    return path(d, fill, stroke, sw)


CYCLE = (('G1', 0, 135, 'G1기'), ('S', 135, 245, 'S기'), ('G2', 245, 310, 'G2기'), ('M', 310, 360, 'M기'))


def cycle_ring(cx, cy, r1=34, r2=58, names=None, size=10.5):
    b = ''
    for key, a0, a1, name in CYCLE:
        c = PH[key]
        b += _sector(cx, cy, r1, r2, a0, a1, c[0], c[1])
        tx, ty = _pt(cx, cy, (r1 + r2) / 2, (a0 + a1) / 2)
        lab = (names or {}).get(key, name)
        b += T(tx, ty + size * 0.36, lab, size, c[1], weight=700)
    return b


def fig_cycle():
    b = ''
    cx, cy = 92, 86
    b += cycle_ring(cx, cy)
    b += T(cx, cy - 3, '세포', 10.5, INK, weight=700) + T(cx, cy + 11, '주기', 10.5, INK, weight=700)
    # 바깥 호: 간기, 분열기
    b += arc_arrow(cx, cy, 66, -86, 216, MUTED, 1.3, 7)
    b += T(*_pt(cx, cy, 80, 120), '간기', 10.5, INK, 'start', 700)
    b += _cv(*_pt(cx, cy, 58, 335), cx - 52, cy - 66, '분열기', 10.5, INK, weight=700)
    # 오른쪽: 세포 1개당 DNA 상대량
    x0, y0, w, h = 236, 24, 380, 112
    bands = (('G1', 0, 0.28), ('S', 0.28, 0.5), ('G2', 0.5, 0.66), ('M', 0.66, 0.86), ('G1', 0.86, 1.0))
    for key, t0, t1 in bands:
        b += rect(f'{x0 + t0 * w:.1f}', y0, f'{(t1 - t0) * w:.1f}', h, PH[key][0], 'none', 0, 0)
    b += _dna_axes(x0, y0, w, h, (2, 4), '세포 1개당 DNA 상대량', '시간')
    ys = lambda v: y0 + h - v / 4.6 * h  # noqa: E731
    pts = [(x0, ys(2)), (x0 + 0.28 * w, ys(2)), (x0 + 0.5 * w, ys(4)), (x0 + 0.84 * w, ys(4)), (x0 + 0.86 * w, ys(2)), (x0 + w, ys(2))]
    b += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), 'none', DNA_C, 2.2)
    for key, t0, t1 in bands:
        nm = {'G1': 'G1기', 'S': 'S기', 'G2': 'G2기', 'M': '분열기'}[key]
        b += T(x0 + (t0 + t1) / 2 * w, y0 + h + 13, nm, 9.5, PH[key][1], weight=700)
    b += T(x0 + 0.39 * w, ys(4) - 8, 'DNA 복제', 9, DNA_C, weight=700)
    b += T(x0 + 0.86 * w + 4, ys(3) + 3, '딸세포로 나뉨', 9, DNA_C, 'start', 700)
    b += T(x0 + 0.93 * w, y0 + h + 26, '(딸세포)', 8.5, MUTED)
    return svg(650, 166, b)


def _dna_axes(x0, y0, w, h, ticks, yl, xl, vmax=4.6, size=9):
    oy = y0 + h
    b = arrow(x0, oy, x0, y0 - 8, INK, 1.1, 6) + arrow(x0, oy, x0 + w + 8, oy, INK, 1.1, 6)
    b += T(x0 - 4, y0 - 12, yl, size, MUTED, 'start') + T(x0 + w + 8, oy + 13, xl, size, MUTED, 'end')
    b += T(x0 - 5, oy + 4, '0', 8.5, MUTED, 'end')
    for v in ticks:
        y = oy - v / vmax * h
        b += line(x0 - 3, y, x0, y, INK, 1) + T(x0 - 5, y + 3.5, str(v), 8.5, MUTED, 'end')
        b += line(x0, y, x0 + w, y, '#c9ced8', 0.6, '2 3')
    return b


# ── 그림 2: 체세포 분열 과정 ────────────────────────────────
G4 = [('L', [PAT]), ('S', [MAT]), ('L', [MAT]), ('S', [PAT])]
D4 = [('L', PAT), ('L', MAT), ('S', PAT), ('S', MAT)]


def fig_mitosis():
    b = ''
    cy, r = 60, 38
    xs = (42, 142, 242, 342, 458, 590)
    b += interphase(xs[0], cy, r, 7)
    b += prophase(xs[1], cy, r, ((-13, -11, 'L', PAT, -20), (12, -13, 'S', MAT, 30), (-10, 14, 'S', PAT, 70), (13, 11, 'L', MAT, 15)))
    b += meta(xs[2], cy, r, G4, True)
    b += ana_sis(xs[3], cy, r, G4)
    b += telo(xs[4], cy, 34, 19, D4, D4, False, 0.8)
    b += cellrods(xs[5] - 26, cy, 24, D4, False, 0.8, gap=1.6) + cellrods(xs[5] + 26, cy, 24, D4, False, 0.8, gap=1.6)
    ext = (r, r, r, r, 53, 50)
    for i in range(5):
        b += arrow(xs[i] + ext[i] + 4, cy, xs[i + 1] - ext[i + 1] - 4, cy, MUTED, 1.3, 6)
    labs = (('간기', 'DNA 복제'), ('전기', '염색체 응축,|핵막 사라짐'), ('중기', '염색체가|중앙에 배열'),
            ('후기', '염색 분체 분리'), ('말기', '핵막 생김,|세포질 분열'), ('딸세포 2개', f'2{n_()} = 4'))
    for x, (nm, ds) in zip(xs, labs):
        b += _lab(x, 116, nm, ds, MIT_C[1])
    return svg(650, 150, b)


# ── 그림 3: 감수 분열 과정 ──────────────────────────────────
G2V = [('L', [PAT, MAT]), ('S', [MAT, PAT])]      # 감수 1분열 중기: 2가 염색체 2개
LANE = ([('L', [PAT]), ('S', [MAT])], [('L', [MAT]), ('S', [PAT])])


def bivalent_pro(cx, cy, r):
    """감수 1분열 전기: 상동 염색체가 짝을 지어 2가 염색체를 이룬다."""
    b = _cellc(cx, cy, r) + ellipse(cx, cy, r * 0.7, r * 0.66, 'none', NUC[1], 0.9, dash='3 3')
    for (dx, dy, k, rot), cs in (((-9, -7, 'L', -18), (PAT, MAT)), ((10, 10, 'S', 35), (MAT, PAT))):
        lp, lq = SZ[k]
        t = math.radians(rot)
        ox, oy = 5.0 * math.cos(t), 5.0 * math.sin(t)
        for sg, c in ((-1, cs[0]), (1, cs[1])):
            b += xchrom(cx + dx + sg * ox, cy + dy + sg * oy, lp * 0.95, lq * 0.95, W * 0.9, c, 5, 0.8, rot)
    return b


def fig_meiosis():
    b = rect(0, 0, 346, 212, '#f7f3fc', 'none', 8, 0) + rect(352, 0, 298, 212, '#fdf6ee', 'none', 8, 0)
    b += T(10, 19, '감수 1분열', 12, M1_C[1], 'start', 700)
    b += T(82, 19, f'상동 염색체가 분리된다(2{n_()} → {n_()}).', 9.5, MUTED, 'start')
    b += T(362, 19, '감수 2분열', 12, M2_C[1], 'start', 700)
    b += T(434, 19, f'염색 분체가 분리된다({n_()} → {n_()}).', 9.5, MUTED, 'start')
    cy, r = 106, 36
    xs = (44, 130, 216, 302)
    b += interphase(xs[0], cy, r, 11)
    b += bivalent_pro(xs[1], cy, r)
    b += meta(xs[2], cy, r, G2V, True)
    b += ana_hom(xs[3], cy, r, G2V)
    for i in range(3):
        b += arrow(xs[i] + r + 3, cy, xs[i + 1] - r - 3, cy, MUTED, 1.3, 6)
    b += _cv(xs[2] - 2, cy - 14, xs[2] - 40, cy - 52, '2가 염색체', 9.5, M1_C[1], weight=700)
    labs = (('간기', 'DNA 복제'), ('전기', '2가 염색체 형성'), ('중기', '2가 염색체가|중앙에 배열'), ('후기', '상동 염색체 분리'))
    for x, (nm, ds) in zip(xs, labs):
        b += _lab(x, 160, nm, ds, M1_C[1])
    b += T(173, 202, f'(2{n_()} = 4인 동물)', 9, MUTED)
    # 감수 2분열: 위아래 두 줄
    r2, ly = 26, (62, 162)
    for lane, y in zip(LANE, ly):
        b += arrow(xs[3] + r + 2, cy + (y - cy) * 0.12, 398 - r2 - 3, y + (cy - y) * 0.3, MUTED, 1.3, 6)
        b += meta(398, y, r2, lane, True, 0.95)
        b += arrow(398 + r2 + 3, y, 478 - r2 - 3, y, MUTED, 1.3, 6)
        b += ana_sis(478, y, r2, lane, 0.95, d=10)
        b += arrow(478 + r2 + 3, y, 556 - 18 - 3, y, MUTED, 1.3, 6)
        items = [(k, cs[0]) for k, cs in lane]
        b += cellrods(556, y, 18, items, False, 0.85, gap=2.4) + cellrods(600, y, 18, items, False, 0.85, gap=2.4)
    b += _lab(398, 108, '중기', '염색체가 중앙에 배열', M2_C[1])
    b += _lab(478, 108, '후기', '염색 분체 분리', M2_C[1])
    b += _lab(578, 108, '딸세포 4개', f'{n_()} = 2', M2_C[1])
    return svg(650, 212, b)


def fig_meiosis_dna():
    x0, y0, w, h = 34, 26, 250, 96
    bands = ((0, 0.12, PH['G1'][0]), (0.12, 0.24, PH['S'][0]), (0.24, 0.34, PH['G2'][0]),
             (0.34, 0.62, '#efe9f8'), (0.62, 0.88, '#fcefe1'), (0.88, 1.0, '#eef0f4'))
    b = ''
    for t0, t1, c in bands:
        b += rect(f'{x0 + t0 * w:.1f}', y0, f'{(t1 - t0) * w:.1f}', h, c, 'none', 0, 0)
    b += _dna_axes(x0, y0, w, h, (1, 2, 4), '세포 1개당 DNA 상대량', '')
    ys = lambda v: y0 + h - v / 4.6 * h  # noqa: E731
    pts = [(0, 2), (0.12, 2), (0.24, 4), (0.60, 4), (0.62, 2), (0.86, 2), (0.88, 1), (1.0, 1)]
    b += path('M' + ' L'.join(f'{x0 + t * w:.1f},{ys(v):.1f}' for t, v in pts), 'none', DNA_C, 2.2)
    for t, nm, c in ((0.17, '간기', MUTED), (0.48, '감수 1분열', M1_C[1]), (0.75, '감수 2분열', M2_C[1]), (0.94, '생식|세포', MUTED)):
        for i, part in enumerate(nm.split('|')):
            b += T(x0 + t * w, y0 + h + 13 + i * 11, part, 9, c, weight=700)
    b += T(x0 + 0.47 * w, ys(4) - 6, f'2{n_()}', 10, CHR[1], weight=700)
    b += T(x0 + 0.06 * w, ys(2) - 6, f'2{n_()}', 10, CHR[1], weight=700)
    b += T(x0 + 0.74 * w, ys(2) - 6, n_(), 10, CHR[1], weight=700)
    b += T(x0 + 0.94 * w, ys(1) - 6, n_(), 10, CHR[1], weight=700)
    return svg(300, 152, b)


# ── 그림: 세 가지 중기 세포 비교 ──────────────────────────────
def fig_metaphases():
    b = ''
    cy, r = 52, 44
    for x, groups, nm, l1, l2, c in ((108, G4, '(가) 체세포 분열 중기', f'2{n_()} = 4, 염색 분체 8개', '상동 염색체가 따로 배열', MIT_C[1]),
                                     (325, G2V, '(나) 감수 1분열 중기', f'2{n_()} = 4, 염색 분체 8개', '2가 염색체 2개가 배열', M1_C[1]),
                                     (542, LANE[0], '(다) 감수 2분열 중기', f'{n_()} = 2, 염색 분체 4개', '상동 염색체가 없음', M2_C[1])):
        b += meta(x, cy, r, groups, True, 1.1)
        b += T(x, cy + r + 17, nm, 10.5, c, weight=700)
        b += T(x, cy + r + 31, l1, 9.5, INK) + T(x, cy + r + 44, l2, 9.5, MUTED)
    return svg(650, 144, b)


# ── 그림: 생식세포의 염색체 조합(2n = 4) ──────────────────────
def _letters(x, yc, k, s, txt, side):
    """염색체 옆에 대립유전자 기호를 쓴다. side = -1(왼쪽) 또는 1(오른쪽)."""
    t = T(x + side * 9 * s, yc + 4, f'<tspan font-style="italic">{txt}</tspan>', 11, INK, 'end' if side < 0 else 'start', 700)
    # 방추사 선이 글자를 지나지 않도록 세포질 색 테두리를 두른다.
    return t.replace("<text ", f"<text stroke=\"{CYTO}\" stroke-width=\"3\" paint-order=\"stroke\" ", 1)


def meta_lab(cx, cy, r, groups, letters, s=1.2, gap=2.4):
    """2가 염색체가 늘어선 감수 1분열 중기 세포 + 왼쪽·오른쪽 상동 염색체의 대립유전자 기호."""
    b = meta(cx, cy, r, groups, True, s, gap=gap)
    wd = cwidth(True, s)
    for (k, cs), yc, (la, ra) in zip(groups, _ys(groups, cy, 4, s), letters):
        tot = 2 * wd + gap * s
        b += _letters(cx - tot / 2 + 1, yc, k, s, la, -1) + _letters(cx + tot / 2 - 1, yc, k, s, ra, 1)
    return b


def gamete(cx, cy, r, items, letters, s=1.0):
    b = _cellc(cx, cy, r) + row(cx, cy, items, False, s, 7)
    txt = ''.join(letters)
    return b, txt


def fig_combo():
    b = ''
    # 모세포
    cx, cy, r = 50, 104, 40
    b += _cellc(cx, cy, r) + ellipse(cx, cy, 30, 28, NUC[0], NUC[1], 0.9)
    items = [('L', PAT), ('L', MAT), ('S', PAT), ('S', MAT)]
    b += row(cx, cy - 4, items, False, 1.0, 7)
    for i, a in enumerate(('A', 'a', 'B', 'b')):
        b += T(cx - 16.5 + i * 11, cy + 19, f'<tspan font-style="italic">{a}</tspan>', 9.5, INK, weight=700)
    b += T(cx, cy + r + 16, '모세포', 10.5, INK, weight=700) + T(cx, cy + r + 29, f'(2{n_()} = 4)', 9.5, MUTED)
    # 경우 1, 2
    cases = ((50, [('L', [PAT, MAT]), ('S', [PAT, MAT])], (('A', 'a'), ('B', 'b')), (('AB', 'L', PAT, 'S', PAT), ('ab', 'L', MAT, 'S', MAT))),
             (160, [('L', [PAT, MAT]), ('S', [MAT, PAT])], (('A', 'a'), ('b', 'B')), (('Ab', 'L', PAT, 'S', MAT), ('aB', 'L', MAT, 'S', PAT))))
    for k, (y, groups, letters, games) in enumerate(cases):
        mx = 228
        b += path(f'M{cx + r + 3},{cy} C{cx + r + 30},{cy} {mx - 70},{y} {mx - 46},{y}', 'none', MUTED, 1.3)
        b += arrow(mx - 47, y, mx - 43, y, MUTED, 1.3, 6)
        b += meta_lab(mx, y, 40, groups, letters, 1.15)
        b += T(mx - 70, y - 30, f'경우 {k + 1}', 10.5, M1_C[1], 'start', 700)
        b += arrow(mx + 44, y, mx + 72, y, MUTED, 1.3, 6)
        for j, (txt, k1, c1, k2, c2) in enumerate(games):
            gx = 340 + j * 62
            b += _cellc(gx, y, 24) + row(gx, y, [(k1, c1), (k2, c2)], False, 1.1, 5)
            b += T(gx, y + 38, f'<tspan font-style="italic">{txt}</tspan>', 11, INK, weight=700)
    b += T(228, 214, '감수 1분열 중기', 9.5, M1_C[1], weight=700)
    b += T(371, 214, '생식세포', 9.5, M2_C[1], weight=700)
    # 오른쪽 정리
    b += path('M444,26 Q452,26 452,40 L452,92 Q452,104 460,104 Q452,104 452,116 L452,186 Q452,198 444,198', 'none', MUTED, 1.2)
    b += T(474, 92, '생식세포의 염색체 조합', 10.5, INK, 'start', 700)
    b += T(474, 112, f'2<tspan dy="-6" font-size="8">2</tspan><tspan dy="6"> = 4가지</tspan>', 14, M1_C[1], 'start', 700)
    b += T(474, 132, '상동 염색체 2쌍이 각각', 9.5, MUTED, 'start') + T(474, 145, '독립적으로 나뉘어 들어간다.', 9.5, MUTED, 'start')
    return svg(650, 220, b)


# ── 그림: 생명의 연속성 ─────────────────────────────────────
def fig_life():
    b = ''
    N46 = f'2{n_()} = 46'
    b += node(4, 8, 96, 44, '아버지', PAT[0], PAT[1], INK, 11, sub=f'체세포 {N46}')
    b += node(4, 92, 96, 44, '어머니', MAT[0], MAT[1], INK, 11, sub=f'체세포 {N46}')
    b += arrow(102, 30, 172, 30, MUTED, 1.4, 7) + arrow(102, 114, 172, 114, MUTED, 1.4, 7)
    b += T(137, 23, '감수 분열', 9.5, M1_C[1], weight=700) + T(137, 107, '감수 분열', 9.5, M1_C[1], weight=700)
    b += node(176, 8, 84, 44, '정자', PAT[0], PAT[1], INK, 11, sub=f'{n_()} = 23')
    b += node(176, 92, 84, 44, '난자', MAT[0], MAT[1], INK, 11, sub=f'{n_()} = 23')
    b += path('M262,30 C292,30 296,72 320,72', 'none', MUTED, 1.4) + path('M262,114 C292,114 296,72 320,72', 'none', MUTED, 1.4)
    b += arrow(318, 72, 330, 72, MUTED, 1.4, 7)
    b += T(296, 66, '수정', 9.5, INK, 'end', 700)
    b += node(334, 50, 96, 44, '수정란', CHR[0], CHR[1], INK, 11, sub=N46)
    b += arrow(432, 72, 494, 72, MUTED, 1.4, 7) + T(463, 65, '체세포 분열', 9.5, MIT_C[1], weight=700)
    b += node(498, 50, 96, 44, '자손', CHR[0], CHR[1], INK, 11, sub=f'체세포 {N46}')
    b += T(464, 116, '자손도 자라면 감수 분열로 생식세포를 만든다.', 9.5, MUTED)
    b += T(464, 131, '→ 대를 이어도 체세포의 염색체 수가 같다.', 9.5, INK, weight=700)
    return svg(650, 140, b)


# ── 탐구: 생식세포 형성 모델 ───────────────────────────────
def _pipe(x1, y1, x2, y2, c, w=5.5):
    return line(x1, y1, x2, y2, c[1], w + 1.6) + line(x1, y1, x2, y2, c[0], w)


def fig_tamgu():
    b = ''
    # 모델 예시: 복제된 염색체(모루 2개 + 지점토)
    for x, c in ((43, PAT), (50, PAT)):
        b += _pipe(x, 18, x, 78, c)
    b += circle(46.5, 40, 5.5, '#f1dfb8', '#b98118', 1.0)
    for x, c in ((99, PAT), (106, PAT), (114, MAT), (121, MAT)):
        b += _pipe(x, 30, x, 70, c)
    b += circle(102.5, 44, 5, '#f1dfb8', '#b98118', 1.0) + circle(117.5, 44, 5, '#f1dfb8', '#b98118', 1.0)
    b += T(46, 96, '복제된 염색체', 9.5, INK, weight=700) + T(114, 96, '2가 염색체', 9.5, INK, weight=700)
    b += T(80, 112, '모루 = 염색 분체, 지점토 = 동원체', 8.8, MUTED)
    # 그려 넣을 칸
    for i, nm in enumerate(('감수 1분열 중기', '감수 2분열 중기', '생식세포')):
        x = 258 + i * 140
        b += circle(x, 50, 40, '#fff', GRAY, 1.0, '4 3')
        b += T(x, 108, nm, 9.5, INK, weight=700)
    return svg(650, 116, b)


# ── 예제 그림 ──────────────────────────────────────────────
G6 = [('L', [CHR]), ('M', [CHR]), ('S', [CHR]), ('L', [CHR]), ('M', [CHR]), ('S', [CHR])]
G6B = [('L', [CHR, CHR]), ('M', [CHR, CHR]), ('S', [CHR, CHR])]
G3 = [('L', [CHR]), ('M', [CHR]), ('S', [CHR])]


def fig_ex_cells():
    b = meta(56, 56, 50, G3, True, 0.9)
    b += meta(170, 56, 50, [('L', [CHR]), ('S', [CHR]), ('M', [CHR]), ('L', [CHR]), ('M', [CHR]), ('S', [CHR])], True, 0.9, g=2.4)
    b += meta(284, 56, 50, G6B, True, 0.9)
    for x, t in ((56, '(가)'), (170, '(나)'), (284, '(다)')):
        b += T(x, 124, t, 11, INK, weight=700)
    return svg(340, 130, b)


def _graph_meiosis(x0, y0, w, h, ticks=(1, 2, 4), xl='시간'):
    b = _dna_axes(x0, y0, w, h, ticks, '세포 1개당 DNA 상대량', xl)
    ys = lambda v: y0 + h - v / 4.6 * h  # noqa: E731
    pts = [(0, 2), (0.12, 2), (0.24, 4), (0.60, 4), (0.62, 2), (0.86, 2), (0.88, 1), (1.0, 1)]
    b += path('M' + ' L'.join(f'{x0 + t * w:.1f},{ys(v):.1f}' for t, v in pts), 'none', DNA_C, 2.2)
    return b, ys


def fig_ex_graph():
    x0, y0, w, h = 34, 24, 250, 92
    b, ys = _graph_meiosis(x0, y0, w, h)
    for t, v, m in ((0.06, 2, '㉠'), (0.45, 4, '㉡'), (0.74, 2, '㉢'), (0.94, 1, '㉣')):
        x, y = x0 + t * w, ys(v)
        b += circle(x, y, 3, '#fff', DNA_C, 1.4) + T(x, y - 8, m, 11, INK, weight=700)
    return svg(300, 134, b)


# ── 문제 그림 ──────────────────────────────────────────────
def fig_q_cycle():
    cx, cy, r1, r2 = 72, 66, 25, 53
    b = ''
    for key, a0, a1, name in CYCLE:
        fill, stroke = (PH['G1'][0], PH['G1'][1]) if key == 'G1' else ('#f4f5f8', MUTED)
        b += _sector(cx, cy, r1, r2, a0, a1, fill, stroke)
        tx, ty = _pt(cx, cy, (r1 + r2) / 2, (a0 + a1) / 2)
        lab = {'G1': 'G1기', 'S': '㉠', 'G2': '㉡', 'M': '㉢'}[key]
        b += T(tx, ty + 3.8, lab, 10.5 if key == 'G1' else 11.5, PH['G1'][1] if key == 'G1' else INK, weight=700)
    b += arc_arrow(cx, cy, 61, -80, 200, MUTED, 1.2, 7)
    return svg(146, 132, b)


def fig_q_mitosis():
    b = ana_sis(50, 50, 40, [('L', [CHR]), ('S', [CHR]), ('L', [CHR]), ('S', [CHR])])
    b += prophase(146, 50, 40, ((-13, -11, 'L', CHR, -20), (12, -13, 'S', CHR, 30), (-10, 14, 'S', CHR, 70), (13, 11, 'L', CHR, 15)))
    b += meta(242, 50, 40, [('L', [CHR]), ('S', [CHR]), ('L', [CHR]), ('S', [CHR])], True)
    for x, t in ((50, '(가)'), (146, '(나)'), (242, '(다)')):
        b += T(x, 108, t, 11, INK, weight=700)
    return svg(292, 114, b)


def fig_q_meta():
    b = meta_lab(58, 54, 44, [('L', [CHR, CHR]), ('S', [CHR, CHR])], (('A', 'a'), ('B', 'b')), 1.1)
    b += meta(178, 54, 34, [('L', [CHR]), ('S', [CHR])], True, 1.1)
    b += T(178 - 13, 54 - 4, '<tspan font-style="italic">A</tspan>', 11, INK, 'end', 700)
    b += T(178 - 13, 54 + 18, '<tspan font-style="italic">b</tspan>', 11, INK, 'end', 700)
    for x, t in ((58, '(가)'), (178, '(나)')):
        b += T(x, 118, t, 11, INK, weight=700)
    return svg(230, 124, b)


def fig_q_graph():
    x0, y0, w, h = 34, 24, 250, 92
    b, ys = _graph_meiosis(x0, y0, w, h, xl='')
    b += T(x0 + w + 8, y0 + h - 5, '시간', 9, MUTED, 'end')
    for t0, t1, m in ((0, 0.12, 'Ⅰ'), (0.24, 0.6, 'Ⅱ'), (0.62, 0.86, 'Ⅲ'), (0.88, 1.0, 'Ⅳ')):
        xa, xb = x0 + t0 * w + 2, x0 + t1 * w - 2
        b += line(xa, y0 + h + 7, xb, y0 + h + 7, MUTED, 0.9) + line(xa, y0 + h + 4, xa, y0 + h + 10, MUTED, 0.9)
        b += line(xb, y0 + h + 4, xb, y0 + h + 10, MUTED, 0.9) + T((xa + xb) / 2, y0 + h + 21, m, 10.5, INK, weight=700)
    return svg(300, 140, b)
