"""통합과학1 Ⅱ-2-01 원소의 규칙성 그림

그림 약속: 금속 연주황, 준금속 연초록, 비금속 연파랑(draw.KIND_FILL과 같음), 알칼리 금속 진한 주황 테두리, 할로젠 보라 테두리.
전자 껍질 모형은 Ⅱ-2-02와 같다(가장 바깥 껍질의 전자 파랑, 안쪽 회색).
"""
from draw import *  # noqa: F401,F403
from draw import ELEMENTS, KIND_FILL, VALENCE, _pt_cell, shell_atom
from lab import PINK, beaker, bubbles, flame, jar, knife

CARD_LN = '#c9d2e3'
ALK, HAL = '#d96a10', '#6a35b8'
ALK_BG, HAL_BG = '#fbd9b5', '#e3d8f8'
UNK = '#e4e7ec'


def fig_open():
    """달력의 세로줄과 주기율표의 세로줄"""
    b = rect(3, 2, 300, 176, '#fff', CARD_LN, 8, 1.3) + rect(313, 2, 364, 176, '#fff', CARD_LN, 8, 1.3)
    b += T(153, 24, '달력: 7일마다 같은 요일이 돌아온다', 12.5, INK, weight=700)
    w, h, x0, y0 = 38, 23, 20, 36
    for c, d in enumerate('일월화수목금토'):
        b += rect(x0 + c * w, y0, w, h, '#eef2f9', '#9aa7c2', 0, 0.8) + T(x0 + c * w + w / 2, y0 + 16, d, 11.5, RED if c == 0 else INK, weight=700)
    for r in range(5):
        for c in range(7):
            n = r * 7 + c - 2
            on = c == 3
            b += rect(x0 + c * w, y0 + (r + 1) * h, w, h, '#ffe9a8' if on else '#fff', '#9aa7c2', 0, 0.8)
            if 1 <= n <= 31:
                b += T(x0 + c * w + w / 2, y0 + (r + 1) * h + 16, str(n), 11.5, INK, weight=700 if on else 400)
    b += T(495, 24, '원소: 비슷한 성질이 되풀이된다', 12.5, INK, weight=700)
    seq = ['Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne', 'Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar', 'K', 'Ca']
    cw, ch_, gx, gy = 39, 34, 333, 42
    for i, e in enumerate(seq):
        c, r = i % 8, i // 8
        x, y = gx + c * (cw + 2), gy + r * (ch_ + 6)
        fill = ALK_BG if c == 0 else HAL_BG if c == 6 else '#fff'
        b += rect(x, y, cw, ch_, fill, ALK if c == 0 else HAL if c == 6 else '#9aa7c2', 3, 1.5 if c in (0, 6) else 0.9) + T(x + 5, y + 11, str(i + 3), 8.5, MUTED, 'start') + T(x + cw / 2, y + 26, e, 14, INK, weight=700)
    for y, c, f, t in ((137, ALK, ALK_BG, '물과 격렬하게 반응하는 무른 금속'), (159, HAL, HAL_BG, '색이 있고 반응을 잘하는 비금속')):
        b += rect(438, y - 11, 14, 14, f, c, 2, 1.5) + T(459, y + 1, t, 11.5, c, 'start', 700)
    return svg(680, 180, b)


def _table(cells=None, w=70, h=43, valence=False, mark=True):
    """1~20번 원소의 주기율표 (족 번호만). mark = 알칼리 금속·할로젠 테두리"""
    x0, y0, g, gap = 48, 20, 3, 22
    col = {1: 0, 2: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7}

    def X(grp):
        c = col[grp]
        return x0 + c * (w + g) + (gap if c >= 2 else 0)

    def Y(per):
        return y0 + (per - 1) * (h + g)
    b = ''
    for grp in col:
        b += T(X(grp) + w / 2, 13, f'{grp}족', 11, INK, weight=700)
    for per in range(1, 5):
        b += T(x0 - 8, Y(per) + h / 2 + 4, f'{per}주기', 11, INK, 'end', 700)
    for z, sym, name, _, grp, per, kind in ELEMENTS:
        b += _pt_cell(X(grp), Y(per), w, h, z, sym, name, kind).replace('font-size="7.8"', 'font-size="9"')
    return b, X, Y, w, h


