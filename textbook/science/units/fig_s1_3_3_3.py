"""통합과학1 Ⅲ-3-03 세포 내 정보의 흐름: 그림.

색: DNA = 파랑 두 가닥, RNA = 주황 한 가닥, 염기 A 빨강·T 주황·G 초록·C 파랑·U 보라, 아미노산 = 색 구슬. 정보가 가는 방향 = 회색·파랑 화살표.
"""
import math

from bio import DNA1, DNA2, PAIR, RNA_C, RNA_PAIR, base, bead
from draw import BLUE, CYTO, GRAY, INK, MEMB, MUTED, NUC, RED, T, arrow, circle, ellipse, group, helix, line, path, rect, smooth, svg
from geo import clip, grad

CARD, CARDLN = '#f7f9fd', '#c9d2e3'
PRED, PREDLN = '#e2685f', '#a02f2a'            # 붉은 꽃잎
PWHT, PWHTLN = '#fdfdfb', '#a9adb5'            # 흰 꽃잎
RIBO1, RIBO2, RIBOLN = '#d9cfe8', '#c3b3dd', '#6f5a96'


def _card(x, w, h, y=2, f=CARD, ln=CARDLN):
    return rect(x, y, w, h, f, ln, 8, 1.1)


def _flower(x, y, s=1.0, red=True, stem=True):
    f, ln = (PRED, PREDLN) if red else (PWHT, PWHTLN)
    b = ''
    if stem:
        b += path('M0,10 Q4,40 0,74', 'none', '#4f8f45', 4) + path('M2,46 Q22,28 36,38 Q22,54 2,50Z', '#9ccb84', '#4f8f45', 1.2) + path('M1,60 Q-20,44 -34,54 Q-20,68 1,64Z', '#9ccb84', '#4f8f45', 1.2)
    for k in range(5):
        a = math.radians(-90 + 72 * k)
        b += ellipse(round(17 * math.cos(a), 1), round(17 * math.sin(a), 1), 16, 11.5, f, ln, 1.3, -90 + 72 * k)
    return group(b + circle(0, 0, 7.5, '#f6cf55', '#b98a1a', 1.2), x, y, s)


def _petal_cells(cx, cy, r, red):
    """돋보기 속 꽃잎 세포"""
    f, ln = ('#ee9690', '#b8443f') if red else ('#fafaf7', '#a9adb5')
    b = ''
    for i in range(-3, 4):
        for j in range(-3, 4):
            x, y = cx + i * 30 + (15 if j % 2 else 0), cy + j * 25
            pts = [(x + 16.5 * math.cos(math.radians(60 * k + 30)), y + 15.5 * math.sin(math.radians(60 * k + 30))) for k in range(6)]
            b += smooth(pts, f, ln, 1.5) + circle(round(x + 4, 1), round(y - 3, 1), 3.4, NUC[0], NUC[1], 0.9)
    return clip(cx - r, cy - r, 2 * r, 2 * r, b, r, '#46505f', 2.2)


def fig_open():
    out = ''
    for k, s in enumerate(('붉은 꽃: 꽃잎 세포에 붉은 색소가 있다', '흰 꽃: 꽃잎 세포에 붉은 색소가 없다')):
        ox = 344 * k
        d, f = grad([(0, '#e6f1fb'), (1, '#ffffff')])
        b = d + rect(ox + 2, 2, 332, 156, f, 'none', 0, 0) + path(f'M{ox},146 Q{ox + 90},134 {ox + 170},144 T{ox + 340},140 V162 H{ox}Z', '#cfe3b8', '#8fb06a', 1.2)
        b += _flower(ox + 92, 62, 1.12, k == 0) + _petal_cells(ox + 236, 76, 58, k == 0)
        b += line(ox + 118, 52, ox + 186, 46, '#46505f', 1.2) + line(ox + 116, 70, ox + 190, 112, '#46505f', 1.2)
        out += clip(ox + 2, 2, 332, 156, b) + T(ox + 168, 178, s, 13, INK, weight=700)
    return svg(680, 184, out)


