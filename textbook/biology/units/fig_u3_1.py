"""Ⅲ-1 염색체, DNA, 유전자: 그림

색 약속: 염색체 CHR 연보라(핵 NUC와 같은 계열), 염색했을 때의 띠무늬 BANDC 진한 보라.
아버지에게서 받은 염색체 PAT 파랑, 어머니에게서 받은 염색체 MAT 빨강(상동 염색체를 구별할 때).
DNA 두 가닥 DNA1·DNA2 파랑 두 가지, 히스톤 단백질 HIST 황토.
뉴클레오타이드: 인산 PHOS 노랑 동그라미, 당 SUGAR 회색 오각형, 염기 A 빨강·T 주황·G 초록·C 파랑 네모.
유전자 표시 GENE_C 초록·빨강·주황 띠. 대립유전자는 염색 분체 위의 흰 이름표(_tag)로 적는다.
그림 도구: _chromatid_d(염색 분체 윤곽), chromatid(띠무늬), kchrom(나란한 두 염색 분체, 핵형용),
xchrom(X자 염색체, 세포 그림용), rod(복제 전 염색체), karyotype(사람 핵형), _cellc(세포 동그라미).
"""
import math
import random

from draw import *  # noqa: F401,F403
from draw import _gid
from units.fig_u1_2 import _lw

CHR = ('#e4daf3', '#6a4ca3')               # 염색체
BANDC = '#8a72b8'                          # 띠무늬
PAT = ('#d6e4fb', '#3a5ba8')               # 아버지에게서 받은 염색체
MAT = ('#f9dada', '#b8443f')               # 어머니에게서 받은 염색체
DNA1, DNA2 = '#3a5ba8', '#7b9be0'          # DNA 두 가닥
HIST = ('#fbe3b4', '#b98118')              # 히스톤 단백질
PHOS = ('#fff3b8', '#b8901c')              # 인산
SUGAR = ('#eef0f4', '#6b7385')             # 당(디옥시라이보스)
BASE = {'A': ('#f7b4b4', '#c0392b'), 'T': ('#ffd59a', '#c46a1c'),
        'G': ('#bfe5c4', '#2f8a57'), 'C': ('#c6d5f5', '#3d63b8')}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}
GENE_C = ('#2f8a57', '#c0392b', '#d9822b')  # 유전자 표시
THEME = ('#ece4f7', '#6a4ca3')             # 개념 지도


# ── 염색체 그리기 도구 ───────────────────────────────────
def _chromatid_d(L, w, cen, pinch=0.42):
    """세로 염색 분체 윤곽(path d). 위 끝 y=0, 아래 끝 y=L, 가운데 x=0. cen = 동원체 위치(위에서부터 비율)."""
    r = w / 2
    yc = max(r + 1.0, min(L - r - 1.0, cen * L))
    k = max(0.8, min(w * 0.75, yc - r - 0.1, L - yc - r - 0.1))
    cx = r * (2 * pinch - 1)
    return (f'M{-r:.2f},{r:.2f} A{r:.2f},{r:.2f} 0 0 1 {r:.2f},{r:.2f} L{r:.2f},{yc - k:.2f} '
            f'Q{-cx:.2f},{yc:.2f} {r:.2f},{yc + k:.2f} L{r:.2f},{L - r:.2f} '
            f'A{r:.2f},{r:.2f} 0 0 1 {-r:.2f},{L - r:.2f} L{-r:.2f},{yc + k:.2f} '
            f'Q{cx:.2f},{yc:.2f} {-r:.2f},{yc - k:.2f} Z')


def chromatid(x, y, L, w=5.0, cen=0.4, c=CHR, bands=(), sw=0.9, marks=()):
    """염색 분체 하나. (x, y) = 위 끝 가운데. bands = [(t, h)] 띠무늬(비율), marks = [(t, 색)] 유전자 띠."""
    d = _chromatid_d(L, w, cen)
    body = path(d, c[0], 'none', 0)
    stripes = ''.join(rect(f'{-w:.1f}', f'{t * L:.2f}', f'{2 * w:.1f}', f'{max(0.7, h * L):.2f}', BANDC, 'none', 0, 0)
                      for t, h in bands)
    stripes += ''.join(rect(f'{-w:.1f}', f'{t * L - 1.6:.2f}', f'{2 * w:.1f}', '3.2', col, 'none', 0, 0)
                       for t, col in marks)
    if stripes:
        cid = _gid('cl')
        body += f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">{stripes}</g>'
    body += path(d, 'none', c[1], sw)
    return group(body, x, y)


def kchrom(x, yc, L, cen, w=4.8, c=CHR, bands=(), gap=0.5, marks=()):
    """복제된 염색체(두 염색 분체가 나란히 붙은 모양). (x, yc) = 동원체 가운데."""
    y = yc - cen * L
    dx = w / 2 + gap / 2
    return (chromatid(x - dx, y, L, w, cen, c, bands, marks=marks)
            + chromatid(x + dx, y, L, w, cen, c, bands, marks=marks))