def fig_table():
    """1~20번 원소의 주기율표"""
    b, X, Y, w, h = _table()
    b += rect(X(1) - 1.5, Y(2) - 1.5, w + 3, 3 * h + 9, 'none', ALK, 4, 2.6) + rect(X(17) - 1.5, Y(2) - 1.5, w + 3, 2 * h + 6, 'none', HAL, 4, 2.6)
    # 읽는 법
    kx, ky = X(14) - 20, Y(1)
    b += rect(kx, ky, 62, h, '#ffffff', '#5b6578', 2, 1, ' stroke-dasharray="3 2"') + T(kx + 4, ky + 10, '6', 8, MUTED, 'start') + T(kx + 31, ky + 26, 'C', 14, INK, weight=700) + T(kx + 31, ky + 38, '탄소', 9, MUTED)
    b += line(kx + 2, ky + 7, kx - 10, ky + 7, GRAY, 0.8) + T(kx - 13, ky + 11, '원자 번호', 10.5, INK, 'end')
    b += line(kx + 42, ky + 20, kx + 74, ky + 14, GRAY, 0.8) + T(kx + 77, ky + 17, '원소 기호', 10.5, INK, 'start')
    b += line(kx + 44, ky + 35, kx + 74, ky + 35, GRAY, 0.8) + T(kx + 77, ky + 38, '원소 이름', 10.5, INK, 'start')
    lx, ly = X(13) + 4, Y(4) + 18
    for i, (kind, s) in enumerate([('m', '금속'), ('s', '준금속'), ('n', '비금속')]):
        b += rect(lx + i * 74, ly - 11, 18, 14, KIND_FILL[kind], '#9aa7c2', 2, 1) + T(lx + i * 74 + 23, ly + 1, s, 11.5, INK, 'start')
    b += rect(lx + 226, ly - 11, 18, 14, '#fff', ALK, 2, 2.4) + T(lx + 249, ly + 1, '알칼리 금속', 11.5, INK, 'start')
    b += rect(lx + 334, ly - 11, 18, 14, '#fff', HAL, 2, 2.4) + T(lx + 357, ly + 1, '할로젠', 11.5, INK, 'start')
    b += T(lx, ly + 22, '3족~12족은 4주기부터 원소가 있어 이 표에는 나타나지 않는다.', 10.5, MUTED, 'start')
    return svg(680, Y(4) + h + 2, b)