# ── 1절: 유전자와 단백질 ──────────────────────────────────
def _prot(k, x, y, s=1.0):
    """모양이 다른 단백질 세 가지"""
    d = ('M-20,-6 C-22,-20 0,-22 4,-12 C10,-20 26,-12 20,0 C26,12 8,20 0,12 C-12,20 -26,8 -20,-6Z',
         'M-22,0 C-22,-16 -6,-16 0,-8 C6,-16 22,-16 22,0 C22,14 8,16 0,8 C-8,16 -22,14 -22,0Z',
         'M-16,-14 H10 C22,-14 22,4 12,6 C14,18 -4,20 -8,10 C-24,12 -26,-12 -16,-14Z')[k]
    f, ln = (('#f7b4b4', '#b8443f'), ('#bfe5c4', '#2f8a57'), ('#e2d3f5', '#6f45a8'))[k]
    return group(path(d, f, ln, 1.6), x, y, s)


def fig_gene():
    b = _card(2, 676, 196)
    b += circle(66, 78, 46, CYTO, MEMB, 1.8) + circle(66, 78, 26, NUC[0], NUC[1], 1.6)
    for x, y, a in ((54, 70, 20), (74, 68, -30), (62, 88, 60), (80, 86, 10)):
        b += group(path('M-4,-6 L4,6 M4,-6 L-4,6', 'none', '#6d5bb0', 2.6), x, y, 1, a)
    b += T(66, 144, '세포의 핵', 12.5, INK, weight=700) + line(86, 68, 142, 40, GRAY, 1, '4 3') + line(86, 86, 142, 122, GRAY, 1, '4 3')
    b += group(path('M-13,-34 L13,34 M13,-34 L-13,34', 'none', '#4b3b8c', 15) + path('M-13,-34 L13,34 M13,-34 L-13,34', 'none', '#a99be0', 12), 172, 80)
    b += T(172, 144, '염색체', 12.5, INK, weight=700) + path('M186,50 C212,30 220,66 246,64', 'none', DNA1, 2) + path('M188,54 C212,38 222,72 246,72', 'none', DNA2, 2)
    genes = ((274, 100, '유전자 A', '#fbe0e0', '#b8443f'), (412, 92, '유전자 B', '#e0f3e3', '#2f8a57'), (546, 106, '유전자 C', '#efe6fa', '#6f45a8'))
    for x, w, n, f, ln in genes:
        b += rect(x, 44, w, 48, f, ln, 5, 1.2, ) + T(x + w / 2, 36, n, 12.5, ln, weight=700)
    b += helix(248, 68, 420, 15, 6, (DNA1, DNA2), True, False, 2.6)
    for k, (x, w, n, f, ln) in enumerate(genes):
        cx = x + w / 2
        b += arrow(cx, 98, cx, 122, MUTED, 2.4, 8) + _prot(k, cx, 146, 0.95) + T(cx, 184, f'단백질 {"ABC"[k]}', 12.5, ln, weight=700)
    return svg(680, 202, b + T(230, 104, 'DNA', 12.5, DNA1, weight=700))


def fig_trait():
    b = ''
    heads = (('유전자', 128), ('단백질', 316), ('형질', 536))
    for t, x in heads:
        b += T(x, 18, t, 13, BLUE, weight=700)
    rows = (('붉은 색소를 만드는', '유전자가 있다', '필요한 단백질이', '만들어진다', '붉은 색소가 만들어져', '붉은 꽃이 핀다', True),
            ('유전자에 이상이 있다', '', '단백질이 제대로', '만들어지지 않는다', '붉은 색소가 없어서', '흰 꽃이 핀다', False))
    for k, (a1, a2, p1, p2, t1, t2, red) in enumerate(rows):
        y = 28 + 78 * k
        ln = '#e0b3af' if red else CARDLN
        b += rect(2, y, 676, 70, '#fdf4f3' if red else CARD, ln, 8, 1.1)
        b += rect(24, y + 10, 34, 50, '#ffffff', CARDLN, 4, 1)
        for i in range(5):
            yy = y + 16 + i * 9.5
            b += line(33, yy, 49, yy, '#b8c0cf', 1.6)
        b += path(f'M33,{y + 12} V{y + 58}', 'none', DNA1, 2.6) + path(f'M49,{y + 12} V{y + 58}', 'none', DNA2, 2.6)
        if not red:
            b += line(33, y + 35, 49, y + 35, RED, 4)
        b += (T(132, y + 32, a1, 12.5, INK) + T(132, y + 50, a2, 12.5, INK) if a2 else T(132, y + 40, a1, 12.5, INK)) + arrow(198, y + 35, 223, y + 35, MUTED, 2.6, 9)
        b += T(318, y + 32, p1, 12.5, INK) + T(318, y + 50, p2, 12.5, INK) + (_prot(0, 248, y + 36, 0.72) if red else circle(248, y + 36, 13, 'none', GRAY, 1.6) + line(239, y + 45, 257, y + 27, RED, 2.2))
        b += arrow(394, y + 35, 419, y + 35, MUTED, 2.6, 9) + _flower(456, y + 36, 0.92, red, False) + T(566, y + 32, t1, 12.5, INK) + T(566, y + 50, t2, 12.5, INK, weight=700)
    return svg(680, 184, b)