def rod(x, yc, Lp, Lq, w=5.0, c=CHR, bands=(), marks=()):
    """복제되기 전 염색체(염색 분체 하나). (x, yc) = 동원체."""
    L = Lp + Lq
    return chromatid(x, yc - Lp, L, w, Lp / L, c, bands, marks=marks)


def _arm(L, w, c, sw=0.9):
    """동원체(원점)에서 위로 뻗는 팔 하나."""
    r = w / 2
    return rect(f'{-r:.2f}', f'{-L:.2f}', f'{w:.2f}', f'{L + r * 0.9:.2f}', c[0], c[1], f'{r:.2f}', sw)


def xchrom(x, y, Lp, Lq, w=4.6, c=CHR, s=13, sw=0.9, rot=0, cen=True):
    """X자 모양 염색체(복제된 염색체, 세포 그림용). (x, y) = 동원체, Lp·Lq = 위·아래 팔 길이, s = 벌어진 각."""
    dx = w * 0.42
    b = ''
    for side, sg in ((-1, 1), (1, -1)):
        b += group(_arm(Lp, w, c, sw), side * dx, 0, rot=-sg * s)
        b += group(_arm(Lq, w, c, sw), side * dx, 0, rot=180 + sg * s)
    # 겹친 가운데를 다시 칠하고 동원체를 그린다
    b += ellipse(0, 0, w * 0.95, w * 0.62, c[0], 'none', 0)
    if cen:
        b += ellipse(0, 0, w * 0.55, w * 0.42, c[1], 'none', 0)
    return group(b, x, y, rot=rot)


def _bands(seed, L, cen, n=None):
    """염색체 번호마다 정해진 띠무늬(비율)."""
    rng = random.Random(seed * 7919 + 13)
    n = n or max(2, int(L / 9) + 1)
    out, tries = [], 0
    while len(out) < n and tries < 200:
        tries += 1
        t = rng.uniform(0.06, 0.92)
        h = rng.uniform(0.035, 0.075)
        if abs(t + h / 2 - cen) < 0.07:
            continue
        if any(abs(t - u) < 0.1 for u, _ in out):
            continue
        out.append((t, h))
    return sorted(out)


def _tag(x, y, s, c=INK, fill='#fff', size=9.5, wd=None):
    """염색 분체 위에 놓는 흰 이름표(대립유전자 기호)."""
    wd = wd or max(10, _lw(s, size) + 4)
    return rect(f'{x - wd / 2:.1f}', f'{y - 6.2:.1f}', f'{wd:.1f}', '12.4', fill, c, 2.5, 0.9) + \
        T(x, y + 3.4, f'<tspan font-style="italic">{s}</tspan>' if s.isalpha() and len(s) == 1 else s, size, c, weight=700)


def _it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def _cellc(cx, cy, r, fill=CYTO, stroke=MEMB, sw=1.5):
    return circle(cx, cy, r, fill, stroke, sw)


def _zoom(x1, y1, x2, y2, X1, Y1, X2, Y2):
    """확대 표시: 작은 부분(x1, y1)-(x2, y2)에서 큰 그림(X1, Y1)-(X2, Y2)으로 가는 두 점선."""
    return line(x1, y1, X1, Y1, GRAY, 0.8, '3 2') + line(x2, y2, X2, Y2, GRAY, 0.8, '3 2')