P4 = 'K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr'.split()
P5 = 'Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe'.split()
P6 = 'Cs Ba * Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn'.split()
P7 = 'Fr Ra ** Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split()
NON = set('H He C N O F Ne P S Cl Ar Se Br Kr I Xe Rn'.split())
SEMI = set('B Si Ge As Sb Te'.split())
UNKNOWN = set('Po At Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split())


def fig_full():
    """전체 주기율표: 금속과 비금속의 위치"""
    cw, rh, x0, y0 = 34.5, 21, 56, 18
    pos = {}
    for z, sym, name, _, grp, per, kind in ELEMENTS[:18]:
        pos[sym] = (grp, per)
    for per, row in ((4, P4), (5, P5), (6, P6), (7, P7)):
        for i, e in enumerate(row):
            pos[e] = (i + 1, per)
    b = ''.join(T(x0 + (g - 0.5) * cw, 12, str(g), 9.5, MUTED) for g in range(1, 19)) + T(x0 - 6, 12, '족', 9.5, MUTED, 'end')
    for e, (g, p) in pos.items():
        x, y = x0 + (g - 1) * cw, y0 + (p - 1) * rh
        fill = KIND_FILL['n'] if e in NON else KIND_FILL['s'] if e in SEMI else UNK if e in UNKNOWN else KIND_FILL['m']
        b += rect(f'{x:.1f}', y, cw, rh, fill, '#8794ad', 0, 0.8) + T(x + cw / 2, y + 15, e, 11, INK, weight=700 if g in (1, 17) and e not in ('H', 'At', 'Ts') else 400)
    for p in range(1, 8):
        b += T(x0 - 6, y0 + (p - 0.5) * rh + 4, f'{p}주기', 10, MUTED, 'end')
    b += rect(x0, y0 + rh, cw, 6 * rh, 'none', ALK, 2, 2.4) + rect(x0 + 16 * cw, y0 + rh, cw, 4 * rh, 'none', HAL, 2, 2.4)
    b += T(x0 + 4.2 * cw, y0 + 30, '금속 원소', 13, '#b5561a', 'start', 700) + T(x0 + 4.2 * cw, y0 + 48, '왼쪽과 가운데에 있다', 11, INK, 'start')
    b += T(x0 + 12.6 * cw, y0 + 14, '비금속 원소', 13, BLUE, 'start', 700)
    return svg(680, y0 + 7 * rh + 3, b)


def _metal(x, y, w, h, shine=True, dull=False):
    """금속 조각의 단면"""
    f = '#b9bdc6' if dull else '#eef1f6'
    b = poly([(x, y), (x + 14, y - 12), (x + w + 14, y - 12), (x + w, y)], '#a7acb8', INK, 1.1) + poly([(x + w, y), (x + w + 14, y - 12), (x + w + 14, y + h - 12), (x + w, y + h)], '#9298a6', INK, 1.1)
    b += rect(x, y, w, h, f, INK, 0, 1.1)
    if shine and not dull:
        b += line(x + 8, y + h - 8, x + 22, y + 8, '#ffffff', 3) + line(x + 18, y + h - 8, x + 28, y + 13, '#ffffff', 2)
        for (sx, sy) in ((x + w - 8, y + 9), (x + w + 20, y - 18)):
            b += line(sx - 6, sy, sx + 6, sy, GOLD, 1.6) + line(sx, sy - 6, sx, sy + 6, GOLD, 1.6)
    return b


GOLD = '#e0a01c'


def fig_cut():
    """나트륨을 칼로 자를 때"""
    b = ''
    data = [('칼로 자르기', '치즈처럼 쉽게 잘린다'), ('자른 직후', '은백색 광택이 난다'), ('잠시 뒤', '산소와 반응하여 광택이 사라진다')]
    cw = 214
    for i, (n, s) in enumerate(data):
        x = 3 + 230 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 92, '#fff', CARD_LN, 8, 1.3)
        if i == 0:
            b += _metal(c - 54, 40, 70, 36, dull=True) + line(c - 4, 40, c - 4, 76, INK, 1.4) + knife(c - 6, 52, 0.95)
        else:
            b += _metal(c - 34, 40, 54, 38, dull=i == 2)
        b += T(c, 113, n, 12.5, INK, weight=700) + T(c, 130, s, 11.5, MUTED)
        if i < 2:
            b += poly([(x + cw + 3.5, 42), (x + cw + 13, 48), (x + cw + 3.5, 54)], GRAY)
    return svg(680, 136, b)


def _reaction(cx, top, kind, w=150, h=84, plain=False):
    """물에 넣은 알칼리 금속. kind = 0 리튬, 1 나트륨, 2 칼륨"""
    pink = '#d5d9e2' if plain else PINK
    b, y = beaker(cx, top, w, h, 0.62, '#eef0f4' if plain else '#fbd9e6')
    b += ellipse(cx, y + 13, w * (0.2 + 0.09 * kind), 11 + 4 * kind, pink, 'none', 0)
    n = (7, 14, 24)[kind]
    b += bubbles(cx - 12 - 7 * kind, y - 8 - 5 * kind, 24 + 14 * kind, 14 + 6 * kind, n, 3 + kind, (1.3, 2.4 + 0.5 * kind), ln=INK if plain else '#b0527c')
    if kind == 2:
        b += flame(cx, y - 1, 30, *(('#ffffff', '#ffffff') if plain else ('#c9a0ea', '#f3e4ff')))
    b += circle(cx, y - 1, 7, '#c3c9d4', INK, 1.2)
    return b