# ── 2절: 전사와 번역 ──────────────────────────────────────
def _wave(x0, x1, y, amp=5, n=5, c=RNA_C, w=3.4):
    pts = [(x0 + (x1 - x0) * i / 60, y + amp * math.sin(2 * math.pi * n * i / 60)) for i in range(61)]
    return path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), 'none', c, w)


def _ribosome(x, y, s=1.0, plain=False):
    """리보솜. (x, y) = RNA가 지나가는 자리의 가운데"""
    a, c, ln = ('#eceef3', '#d3d8e2', INK) if plain else (RIBO1, RIBO2, RIBOLN)
    b = path('M-34,-3 C-40,-34 -22,-46 0,-44 C22,-46 40,-34 34,-3Z', a, ln, 1.5) + path('M-30,4 H30 C34,18 20,24 0,23 C-20,24 -34,18 -30,4Z', c, ln, 1.5)
    return group(b, x, y, s)


def _chain(pts, r=7.5, plain=False):
    b = path('M' + ' L'.join(f'{x},{y}' for x, y in pts), 'none', INK if plain else '#8a94a6', 2.6)
    for i, (x, y) in enumerate(pts):
        b += bead(x, y, (0, 3, 1, 2, 4, 0, 2, 5, 1)[i % 9], r, plain)
    return b


def fig_flow():
    b = rect(2, 2, 676, 246, CYTO, MEMB, 26, 2.2) + ellipse(196, 125, 178, 108, '#efe8f9', 'none', 0)
    edge = [(196 + 178 * math.cos(math.radians(a)), 125 + 108 * math.sin(math.radians(a))) for a in range(21, 371, 2)]
    b += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in edge), 'none', NUC[1], 2.6)
    b += T(196, 40, '핵', 13.5, NUC[1], weight=700) + T(520, 28, '세포질', 13.5, MEMB, weight=700)
    b += helix(92, 76, 236, 13, 4, (DNA1, DNA2), True, False, 2.8) + T(70, 81, 'DNA', 12.5, DNA1, weight=700)
    b += arrow(196, 98, 196, 132, INK, 3.4, 11) + rect(212, 102, 48, 24, '#ffffff', INK, 6, 1.2) + T(236, 119, '전사', 13, INK, weight=700)
    b += _wave(92, 300, 154) + T(66, 158, 'RNA', 12.5, RNA_C, weight=700) + T(196, 184, 'DNA의 정보를 RNA로 옮긴다', 12, INK)
    # 핵공을 지나 세포질로
    b += arrow(312, 154, 408, 154, RNA_C, 3, 10) + T(430, 120, 'RNA가 핵 밖으로', 12, INK) + T(430, 136, '나간다', 12, INK)
    b += _wave(430, 654, 196, 4, 5) + _ribosome(548, 196, 1.0) + T(548, 238, '리보솜', 12.5, RIBOLN, weight=700)
    b += _chain([(552, 164), (562, 146), (556, 128), (570, 113), (588, 106), (606, 112), (624, 104)])
    b += T(606, 86, '단백질', 12.5, INK, weight=700) + rect(484, 96, 48, 24, '#ffffff', INK, 6, 1.2) + T(508, 113, '번역', 13, INK, weight=700)
    b += T(612, 158, '아미노산이', 12, INK, 'start') + T(612, 174, '이어진다', 12, INK, 'start') + line(608, 158, 572, 146, GRAY, 1)
    return svg(680, 252, b)


def _tiles(x, y, seq, w=26, gap=6, plain=False, size=12.5, hide=()):
    """염기 배열을 네모로 늘어놓는다. 돌려주는 값: (그림, 각 네모의 가운데 x)"""
    b, xs, hide = '', [], dict(hide)
    for i, s in enumerate(seq):
        b += base(x + i * (w + gap), y, w, 24, hide.get(i, s), plain, size)
        xs.append(x + i * (w + gap) + w / 2)
    return b, xs