def _cv(px, py, tx, ty, text, size=10.5, color=INK, weight=400):
    """위나 아래에 있는 이름표: 선이 글자 아래(위) 끝에서 멈춰 글자를 가로지르지 않는다. (tx, ty)는 callout과 같다."""
    base = ty + size * 0.35
    ye = base + 2.5 if py > ty else base - size * 0.8 - 1.5
    t = (ye - py) / (ty - py) if ty != py else 1
    xe = px + (tx - px) * t
    return line(px, py, xe, ye, GRAY, 0.9) + circle(px, py, 1.8, GRAY, 'none', 0) + \
        T(tx, base, text, size, color, 'middle', weight)


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('염색체의 구조', [['DNA', '히스톤 단백질', '뉴클레오솜'], ['염색사', '염색 분체', '동원체']]),
    ('DNA와 유전자', [['뉴클레오타이드', '이중 나선'], ['유전자', '유전체']]),
    ('사람의 염색체', [['핵형', '핵형 분석', '성염색체'], ['상동 염색체', '대립유전자', '핵상']]),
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
    b += T(650, 113, '다음 단원에서는 염색체가 딸세포로 나뉘어 들어가는 세포 분열과 생식세포가 만들어지는 과정을 배운다.',
           8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 그림 1: 염색체의 구조 ────────────────────────────────
def _nucleosome(cx, cy, s=1.0, dna=True):
    """뉴클레오솜 하나(히스톤 단백질 덩어리 + 감긴 DNA). 옆에서 본 원통."""
    b = ''
    rx, ry, h = 15 * s, 6 * s, 20 * s
    b += rect(f'{cx - rx:.1f}', f'{cy - h / 2:.1f}', f'{2 * rx:.1f}', f'{h:.1f}', HIST[0], 'none', 0, 0)
    b += ellipse(cx, cy + h / 2, rx, ry, HIST[0], HIST[1], 1.0 * s)
    b += rect(f'{cx - rx:.1f}', f'{cy - h / 2:.1f}', f'{2 * rx:.1f}', f'{h:.1f}', HIST[0], 'none', 0, 0)
    b += line(cx - rx, cy - h / 2, cx - rx, cy + h / 2, HIST[1], 1.0 * s) + line(cx + rx, cy - h / 2, cx + rx, cy + h / 2, HIST[1], 1.0 * s)
    b += ellipse(cx, cy - h / 2, rx, ry, '#fdf0d4', HIST[1], 1.0 * s)
    if dna:
        # 앞쪽으로 감긴 DNA 두 바퀴(뒤쪽은 가려져 보이지 않음)
        for k in (-0.42, 0.18):
            y0 = cy + k * h
            b += path(f'M{cx - rx - 1:.1f},{y0:.1f} Q{cx:.1f},{y0 + ry * 1.9:.1f} {cx + rx + 1:.1f},{y0 + 0.36 * h:.1f}',
                      'none', DNA1, 3.0 * s)
    return b


def fig_structure():
    b = ''
    # (1) 분열 중인 세포
    cx, cy = 62, 88
    b += _cellc(cx, cy, 46)
    for (x, y, lp, lq, r) in ((44, 72, 9, 11, -20), (74, 70, 6, 10, 25), (58, 94, 10, 12, 70), (82, 102, 5, 8, -10),
                              (38, 106, 7, 9, 40)):
        b += xchrom(x, y, lp, lq, 3.4, CHR, 12, 0.7, r)
    b += rect(66, 87, 30, 30, 'none', MUTED, 3, 0.9, ' stroke-dasharray="3 2"')
    # (2) 염색체
    X2, Y2 = 188, 86
    b += _zoom(96, 87, 96, 117, 150, 26, 150, 160)
    b += xchrom(X2, Y2, 42, 52, 15, CHR, 11, 1.3)
    b += _cv(176, 52, 150, 14, '염색 분체', 10.5, INK)
    b += _cv(200, 52, 226, 14, '염색 분체', 10.5, INK)
    b += callout(X2 + 4, Y2 + 2, 236, 86, '동원체', 10.5)
    b += rect(193, 114, 18, 22, 'none', MUTED, 3, 0.9, ' stroke-dasharray="3 2"')
    # (3) 뉴클레오솜이 이어진 줄
    b += _zoom(211, 114, 211, 136, 262, 22, 262, 162)
    pts = [(300 + 12 * math.sin(i * 0.9), 24 + i * 11.4) for i in range(13)]
    b += smooth(pts, 'none', DNA1, 2.0, closed=False)
    for i in (1, 3, 5, 7, 9, 11):
        x, y = pts[i]
        b += _nucleosome(x, y, 0.52)
    b += rect(284, 104, 34, 28, 'none', MUTED, 3, 0.9, ' stroke-dasharray="3 2"')
    # (4) 뉴클레오솜 확대
    b += _zoom(318, 104, 318, 132, 380, 44, 380, 140)
    b += path('M395,50 C412,52 420,60 425,68', 'none', DNA1, 4.0)
    b += _nucleosome(445, 88, 1.5)
    b += path('M465,114 C473,124 481,132 491,134', 'none', DNA1, 4.0)
    b += _cv(445, 92, 470, 156, '히스톤 단백질', 10.5, INK)
    b += _cv(420, 66, 404, 30, 'DNA', 10.5, INK)
    b += rect(483, 126, 16, 16, 'none', MUTED, 3, 0.9, ' stroke-dasharray="3 2"')
    # (5) DNA 이중 나선
    b += _zoom(499, 126, 499, 142, 545, 20, 545, 158)
    b += helix(585, 22, 136, 15, 1.9, (DNA1, DNA2), True, True, 2.6)
    b += path('M610,62 L615,62 L615,112 L610,112', 'none', GENE_C[0], 1.8)
    b += T(619, 86, '유전자', 10.5, GENE_C[0], 'start', 700)
    b += T(619, 100, '(DNA의', 9, MUTED, 'start') + T(619, 111, '일부분)', 9, MUTED, 'start')
    for x, s in ((62, '분열 중인 세포'), (188, '염색체'), (300, '뉴클레오솜이'), (445, '뉴클레오솜'), (585, 'DNA')):
        b += T(x, 178, s, 11, INK, weight=700)
    b += T(300, 191, '이어진 줄', 11, INK, weight=700)
    return svg(650, 196, b)


# ── 그림 2: 분열하지 않는 세포와 분열 중인 세포 ───────────
def fig_condense():
    b = ''
    # (가) 분열하지 않는 세포: 핵 속에 가늘게 풀어진 염색사
    b += blob(72, 70, 58, 7, 0.06, 3)
    b += ellipse(72, 70, 34, 30, NUC[0], NUC[1], 1.4)
    rng = random.Random(5)
    for k in range(7):
        pts = []
        x, y = 72 + rng.uniform(-18, 18), 70 + rng.uniform(-16, 16)
        for j in range(7):
            pts.append((x, y))
            x += rng.uniform(-9, 9)
            y += rng.uniform(-8, 8)
            x = max(44, min(100, x))
            y = max(46, min(94, y))
        b += smooth(pts, 'none', CHR[1], 0.8, closed=False)
    b += callout(88, 84, 132, 118, '염색사', 10)
    b += _cv(46, 56, 20, 16, '핵막', 10, INK)
    # (나) 분열 중인 세포: 응축된 염색체
    b += blob(222, 70, 58, 7, 0.06, 5)
    for (x, y, lp, lq, r) in ((200, 52, 9, 12, -15), (232, 48, 7, 10, 20), (250, 78, 10, 13, 75), (210, 88, 6, 9, -30),
                              (228, 98, 8, 10, 10), (190, 76, 5, 8, 50)):
        b += xchrom(x, y, lp, lq, 4.0, CHR, 12, 0.8, r)
    b += callout(236, 102, 266, 132, '염색체', 10)
    b += T(72, 146, '(가) 분열하지 않는 세포', 10.5, INK, weight=700) + T(222, 146, '(나) 분열 중인 세포', 10.5, INK, weight=700)
    return svg(300, 152, b)


# ── 그림 3: DNA 복제와 염색 분체 ─────────────────────────
def fig_sister():
    b = ''
    gA = GENE_C[0]
    # 복제 전
    b += rod(80, 52, 26, 42, 11, CHR, marks=[(0.62, gA)])
    b += _tag(64, 68, 'A', gA)
    b += T(80, 112, '복제 전 염색체', 11, INK, weight=700) + T(80, 125, 'DNA 1분자', 9.5, MUTED)
    b += arrow(122, 56, 202, 56, BLUE, 2.2, 9) + T(162, 48, 'DNA 복제', 10.5, BLUE, weight=700)
    # 복제된 염색체
    b += kchrom(300, 52, 68, 26 / 68, 11, CHR, gap=0.6, marks=[(0.62, gA)])
    b += _tag(278, 68, 'A', gA) + _tag(322, 68, 'A', gA)
    b += callout(294, 30, 246, 16, '염색 분체', 10.5) + callout(306, 30, 354, 16, '염색 분체', 10.5)
    b += callout(300, 52, 352, 50, '동원체', 10.5)
    b += T(300, 112, '복제된 염색체 1개', 11, INK, weight=700) + T(300, 125, 'DNA 2분자 = 염색 분체 2개', 9.5, MUTED)
    b += arrow(400, 56, 470, 56, BLUE, 2.2, 9) + T(435, 48, '세포 분열', 10.5, BLUE, weight=700)
    # 딸세포
    for cx in (522, 608):
        b += _cellc(cx, 58, 34)
        b += rod(cx, 48, 14, 22, 8, CHR, marks=[(0.62, gA)])
        b += _tag(cx - 13, 64, 'A', gA)
    b += T(565, 112, '딸세포 2개', 11, INK, weight=700) + T(565, 125, '두 딸세포의 유전 정보가 같다.', 9.5, MUTED)
    return svg(650, 130, b)


# ── 그림 4: DNA의 구조 ──────────────────────────────────
def _pent(cx, cy, r, c=SUGAR, sw=1.0):
    pts = [(cx + r * math.cos(math.radians(-90 + 72 * k)), cy + r * math.sin(math.radians(-90 + 72 * k))) for k in range(5)]
    return poly(pts, c[0], c[1], sw)


def _base(x, y, w, h, s, sw=1.0):
    c = BASE[s]
    return rect(f'{x:.1f}', f'{y:.1f}', f'{w:.1f}', f'{h:.1f}', c[0], c[1], 2, sw) + T(x + w / 2, y + h / 2 + 4, s, 11, c[1], weight=700)


def fig_dna():
    b = ''
    # (가) 뉴클레오타이드
    y = 96
    b += circle(36, y, 11, PHOS[0], PHOS[1], 1.1) + line(47, y, 58, y, MUTED, 1.4)
    b += _pent(72, y, 14)
    b += line(86, y, 94, y, MUTED, 1.4) + _base(94, y - 12, 34, 24, 'A')
    b += _cv(36, y - 11, 36, y - 44, '인산', 10.5, INK)
    b += _cv(111, y - 12, 111, y - 44, '염기', 10.5, INK)
    b += _cv(72, y + 12, 72, y + 40, '당(디옥시라이보스)', 10.5, INK)
    b += rect(20, y - 22, 114, 44, 'none', MUTED, 6, 0.9, ' stroke-dasharray="3 2"')
    b += T(77, y + 64, '염기: A, G, C, T 네 가지', 9.5, MUTED)
    # (나) 펼친 DNA: 두 가닥과 상보적 결합 (당-인산이 번갈아 이어진 뼈대 + 안쪽의 염기)
    seq = 'ATGCA'
    x1, x2, y0, dy = 214, 406, 24, 36
    b += line(x1, y0 - dy / 2, x1, y0 + 4 * dy, MUTED, 1.4) + line(x2, y0, x2, y0 + 4 * dy + dy / 2, MUTED, 1.4)
    for i, s in enumerate(seq):
        y = y0 + i * dy
        b += circle(x1, y - dy / 2, 5.5, PHOS[0], PHOS[1], 1.0) + _pent(x1, y, 9.5)
        b += line(x1 + 9, y, x1 + 16, y, MUTED, 1.2) + _base(x1 + 16, y - 10, 70, 20, s)
        b += circle(x2, y + dy / 2, 5.5, PHOS[0], PHOS[1], 1.0) + _pent(x2, y, 9.5)
        b += line(x2 - 16, y, x2 - 9, y, MUTED, 1.2) + _base(x2 - 86, y - 10, 70, 20, PAIR[s])
        b += line(x1 + 88, y, x2 - 88, y, INK, 1.0, '1.5 1.5')
    ym = y0 + 2 * dy
    b += rect(x1 - 11, ym - dy / 2 - 7, 100, dy / 2 + 19, 'none', MUTED, 5, 0.9, ' stroke-dasharray="3 2"')
    b += _cv(x1 - 11, ym + 4, 168, 150, '뉴클레오타이드', 9.5, INK)
    xm = (x1 + x2) / 2
    b += _cv(xm, y0 + 4 * dy, xm, 188, '상보적 결합', 10.5, INK)
    b += T(xm, 207, 'A는 T와, G는 C와 짝을 짓는다.', 9.5, MUTED)
    b += T(x1, 200, '가닥 1', 9.5, DNA1, weight=700) + T(x2, 9, '가닥 2', 9.5, DNA2, weight=700)
    # (다) 이중 나선
    hx, hy, hl, amp, turns = 574, 24, 156, 24, 1.7
    b += helix(hx, hy, hl, amp, turns, (DNA1, DNA2), True, True, 3.0)
    t = 0.25 / turns
    b += _cv(hx + amp, hy + hl * t, 628, hy + hl * t - 14, '가닥 1', 9.5, DNA1, weight=700)
    b += _cv(hx - amp, hy + hl * t, 520, hy + hl * t - 14, '가닥 2', 9.5, DNA2, weight=700)
    b += _cv(hx, hy + hl * 0.62, 626, hy + hl * 0.72, '염기쌍', 9.5, INK)
    for x, s in ((77, '(가) 뉴클레오타이드'), (xm, '(나) DNA를 펼친 모습'), (hx, '(다) 이중 나선 구조')):
        b += T(x, 228, s, 11, INK, weight=700)
    return svg(650, 234, b)


# ── 그림 5: 유전자와 형질 (11번 염색체의 예) ─────────────
def fig_gene():
    b = ''
    x0, yc, L, w = 168, 46, 320, 16
    genes = ((0.05, GENE_C[0]), (0.09, GENE_C[1]), (0.66, GENE_C[2]))
    ch = chromatid(0, 0, L, w, 0.40, CHR, _bands(11, 30, 0.40, 9), sw=1.2, marks=genes)
    b += group(ch, x0, yc, rot=-90)
    b += T(x0 + L + 10, yc + 4, '사람의 11번 염색체', 10.5, CHR[1], 'start', 700)
    gx = [x0 + t * L for t, _ in genes]
    for gxi, tx, s, c in ((gx[0], 118, '인슐린 유전자', GENE_C[0]), (gx[1], 262, '헤모글로빈 유전자', GENE_C[1]),
                          (gx[2], gx[2], '멜라닌 합성 효소 유전자', GENE_C[2])):
        b += line(gxi, yc - 9, tx, 21, GRAY, 0.9) + circle(gxi, yc - 9, 1.8, GRAY, 'none', 0)
        b += T(tx, 16, s, 10, c, weight=700)
    # 헤모글로빈 유전자 부분을 확대한 DNA
    b += _zoom(gx[1] - 2, yc + 9, gx[1] + 2, yc + 9, 40, 88, 610, 88)
    b += rect(250, 89, 170, 30, '#fbe4e2', 'none', 4, 0)
    b += helix(40, 104, 570, 10, 10, (DNA1, DNA2), True, False, 2.0)
    b += path('M250,124 L250,128 L420,128 L420,124', 'none', GENE_C[1], 1.6)
    b += T(335, 140, '유전자(DNA의 일부분)', 10, GENE_C[1], weight=700)
    b += T(140, 132, '유전자가 아닌 부분', 9.5, MUTED) + T(520, 132, '유전자가 아닌 부분', 9.5, MUTED)
    # 유전자 → 단백질 → 형질
    b += arrow(335, 146, 335, 160, MUTED, 1.8, 7)
    b += node(230, 162, 210, 30, '헤모글로빈을 이루는 단백질', '#fff', GENE_C[1], INK, 10.5, 700)
    b += arrow(442, 177, 470, 177, MUTED, 1.8, 7)
    b += node(472, 162, 168, 30, '형질: 적혈구가 산소를 운반', LGRAY, MUTED, INK, 10.5, 700)
    b += T(343, 156, '유전 정보에 따라 만들어진다.', 9, MUTED, 'start')
    return svg(650, 196, b)


# ── 그림 6: 사람의 핵형 ─────────────────────────────────
HUMAN = {1: (248, .49), 2: (242, .39), 3: (198, .46), 4: (190, .27), 5: (181, .27), 6: (171, .35), 7: (159, .38),
         8: (145, .31), 9: (138, .32), 10: (134, .30), 11: (135, .40), 12: (133, .27), 13: (114, .15), 14: (107, .15),
         15: (102, .17), 16: (90, .41), 17: (83, .31), 18: (80, .23), 19: (60, .45), 20: (60, .43), 21: (46, .25),
         22: (50, .25), 'X': (156, .39), 'Y': (57, .2)}
K_ROWS = [[(1, 2, 3), (4, 5), (6, 7, 8, 9, 10, 11, 12)], [(13, 14, 15), (16, 17, 18), (19, 20), (21, 22), ('S',)]]


def karyotype(sex='XY', extra=None, s=0.27, w=4.6, x0=22, legend=True):
    """사람의 핵형(모식도). sex = 'XY' 또는 'XX', extra = {번호: 개수}(염색체 수 이상)."""
    extra = extra or {}
    cw = 2 * w + 0.5
    b, y = '', 6
    rows_out = []
    for row in K_ROWS:
        items = []                    # (이름, [염색체 이름...])
        for grp in row:
            for n in grp:
                if n == 'S':
                    items.append(('S', list(sex)))
                else:
                    items.append((n, [n] * extra.get(n, 2)))
            items.append(None)        # 묶음 사이
        items.pop()
        pm = max(HUMAN[c][0] * HUMAN[c][1] * s for it in items if it for c in it[1])
        qm = max(HUMAN[c][0] * (1 - HUMAN[c][1]) * s for it in items if it for c in it[1])
        yc = y + pm
        x = x0
        for it in items:
            if it is None:
                x += 16
                continue
            name, cs = it
            k = len(cs)
            pw = k * cw + (k - 1) * 3
            if name == 'S':
                x += 8
                b += rect(f'{x - 6:.1f}', f'{y - 3:.1f}', f'{pw + 12:.1f}', f'{pm + qm + 22:.1f}', 'none', CHR[1], 5, 0.9,
                          ' stroke-dasharray="3 2"')
                if legend:
                    b += T(x + pw + 12, yc + 4, '성염색체', 10.5, CHR[1], 'start', 700)
            for j, c in enumerate(cs):
                L, cen = HUMAN[c]
                L *= s
                cx = x + cw / 2 + j * (cw + 3)
                seed = c if isinstance(c, int) else (100 if c == 'X' else 101)
                b += kchrom(cx, yc, L, cen, w, CHR, _bands(seed, L, cen))
                if name == 'S':
                    b += T(cx, yc + qm + 14, c, 10, INK, weight=700)
            if name != 'S':
                b += T(x + pw / 2, yc + qm + 14, str(name), 9.5, MUTED)
            x += pw + 9
        rows_out.append(x)
        y = yc + qm + 26
    return b, y - 8, max(rows_out)


def fig_karyotype():
    b, h, xr = karyotype('XY')
    b += T(642, 30, '1~22번:', 10.5, CHR[1], 'end', 700) + T(642, 45, '상염색체 22쌍', 10.5, CHR[1], 'end', 700)
    b += T(642, 66, 'X, Y:', 10.5, CHR[1], 'end', 700) + T(642, 81, '성염색체 1쌍', 10.5, CHR[1], 'end', 700)
    return svg(650, int(h) + 2, b)


# ── 탐구: 흩어진 염색체로 핵형 분석하기 ─────────────────
T_TYPES = {1: (52, .47), 2: (40, .30), 3: (26, .14), 'X': (34, .40), 'Y': (17, .30)}
T_SPREAD = [('㉠', 2, 52, 42, 35, (-24, -18)), ('㉡', 'X', 128, 36, -20, (24, -14)), ('㉢', 1, 196, 54, 72, (0, -26)),
            ('㉣', 3, 262, 40, -40, (18, 14)), ('㉤', 1, 66, 112, -62, (-26, 16)), ('㉥', 3, 140, 110, 18, (-18, 8)),
            ('㉦', 'Y', 206, 120, 50, (16, 12)), ('㉧', 2, 262, 110, -12, (22, -20))]


def fig_tamgu():
    b = rect(16, 4, 280, 150, '#f3f1f8', '#b9aed6', 8, 1.0)
    for lab, t, x, y, rot, (lx, ly) in T_SPREAD:
        L, cen = T_TYPES[t]
        seed = t if isinstance(t, int) else (200 if t == 'X' else 201)
        b += group(kchrom(0, 0, L, cen, 5.0, CHR, _bands(seed + 300 if isinstance(seed, int) else seed, L, cen, 3)), x, y, rot=rot)
        b += T(x + lx, y + ly + 4, lab, 11.5, INK, weight=700)
    b += T(156, 168, '어떤 동물의 체세포 분열 중기 염색체', 10, MUTED)
    # 오른쪽: 배열판
    heads = ('1번', '2번', '3번', '성염색체')
    for k, hd in enumerate(heads):
        x = 330 + k * 78
        b += rect(x, 10, 66, 118, '#fff', MUTED, 6, 1.0, ' stroke-dasharray="4 3"')
        b += T(x + 33, 146, hd, 10.5, INK, weight=700)
        b += T(x + 33, 74, '(   ,   )', 11, GRAY)
    b += T(477, 168, '짝지은 염색체의 기호를 적는다.', 10, MUTED)
    return svg(650, 174, b)


# ── 그림 7: 상동 염색체와 대립유전자 ─────────────────────
def fig_homolog():
    b = ''
    # (가) 체세포(2n = 4)
    cx, cy = 96, 80
    b += _cellc(cx, cy, 54)
    b += kchrom(74, 76, 44, 0.44, 5.6, PAT) + kchrom(92, 76, 44, 0.44, 5.6, MAT)
    b += kchrom(118, 92, 24, 0.32, 5.6, PAT) + kchrom(134, 92, 24, 0.32, 5.6, MAT)
    b += ellipse(83, 78, 22, 30, 'none', MUTED, 0.9, dash='3 2') + ellipse(126, 92, 18, 20, 'none', MUTED, 0.9, dash='3 2')
    b += _cv(83, 48, 60, 11, '상동 염색체', 10, INK)
    b += T(cx, 150, '(가) 체세포(상동 염색체 2쌍)', 10.5, INK, weight=700)
    # (나) 상동 염색체 한 쌍 확대
    b += _zoom(105, 64, 105, 92, 296, 40, 296, 136)
    top, L, cen, wd = 26, 116, 0.38, 12
    xp, xm = 330, 440
    yA, yB = top + 0.18 * L, top + 0.72 * L
    b += kchrom(xp, top + cen * L, L, cen, wd, PAT, marks=[(0.18, PAT[1]), (0.72, PAT[1])])
    b += kchrom(xm, top + cen * L, L, cen, wd, MAT, marks=[(0.18, MAT[1]), (0.72, MAT[1])])
    dx = wd / 2 + 0.3
    for x0, c, a1, a2 in ((xp, PAT, 'A', 'B'), (xm, MAT, 'a', 'B')):
        for sgn in (-1, 1):
            b += _tag(x0 + sgn * dx, yA, a1, c[1], wd=11) + _tag(x0 + sgn * dx, yB, a2, c[1], wd=11)
    b += callout(xp - dx, top + 8, 292, top - 6, '염색 분체', 10, INK, 'end')
    b += line(xp + dx, top + 8, 292, top - 6, GRAY, 0.9) + circle(xp + dx, top + 8, 1.8, GRAY, 'none', 0)
    b += callout(xp - 2, top + cen * L, 294, top + cen * L + 2, '동원체', 10, INK, 'end')
    b += path(f'M{xp - 14},{top - 8} L{xp - 14},{top - 14} L{xm + 14},{top - 14} L{xm + 14},{top - 8}', 'none', MUTED, 1.0)
    b += T((xp + xm) / 2, top - 18, '(나) 상동 염색체 한 쌍', 10.5, INK, weight=700)
    b += line(xp + dx + 7, yA, xm - dx - 7, yA, GRAY, 0.9, '2 2') + line(xp + dx + 7, yB, xm - dx - 7, yB, GRAY, 0.9, '2 2')
    b += T(xp, top + L + 15, '아버지에게서 받은 것', 10, PAT[1], weight=700)
    b += T(xm, top + L + 15, '어머니에게서 받은 것', 10, MAT[1], weight=700)
    for yy, s1, s2 in ((yA, f'대립유전자 {_it("A")}와 {_it("a")}', '→ 이형 접합성'), (yB, f'대립유전자 {_it("B")}와 {_it("B")}', '→ 동형 접합성')):
        b += T(472, yy - 2, s1, 10.5, INK, 'start', 700) + T(472, yy + 13, s2, 10, MUTED, 'start')
    return svg(650, 160, b)


# ── 그림 8: 핵상 ────────────────────────────────────────
P_RODS = ((16, 20), (8, 18), (5, 11))


def fig_ploidy():
    b = _cellc(78, 66, 56)
    for k, (lp, lq) in enumerate(P_RODS):
        x = 48 + k * 30
        b += rod(x, 62, lp, lq, 6, PAT) + rod(x + 11, 62, lp, lq, 6, MAT)
    b += _cellc(226, 66, 40)
    for k, ((lp, lq), c) in enumerate(zip(P_RODS, (MAT, PAT, MAT))):
        b += rod(204 + k * 22, 62, lp, lq, 6, c)
    b += T(78, 140, '(가) 체세포', 10.5, INK, weight=700) + T(78, 155, f'2{I("n")} = 6', 11.5, CHR[1], weight=700)
    b += T(226, 140, '(나) 생식세포', 10.5, INK, weight=700) + T(226, 155, f'{I("n")} = 3', 11.5, CHR[1], weight=700)
    return svg(300, 160, b)


# ── 세포 그림(예제·문제): X자 염색체 ─────────────────────
SP6 = {'L': (14, 16), 'S': (3.5, 13), 'X': (8, 14), 'Y': (3.5, 8.5)}
SLOT6 = ((-27, -18, -12), (0, -20, 8), (27, -18, 14), (-27, 19, 10), (0, 21, -8), (27, 19, -14))
SLOT3 = ((-24, 0, -8), (0, 0, 10), (24, 0, -6))


def _xcell(cx, cy, r, kinds, sp, slots, w=4.2):
    b = _cellc(cx, cy, r)
    for k, (dx, dy, rot) in zip(kinds, slots):
        lp, lq = sp[k]
        b += xchrom(cx + dx, cy + dy + (lp - lq) / 2, lp, lq, w, CHR, 13, 0.9, rot)
    return b


def fig_ex_cells():
    b = _xcell(58, 60, 54, 'LXSSLX', SP6, SLOT6, 4.8)
    b += _xcell(176, 60, 54, 'SLXLYS', SP6, SLOT6, 4.8)
    b += _xcell(290, 60, 44, 'LYS', SP6, SLOT3, 4.8)
    for x, s in ((58, '(가)'), (176, '(나)'), (290, '(다)')):
        b += T(x, 132, s, 11, INK, weight=700)
    return svg(340, 138, b)


SP4 = {'L': (13, 15), 'X': (7, 11), 'Y': (3, 6)}
SLOT4 = ((-16, -14, -10), (14, -14, 12), (-16, 16, 8), (14, 16, -12))
SLOT2 = ((-12, 0, -8), (12, 0, 8))


def fig_q_cells():
    b = _xcell(50, 52, 44, 'LXLY', SP4, SLOT4, 4.4)
    b += _xcell(152, 52, 36, 'LX', SP4, SLOT2, 4.4)
    b += _xcell(244, 52, 36, 'YL', SP4, SLOT2, 4.4)
    for x, s in ((50, '(가)'), (152, '(나)'), (244, '(다)')):
        b += T(x, 114, s, 11, INK, weight=700)
    return svg(290, 120, b)


# ── 문제 그림 ───────────────────────────────────────────
def fig_q_struct():
    b = xchrom(66, 62, 36, 42, 12, CHR, 11, 1.2)
    b += _cv(51, 34, 22, 12, '(가)', 10.5, INK, weight=700)
    b += _cv(81, 34, 110, 12, '(나)', 10.5, INK, weight=700)
    b += rect(74, 86, 16, 18, 'none', MUTED, 3, 0.9, ' stroke-dasharray="3 2"')
    b += _zoom(90, 86, 90, 104, 150, 24, 150, 118)
    b += path('M160,34 C176,36 184,44 188,54', 'none', DNA1, 3.4)
    b += _nucleosome(206, 72, 1.25)
    b += path('M223,94 C229,102 237,108 247,110', 'none', DNA1, 3.4)
    b += callout(206, 76, 252, 62, '㉠', 11, INK, weight=700)
    b += callout(181, 43, 222, 24, '㉡', 11, INK, weight=700)
    return svg(280, 124, b)


def fig_q_kary():
    b, h, xr = karyotype('XX', {21: 3}, s=0.18, w=4.0, legend=False)
    return svg(650, int(h) + 2, b)


def fig_q_homolog():
    b = ''
    top, L, cen, wd = 14, 96, 0.36, 11
    xs = (70, 160)
    dx = wd / 2 + 0.3
    for x0, s1, s2 in ((xs[0], ('A', 'A'), ('B', 'ⓐ')), (xs[1], ('a', 'a'), ('B', 'B'))):
        b += kchrom(x0, top + cen * L, L, cen, wd, CHR, marks=[(0.18, CHR[1]), (0.74, CHR[1])])
        for sgn, a1, a2 in ((-1, s1[0], s2[0]), (1, s1[1], s2[1])):
            b += _tag(x0 + sgn * dx, top + 0.18 * L, a1, INK, wd=11)
            b += _tag(x0 + sgn * dx, top + 0.74 * L, a2, INK, wd=11, size=11 if a2 == 'ⓐ' else 9.5)
    b += T(xs[0], top + L + 16, '㉠', 11.5, INK, weight=700) + T(xs[1], top + L + 16, '㉡', 11.5, INK, weight=700)
    return svg(230, 132, b)