def fig_water():
    """리튬, 나트륨, 칼륨과 물의 반응"""
    b = ''
    data = [('리튬(Li)', '조용히 기체가 생긴다'), ('나트륨(Na)', '빠르게 움직이며 격렬하게 반응한다'), ('칼륨(K)', '불꽃을 내며 매우 격렬하게 반응한다')]
    for i, (n, s) in enumerate(data):
        c = 113 + 227 * i
        b += _reaction(c, 18, i)
        b += T(c, 122, n, 13, INK, weight=700) + T(c, 139, s, 11.5, MUTED)
    b += arrow(60, 158, 620, 158, RED, 2.4, 11) + T(340, 176, '물과의 반응성이 커진다', 12, RED, weight=700, halo=True)
    return svg(680, 182, b)


HALO = [('플루오린', 'F2', '기체', '옅은 노란색', '#fbf6c6', '#d9cf6e'), ('염소', 'Cl2', '기체', '황록색', '#dfeaa0', '#9fb23a'),
        ('브로민', 'Br2', '액체', '적갈색', '#a8401c', '#7a2a10'), ('아이오딘', 'I2', '고체', '보라색(흑자색)', '#4a3566', '#2f2145')]


def _halogen(cx, top, i, w=78, h=78):
    n, f, st, cn, c, ln = HALO[i]
    x0, bot = cx - w / 2, top + h
    if st == '기체':
        body = rect(x0, top, w, h, c, 'none', 0, 0)
    elif st == '액체':
        body = rect(x0, top, w, h, '#f1cdb8', 'none', 0, 0) + rect(x0, bot - 26, w, 28, c, 'none', 0, 0) + ellipse(cx, bot - 26, w / 2, 4, '#c25a30', 'none', 0)
    else:
        body = rect(x0, top, w, h, '#eadff2', 'none', 0, 0)
        for dx, dy, s in ((-22, 0, 9), (-8, 0, 11), (8, 0, 10), (22, 0, 9), (-14, -9, 9), (2, -10, 10), (16, -8, 8)):
            body += poly([(cx + dx - s, bot - 2 + dy), (cx + dx - s * 0.3, bot - 2 + dy - s), (cx + dx + s * 0.8, bot - 2 + dy - s * 0.7), (cx + dx + s, bot - 2 + dy)], c, '#8a6bb0', 0.8)
    return jar(cx, top, w, h, body)


def fig_halogen():
    """실온에서 할로젠의 모습"""
    b = ''
    for i, (n, f, st, cn, c, ln) in enumerate(HALO):
        cx = 88 + 168 * i
        b += _halogen(cx, 4, i)
        r = (6.5, 8, 9, 10)[i]
        b += circle(cx + 52, 58, r, mix(c, '#ffffff', 0.25), ln, 1.2) + circle(cx + 52 + r * 1.45, 58, r, mix(c, '#ffffff', 0.25), ln, 1.2)
        b += T(cx, 100, n, 13, INK, weight=700)
        b += T(cx, 117, f'{st}, {cn}', 11.5, MUTED)
    b += arrow(620, 133, 60, 133, RED, 2.4, 11) + T(340, 150, '반응성이 커진다', 12, RED, weight=700)
    return svg(680, 155, b)


def fig_shells():
    """1~18번 원소의 전자 배치"""
    x0, cw = 44, 78.6
    col = {1: 0, 2: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7}
    ys = {1: (36, 42), 2: (80, 60), 3: (142, 78)}         # 주기: (윗변, 높이)
    b = ''
    for g, fill in ((1, '#fdeedd'), (17, '#efe8fb')):
        b += rect(x0 + col[g] * cw + 1, 2, cw - 2, 218, fill, 'none', 4, 0)
    for g, c in col.items():
        b += T(x0 + (c + 0.5) * cw, 15, f'{g}족', 11.5, INK, weight=700) + T(x0 + (c + 0.5) * cw, 30, '2 또는 8' if g == 18 else str(VALENCE[g]), 11.5, BLUE, weight=700)
    b += T(x0 - 4, 15, '족', 10.5, MUTED, 'end')
    for p, (y, h) in ys.items():
        b += T(x0 - 6, y + h / 2 + 4, f'{p}주기', 11, INK, 'end', 700)
        if p > 1:
            b += line(x0, y - 1, x0 + 8 * cw, y - 1, '#d5dae3', 0.8)
    for z, sym, *_r in ELEMENTS[:18]:
        g, p = _r[2], _r[3]
        y, h = ys[p]
        cx = x0 + (col[g] + 0.5) * cw
        b += shell_atom(cx, y + h / 2, sym, r0=8, dr=8.6, e_r=2.4) + T(cx - 38, y + (11 if p == 3 else 14), sym, 11.5, INK, 'start', 700)
    return svg(680, 222, b)