def fig_trans():
    tmpl = 'GTACAAACCGTTC'[0:13]
    n, dx, x0 = len(tmpl), 42, 92
    op = range(3, 11)                                           # 풀린 자리
    X = [x0 + dx * i for i in range(n)]
    ty = [40 if i in op else 98 for i in range(n)]
    b = path(f'M{x0 - 24},98 H{X[2]} C{X[2] + 22},98 {X[3] - 24},40 {X[3]},40 H{X[10]} C{X[10] + 24},40 {X[11] - 22},98 {X[11]},98 H{X[-1] + 24}', 'none', DNA2, 5)
    b += line(x0 - 24, 170, X[-1] + 24, 170, DNA1, 5)
    for i, s in enumerate(tmpl):
        b += base(X[i] - 14, ty[i] + 3, 28, 24, PAIR[s], size=13) + base(X[i] - 14, 143, 28, 24, s, size=13)
        if i in op:
            b += line(X[i], 132, X[i], 143, INK, 1.2, '2 2') + base(X[i] - 14, 108, 28, 24, RNA_PAIR[s], size=13)
        else:
            b += line(X[i], 125, X[i], 143, INK, 1.2, '2 2')
    b += line(X[3] - 18, 105, X[10] + 12, 105, RNA_C, 5) + arrow(X[10] + 10, 105, X[10] + 27, 105, RNA_C, 5, 10)
    b += T(X[-1] + 44, 103, 'DNA', 13, DNA2, weight=700) + T(X[-1] + 44, 174, 'DNA', 13, DNA1, weight=700) + T(68, 199, 'RNA로 정보를 옮기는 가닥', 12, DNA1, 'start', 700)
    b += T((X[3] + X[10]) / 2, 91, '새로 만들어지는 RNA', 12.5, RNA_C, weight=700)
    for i, (d, r) in enumerate((('A', 'U'), ('T', 'A'), ('G', 'C'), ('C', 'G'))):
        x = 262 + i * 100
        b += base(x, 184, 24, 22, d, size=12.5) + arrow(x + 28, 195, x + 44, 195, MUTED, 2, 7) + base(x + 48, 184, 24, 22, r, size=12.5)
    return svg(680, 180, group(b, 0, -30))


def fig_ex_strand():
    b = ''
    for y, n, seq in ((8, '가닥 1', 'ACGTTC'), (46, '가닥 2', 'TGCAAG'), (102, 'RNA', 'UGCAAG')):
        t, xs = _tiles(60, y, seq, 26, 6, True)
        b += line(54, y + 12, 254, y + 12, GRAY, 1.4) + t + T(26, y + 17, n, 12, INK, weight=700)
    for x in xs:
        b += line(x, 32, x, 46, INK, 1, '2 2')
    b += arrow(157, 76, 157, 96, INK, 2, 8) + T(166, 92, '전사', 12, INK, 'start', 700)
    return svg(262, 132, b)


# ── 3절: 유전 암호 ────────────────────────────────────────
AMINO = {'AUG': ('메싸이오닌', 0), 'UUU': ('페닐알라닌', 1), 'GGC': ('글라이신', 2), 'AAG': ('라이신', 3)}


def fig_code():
    rna = 'AUGUUUGGCAAG'
    rev = {v: k for k, v in RNA_PAIR.items()}
    b = ''
    for k in range(4):
        x = 104 + 142 * k
        cod = rna[3 * k:3 * k + 3]
        b += rect(x - 8, 4, 128, 118, ('#fdf6f5', '#fffaf0', '#f3faf4', '#f3f6fd')[k], CARDLN, 7, 1)
        t, xs = _tiles(x + 6, 12, ''.join(rev[c] for c in cod), 28, 8)
        u, _ = _tiles(x + 6, 62, cod, 28, 8)
        b += line(x - 6, 9, x + 118, 9, DNA1, 4) + line(x - 6, 90, x + 118, 90, RNA_C, 4) + t + u
        for xx in xs:
            b += line(xx, 37, xx, 61, INK, 1.2, '2 2')
        b += path(f'M{x + 6},97 V103 H{x + 106} V97', 'none', INK, 1.4) + T(x + 56, 117, '코돈', 11.5, INK)
        nm, c = AMINO[cod]
        b += arrow(x + 56, 126, x + 56, 146, MUTED, 2.4, 8)
        if k < 3:
            b += line(x + 56, 164, x + 198, 164, '#8a94a6', 5)
        b += bead(x + 56, 164, c, 14) + T(x + 56, 194, nm, 12.5, INK, weight=700)
    b += T(44, 29, 'DNA', 13, DNA1, weight=700) + T(44, 79, 'RNA', 13, RNA_C, weight=700) + T(44, 169, '단백질', 13, INK, weight=700) + T(44, 54, '전사', 12, MUTED) + T(44, 140, '번역', 12, MUTED)
    return svg(680, 200, b)