def fig_valence():
    """원자 번호에 따른 원자가 전자 수"""
    x0, y0, dx, dy = 54, 158, 30.2, 17
    b = arrow(x0, y0, 668, y0, INK, 1.2, 8) + arrow(x0, y0, x0, 10, INK, 1.2, 8)
    b += T(x0 + 8, 16, '원자가 전자 수(개)', 11.5, INK, 'start') + T(668, y0 + 30, '원자 번호', 11.5, INK, 'end')
    for v in range(0, 8):
        b += T(x0 - 7, y0 - v * dy + 4, str(v), 10.5, INK, 'end')
        if v:
            b += line(x0, y0 - v * dy, 650, y0 - v * dy, '#e4e8f0', 0.8)
    pts = []
    for z, sym, name, _, g, p, k in ELEMENTS:
        x, y = x0 + (z - 0.4) * dx, y0 - VALENCE[g] * dy
        pts.append((x, y, sym, g))
        b += T(x, y0 + 15, str(z), 10.5, INK)
    b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y, *_ in pts) + f'" fill="none" stroke="#9db4e4" stroke-width="2"/>'
    for x, y, s, g in pts:
        c = ALK if g == 1 and s != 'H' else HAL if g == 17 else '#5b6578'
        b += circle(x, y, 4.2, c, '#fff', 1)
        b += T(x, y - 8, s, 11, c, weight=700, halo=True)
    return svg(680, 192, b)


# ── 예제와 문제 ───────────────────────────────────────────
def _part(marks, w=34, h=26, pers=3, fs=12.5):
    """주기율표의 일부. marks = {(족, 주기): 글자}. 1·2족과 13~18족만 그린다."""
    col = {1: 0, 2: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7}
    x0, y0 = 30, 18
    b = ''
    has = {(g, p) for z, s, n, m, g, p, k in ELEMENTS}
    for g, c in col.items():
        b += T(x0 + (c + 0.5) * w, 12, str(g), 9.5, INK)
    b += T(x0 - 5, 12, '족', 9, INK, 'end')
    for p in range(1, pers + 1):
        b += T(x0 - 5, y0 + (p - 0.5) * h + 4, str(p), 10, INK, 'end')
        for g, c in col.items():
            if (g, p) in has:
                m = marks.get((g, p), '')
                b += rect(x0 + c * w, y0 + (p - 1) * h, w, h, '#e8ebf1' if m else '#fff', INK, 0, 1) + (T(x0 + (c + 0.5) * w, y0 + (p - 0.5) * h + 4.5, m, fs, INK, weight=700) if m else '')
    b += T(4, y0 + 1.5 * h + 4, '', 9)
    return b, x0 + 8 * w, y0 + pers * h


def fig_ex_pt():
    """예제 1"""
    b, W, H = _part({(1, 1): 'A', (1, 3): 'B', (2, 3): 'C', (17, 2): 'D', (18, 3): 'E'}, 31, 27)
    return svg(W + 2, H + 3, b)


def fig_ex_na():
    """예제 2: 나트륨과 물의 반응"""
    b = _reaction(84, 20, 1, 132, 92)
    b += line(91, 50, 162, 34, GRAY, 1) + T(165, 38, '나트륨', 11.5, INK, 'start') + line(126, 92, 162, 82, GRAY, 1) + T(165, 80, '페놀프탈레인', 11, INK, 'start') + T(165, 95, '용액을 넣은 물', 11, INK, 'start')
    return svg(246, 118, b)