def fig_insulin():
    b = ''
    for k, s in enumerate(('사람의 인슐린 유전자', '유전자를 대장균에 넣는다', '대장균이 사람의 인슐린을 만든다')):
        x = 2 + 232 * k
        cx = x + 106
        b += _card(x, 212, 122) + T(cx, 114, s, 12.5, INK, weight=700)
        if k < 2:
            b += arrow(x + 213, 58, x + 230, 58, MUTED, 2.6, 9)
    b += rect(48, 34, 120, 44, '#fbe0e0', '#b8443f', 6, 1.2) + helix(34, 56, 148, 13, 2.5, (DNA1, DNA2), True, False, 2.6)
    for k, x0 in ((1, 340), (2, 558)):
        b += rect(x0 - 62, 28, 124, 56, '#e8f3dc', '#6f8f4a', 28, 2) + path(f'M{x0 + 62},50 q14,-10 26,0', 'none', '#6f8f4a', 1.6)
        b += path(f'M{x0 - 40},56 C{x0 - 46},40 {x0 - 18},42 {x0 - 22},56 C{x0 - 18},70 {x0 - 46},70 {x0 - 40},56Z', 'none', DNA1, 2.4) + path(f'M{x0 - 24},49 q4,7 0,14', 'none', '#b8443f', 4.4)
    b += group(helix(-20, 0, 40, 6, 1, (DNA1, DNA2), True, False, 2), 266, 20) + arrow(284, 26, 312, 46, RED, 2.4, 8)
    for x, y in ((556, 46), (578, 58), (560, 68), (600, 50), (596, 70), (642, 34), (648, 74)):
        b += circle(x, y, 5.4, '#f7b4b4', '#b8443f', 1.2)
    return svg(680, 128, b)


# ── 4절: 유전자 이상 ──────────────────────────────────────
def _rbc(x, y, s=1.0, plain=False):
    f, ln, c = ('#ffffff', INK, '#d3d8e2') if plain else ('#e8706a', '#9c2f28', '#f4a9a4')
    return circle(x, y, round(22 * s, 1), f, ln, 1.6) + circle(x, y, round(10 * s, 1), c, 'none', 0)


def _sickle(x, y, s=1.0, plain=False):
    f, ln = ('#ffffff', INK) if plain else ('#e8706a', '#9c2f28')
    return group(path('M-26,12 C-18,-22 18,-24 28,8 C16,-6 -8,-8 -26,12Z', f, ln, 1.6), x, y, s, -18)


def _hemo(x, y, stick):
    b = ''
    if stick:
        for i in range(6):
            for j in range(2):
                b += circle(x - 32 + 13 * i, y - 6 + 12 * j + (3 if i % 2 else 0), 6, '#f7b4b4', '#b8443f', 1.2)
        return b
    for dx, dy in ((-28, -10), (-8, 8), (10, -12), (28, 6), (-26, 14), (12, 14)):
        b += circle(x + dx, y + dy, 6, '#f7b4b4', '#b8443f', 1.2)
    return b