def fig_ex_shell():
    """예제 5: 세 원자의 전자 배치"""
    b = ''
    for x, e, n in ((44, 'Li', 'A'), (136, 'Na', 'B'), (232, 'F', 'C')):
        b += shell_atom(x, 44, e, r0=9, dr=10.5, e_r=2.7, show=False, plain=True) + T(x, 104, n, 13, INK, weight=700)
    return svg(276, 110, b)


def fig_ex_triad():
    """예제 6: 같은 족 세 원소의 원자 질량"""
    b = ''
    for r, (g, items) in enumerate((('1족', [('Li', '7'), ('Na', '㉠'), ('K', '39')]), ('17족', [('Cl', '35.5'), ('Br', '㉡'), ('I', '127')]))):
        y = 6 + 58 * r
        b += T(20, y + 28, g, 11.5, INK, weight=700)
        for c, (e, m) in enumerate(items):
            x = 44 + 72 * c
            hid = m in '㉠㉡'
            b += rect(x, y, 62, 46, '#fff' if hid else '#eef2f9', INK, 3, 1.1) + T(x + 31, y + 19, e, 13, INK, weight=700) + T(x + 31, y + 37, m, 12, INK, weight=700 if hid else 400)
    return svg(254, 118, b)


def fig_q_pt():
    """마무리 1"""
    b, W, H = _part({(1, 1): 'A', (1, 2): 'B', (17, 2): 'C', (17, 3): 'D'}, 31, 27)
    return svg(W + 2, H + 3, b)


def fig_q_na():
    """마무리 2: 두 가지 실험"""
    b = _metal(18, 46, 52, 34, shine=False) + line(12, 86, 104, 86, INK, 1) + knife(70, 44, 0.55) + T(56, 118, '(가)', 12, INK, weight=700)
    b += _reaction(196, 22, 1, 112, 70, True) + T(196, 118, '(나)', 12, INK, weight=700)
    return svg(262, 124, b)


def fig_q_valence():
    """마무리 5: 원자 번호와 원자가 전자 수"""
    x0, y0, dx, dy = 40, 122, 13.6, 13
    b = arrow(x0, y0, 280, y0, INK, 1.1, 7) + arrow(x0, y0, x0, 8, INK, 1.1, 7) + T(x0 + 7, 14, '원자가 전자 수', 10.5, INK, 'start') + T(280, y0 + 27, '원자 번호', 10.5, INK, 'end')
    for v in (1, 3, 5, 7):
        b += line(x0 - 3, y0 - v * dy, x0, y0 - v * dy, INK, 1) + T(x0 - 6, y0 - v * dy + 4, str(v), 10, INK, 'end')
    b += T(x0 - 6, y0 + 4, '0', 10, INK, 'end')
    pts = [(x0 + (z - 2) * dx, y0 - VALENCE[g] * dy, z) for z, s, n, m, g, p, k in ELEMENTS if 3 <= z <= 18]
    b += '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y, _ in pts) + f'" fill="none" stroke="{INK}" stroke-width="1.3"/>'
    for x, y, z in pts:
        lab = {9: 'A', 11: 'B', 17: 'C'}.get(z)
        b += circle(x, y, 3.4 if lab else 2.4, INK if lab else '#fff', INK, 1)
        if lab:
            b += T(x - (2 if lab == 'B' else 0), y - 8, lab, 12.5, INK, weight=700)
        if z in (3, 9, 11, 17):
            b += T(x, y0 + 13, str(z), 10, INK)
    return svg(284, 154, b)


def fig_q_shell():
    """마무리 6: 세 원자의 전자 배치"""
    b = ''
    for x, e, n in ((36, 'Li', 'A'), (122, 'O', 'B'), (222, 'Cl', 'C')):
        b += shell_atom(x, 46, e, r0=9, dr=10.5, e_r=2.7, show=False, plain=True) + T(x, 106, n, 13, INK, weight=700)
    return svg(268, 112, b)