def fig_sickle():
    cols = ((128, 'DNA'), (254, 'RNA'), (372, '아미노산'), (490, '헤모글로빈'), (614, '적혈구'))
    b = ''
    for x, t in cols:
        b += T(x, 18, t, 13, BLUE, weight=700)
    for k, (nm, d, r, aa, c, hb, cell) in enumerate((('정상', 'CTC', 'GAG', '글루탐산', 3, '서로 떨어져 있다', '둥근 모양'), ('환자', 'CAC', 'GUG', '발린', 1, '길게 달라붙는다', '낫 모양'))):
        y = 28 + 96 * k
        b += rect(2, y, 676, 88, CARD if not k else '#fdf4f3', CARDLN if not k else '#e0b3af', 8, 1.1) + T(36, y + 48, nm, 13.5, INK if not k else RED, weight=700)
        for x, seq, ln in ((80, d, DNA1), (206, r, RNA_C)):
            t, xs = _tiles(x, y + 32, seq, 28, 6)
            b += line(x - 6, y + 29, x + 102, y + 29, ln, 4) + t
            if k:
                b += rect(x + 31, y + 25, 34, 36, 'none', RED, 5, 2)
        b += arrow(184, y + 44, 200, y + 44, MUTED, 2.2, 7) + arrow(310, y + 44, 330, y + 44, MUTED, 2.2, 7) + arrow(414, y + 44, 434, y + 44, MUTED, 2.2, 7) + arrow(546, y + 44, 566, y + 44, MUTED, 2.2, 7)
        b += bead(372, y + 36, c, 14) + T(372, y + 72, aa, 12.5, INK, weight=700) + _hemo(490, y + 36, k == 1) + T(490, y + 76, hb, 11.5, INK)
        b += (_sickle(614, y + 38, 1.05) if k else _rbc(614, y + 34)) + T(614, y + 76, cell, 12, INK)
    return svg(680, 216, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_cell():
    kw = ('#ffffff', INK)
    b = rect(4, 4, 256, 142, kw[0], kw[1], 16, 1.6) + ellipse(76, 72, 64, 56, '#f3f4f7', INK, 1.5)
    b += helix(28, 44, 96, 8, 2.5, (INK, '#8a94a6'), True, False, 1.8) + T(76, 32, 'X', 13, INK, weight=700) + arrow(76, 58, 76, 82, INK, 1.8, 8) + T(84, 75, '(가)', 12.5, INK, 'start', 700)
    b += _wave(34, 118, 94, 3.4, 3, INK, 2.2) + T(76, 113, 'Y', 13, INK, weight=700)
    b += _wave(150, 250, 108, 3, 4, INK, 2.2) + _ribosome(200, 108, 0.72, True) + _chain([(202, 84), (210, 71), (204, 58), (214, 47), (228, 42)], 5.4, True)
    b += T(168, 62, '(나)', 12.5, INK, weight=700) + T(243, 38, 'Z', 13, INK, weight=700) + T(200, 139, '리보솜', 11.5, INK)
    b += arrow(126, 94, 148, 104, INK, 1.4, 7)
    return svg(264, 150, b)


def fig_q_base():
    b = ''
    rows = (('DNA', 'CCGAAA', {1: '㉠'}), ('RNA', 'GGCUUU', {4: '㉡'}))
    for i, (n, seq, h) in enumerate(rows):
        t, xs = _tiles(56, 12 + 44 * i, seq, 27, 6, True, 12.5, h)
        b += t + T(26, 29 + 44 * i, n, 12.5, INK, weight=700)
    for x in xs:
        b += line(x, 37, x, 55, INK, 1, '2 2')
    for k, nm in enumerate(('글라이신', '페닐알라닌')):
        x = 56 + 99 * k
        b += path(f'M{x},86 V91 H{x + 93} V86', 'none', INK, 1.2) + arrow(x + 46, 93, x + 46, 107, INK, 1.4, 6) + rect(x + 6, 110, 81, 24, '#ffffff', INK, 12, 1.3) + T(x + 46, 126, nm, 12, INK)
    b += line(149, 122, 161, 122, INK, 1.6) + T(26, 120, '아미노산', 11.5, INK, weight=700)
    return svg(262, 140, b)


def fig_q_sickle():
    b = ''
    for k, (n, r, aa) in enumerate((('정상', 'GAG', '글루탐산'), ('환자', 'GUG', '발린'))):
        y = 6 + 66 * k
        t, _ = _tiles(44, y + 14, r, 24, 4, True)
        b += T(18, y + 31, n, 12.5, INK, weight=700) + t + arrow(130, y + 26, 146, y + 26, INK, 1.5, 7) + T(174, y + 31, aa, 12, INK) + arrow(200, y + 26, 214, y + 26, INK, 1.5, 7)
        b += _sickle(240, y + 30, 0.82, True) if k else _rbc(240, y + 26, 0.86, True)
    return svg(266, 134, b)
