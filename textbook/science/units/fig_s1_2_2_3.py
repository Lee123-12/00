"""통합과학1 Ⅱ-2-03 자연의 구성 물질 그림

그림 약속: 규산염 사면체는 위에서 본 세모(연파랑)로, 꼭짓점과 가운데의 빨간 점은 산소. 공유한 산소는 진한 빨강 테두리.
아미노산은 색이 다른 구슬, 핵산은 bio.py의 색(인산 노랑, 당 회색, 염기 네 색).
"""
import math

from draw import *  # noqa: F401,F403
from draw import ball, bond, helix, shell_atom
from bio import BASE, DNA1, DNA2, PAIR, base, bead, chain, ladder, nucleotide

CARD_LN = '#c9d2e3'
TET, TET_LN, OX, OX_LN = '#cfe0fb', '#4a6db5', '#e2574c', '#8f2f28'
C30 = math.cos(math.radians(30))


def _next(x, y, color=GRAY):
    return poly([(x, y - 6.5), (x + 9.5, y), (x, y + 6.5)], color)


# ── 규산염 사면체 ─────────────────────────────────────────
def _tri(cx, cy, corners, r=2.3, plain=False, top=True):
    """위에서 본 사면체 하나: 꼭짓점 3개와 가운데(위쪽) 산소"""
    f, ln, o, ol = ('#e6e9ef', INK, '#ffffff', INK) if plain else (TET, TET_LN, OX, OX_LN)
    b = poly(corners, f, ln, 1.1) + ''.join(line(cx, cy, x, y, ln, 0.9) for x, y in corners)
    return b + (circle(cx, cy, r, o, ol, 0.8) if top else '')


def silicate(kind, cx, cy, L=20, r=2.4, plain=False, cols=6, rows=4):
    """규산염 광물의 골격. kind = 'single' 단사슬 / 'double' 복사슬 / 'sheet' 판상 / 'free' 독립형"""
    o, ol = ('#ffffff', INK) if plain else (OX, OX_LN)
    b, dots = '', {}
    if kind == 'free':
        pos = [(-34, -26, 1), (4, -30, 0), (38, -20, 1), (-18, 10, 0), (22, 14, 1), (-44, 26, 1), (52, 24, 0)]
        s = L * 0.62
        for dx, dy, up in pos:
            x, y = cx + dx * L / 20, cy + dy * L / 20
            cs = [(x + s * math.cos(math.radians(a)), y + s * math.sin(math.radians(a))) for a in ((-90, 30, 150) if up else (90, 210, 330))]
            b += _tri(x, y, cs, r, plain) + ''.join(circle(px, py, r, o, ol, 0.8) for px, py in cs)
        return b
    n = {'single': 1, 'double': 2, 'sheet': rows}[kind]
    y0 = cy - (n - 1) * 0.75 * L
    verts = {}
    for j in range(n):
        for k in range(cols + 1):
            down = (k + j) % 2 == 0
            verts[(k, j)] = (cx + (k - cols / 2) * C30 * L, y0 + 1.5 * L * j + (L / 4 if down else -L / 4), down)
    for (k, j), (x, y, down) in verts.items():
        cs = [(x - C30 * L / 2, y + (-L / 4 if down else L / 4)), (x + C30 * L / 2, y + (-L / 4 if down else L / 4)), (x, y + (L / 2 if down else -L / 2))]
        b += _tri(x, y, cs, r, plain)
        for px, py in cs:
            dots[(round(px, 1), round(py, 1))] = dots.get((round(px, 1), round(py, 1)), 0) + 1
    for (px, py), m in dots.items():
        b += circle(px, py, r, o, ol, 0.8)
    return b


def framework(cx, cy, s=30, plain=False, yaw=15, pitch=12):
    """망상 구조: 사면체의 산소 4개를 모두 이웃과 공유하는 입체 그물 (다이아몬드 격자의 규소 자리)"""
    si = []
    for x in range(-1, 2):
        for y in range(-1, 2):
            for z in range(-1, 2):
                for a, c, d in ((0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)):
                    for t in (0, .25):
                        p = (x + a + t, y + c + t, z + d + t)
                        if abs(p[0] - 0.12) < 0.95 and abs(p[1] - 0.12) < 0.72 and abs(p[2] - 0.12) < 0.45:
                            si.append((p, t))
    D = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
    faces, os_ = [], {}
    for p, t in si:
        sg = 1 if t == 0 else -1
        v = [tuple(p[i] + sg * d[i] * 0.125 for i in range(3)) for d in D]
        P = [proj(q, yaw, pitch) for q in v]
        for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
            z = (P[i][2] + P[j][2] + P[k][2]) / 3
            faces.append((z, [(cx + s * P[m][0], cy - s * P[m][1]) for m in (i, j, k)]))
        for q in P:
            os_[(round(q[0], 3), round(q[1], 3))] = q[2]
    f, ln, o, ol = ('#e6e9ef', INK, '#ffffff', INK) if plain else (TET, TET_LN, OX, OX_LN)
    items = [(z, poly(pts, f, ln, 0.8).replace('/>', ' fill-opacity="0.72"/>')) for z, pts in faces]
    items += [(z + 0.05, circle(cx + s * x, cy - s * y, 2.0, o, ol, 0.7)) for (x, y), z in os_.items()]
    return ''.join(q for _, q in sorted(items, key=lambda t: t[0]))


def _tetra_ball(cx, cy, s=38):
    """규산염 사면체의 공 모형 (비스듬히 본 모습)"""
    pts = [(0, 1, 0)] + [(0.94 * math.cos(math.radians(a)), -0.33, 0.94 * math.sin(math.radians(a))) for a in (100, 220, 340)]
    P = [proj(p, 12, 16) for p in pts]
    S = [(cx + s * x, cy - s * y, z) for x, y, z in P]
    b = ''.join(line(S[i][0], S[i][1], S[j][0], S[j][1], TET_LN, 1.1, '4 3') for i in range(4) for j in range(i))
    b += ''.join(bond(cx, cy, x, y) for x, y, z in S)
    order = sorted(range(4), key=lambda i: S[i][2])
    for i in order[:2]:
        b += ball(S[i][0], S[i][1], 13, 'O')
    b += ball(cx, cy, 11, 'Si')
    for i in order[2:]:
        b += ball(S[i][0], S[i][1], 13, 'O')
    return b


def fig_open():
    """단위체가 결합하여 만들어지는 물질"""
    b, cw = '', 218
    names = [('규산염 사면체', '암석을 이루는 광물'), ('아미노산', '몸을 이루는 단백질'), ('뉴클레오타이드', '유전정보를 담은 DNA')]
    for i, (u, m) in enumerate(names):
        x = 3 + 229 * i
        b += rect(x, 2, cw, 128, '#fff', CARD_LN, 8, 1.3)
        if i == 0:
            s = 17
            cs = [(x + 40 + s * math.cos(math.radians(a)), 56 + s * math.sin(math.radians(a))) for a in (-90, 30, 150)]
            b += _tri(x + 40, 56, cs, 3.2) + ''.join(circle(px, py, 3.2, OX, OX_LN, 0.8) for px, py in cs)
            b += silicate('sheet', x + 158, 49, 15.5, 1.9, cols=6, rows=3)
        elif i == 1:
            b += bead(x + 30, 46, 0, 9) + bead(x + 52, 60, 1, 9) + bead(x + 28, 72, 2, 9)
            b += _fold(x + 160, 56, 1.0)
        else:
            b += nucleotide(x + 16, 56, 'A', 22, 7.5)
            b += helix(x + 112, 56, 96, 17, 1.5, (DNA1, DNA2), True, False, 2.8)
        b += arrow(x + 82, 56, x + 104, 56, GRAY, 2.2, 8) if i != 2 else arrow(x + 84, 56, x + 106, 56, GRAY, 2.2, 8)
        b += T(x + 42, 104, u, 11.5, BLUE, weight=700) + T(x + 158, 104, m, 11.5, INK, weight=700)
        b += T(x + 42, 120, '단위체', 10, MUTED) + T(x + 158, 120, '단위체 여러 개가 결합', 10, MUTED)
    return svg(680, 132, b)


FOLD = [(-38, 10), (-30, -6), (-14, -14), (2, -8), (6, 8), (-6, 20), (-20, 14), (-22, 0), (-4, -26), (14, -26), (26, -14), (24, 4), (34, 18), (18, 24)]
KIND = [0, 1, 2, 0, 3, 4, 1, 5, 2, 3, 0, 4, 1, 2]


def _fold(cx, cy, s=1.0, pts=None, kinds=None, r=7, plain=False):
    return chain([(cx + x * s, cy + y * s) for x, y in (pts or FOLD)], kinds or KIND, r, 3, plain)


COL = {'산소': '#f7cdc6', '규소': '#efe0a8', '알루미늄': '#d9e2ee', '철': '#d9b99b', '칼슘': '#e3ecd5', '탄소': '#c9ced8', '수소': '#dbe6fb', '질소': '#cfe0c4', '나머지': '#eef0f4'}
BARS = [('지각', [('산소', 46), ('규소', 28), ('알루미늄', 8), ('철', 6), ('나머지', 12)]), ('사람', [('산소', 65), ('탄소', 18), ('수소', 10), ('질소', 3), ('나머지', 4)])]


def fig_elements():
    """지각과 사람을 이루는 원소의 질량비"""
    x0, W = 66, 604
    b = ''
    for i, (n, parts) in enumerate(BARS):
        y, x = 4 + 50 * i, x0
        b += T(34, y + 25, n, 13.5, INK, weight=700)
        for e, v in parts:
            w = W * v / 100
            b += rect(f'{x:.1f}', y, f'{w:.1f}', 40, COL[e], '#6b7385', 0, 1)
            if w > 75:
                b += T(x + w / 2, y + 25, f'{e} {v} %', 12.5, INK, weight=700)
            elif w > 30:
                b += T(x + w / 2, y + 18, e, 10.5, INK, weight=700) + T(x + w / 2, y + 33, f'{v} %', 10.5, INK)
            elif e == '질소':
                b += T(x + w / 2, y + 18, '질', 9.5, INK, weight=700) + T(x + w / 2, y + 30, '소', 9.5, INK, weight=700)
            x += w
    return svg(680, 98, b)


def fig_four():
    """탄소와 규소의 원자가 전자, 탄소 골격의 여러 모양"""
    b = rect(3, 2, 268, 138, '#fff', CARD_LN, 8, 1.3) + rect(281, 2, 396, 138, '#fff', CARD_LN, 8, 1.3)
    b += T(137, 22, '원자가 전자가 4개인 두 원소', 12.5, INK, weight=700) + T(479, 22, '탄소 원자가 이어지는 여러 가지 모양', 12.5, INK, weight=700)
    b += shell_atom(76, 72, 'C', r0=9, dr=11, e_r=2.8) + shell_atom(196, 72, 'Si', r0=9, dr=11, e_r=2.8)
    b += T(76, 130, '탄소', 12, INK, weight=700) + T(196, 130, '규소', 12, INK, weight=700)

    def mk(pts, bonds, dbl=()):
        s = ''.join(bond(*pts[i], *pts[j], 2 if (i, j) in dbl else 1, 3.2 if (i, j) not in dbl else 2.4) for i, j in bonds)
        return s + ''.join(ball(x, y, 8.5, 'C', True, size=9) for x, y in pts)
    b += mk([(300 + 21 * k, 78 + (8 if k % 2 else -8)) for k in range(5)], [(k, k + 1) for k in range(4)]) + T(342, 124, '사슬 모양', 11.5, INK)
    q = [(418, 77), (439, 69), (460, 77), (481, 69), (439, 46), (460, 99)]
    b += mk(q, [(0, 1), (1, 2), (2, 3), (1, 4), (2, 5)]) + T(436, 124, '가지 모양', 11.5, INK)
    h = [(546 + 23 * math.cos(math.radians(60 * k - 30)), 76 + 23 * math.sin(math.radians(60 * k - 30))) for k in range(6)]
    b += mk(h, [(k, (k + 1) % 6) for k in range(6)]) + T(546, 124, '고리 모양', 11.5, INK)
    b += bond(612, 76, 650, 76, 2, 3.4) + ball(612, 76, 8.5, 'C', True, size=9) + ball(650, 76, 8.5, 'C', True, size=9) + T(631, 124, '2중 결합', 11.5, INK)
    return svg(680, 142, b)


def fig_tetra():
    """규산염 사면체와 결합 방법"""
    b, cw = '', 214
    caps = [('규산염 사면체', '규소 1개를 산소 4개가 둘러싼다'), ('위에서 본 모습', '간단히 세모로 나타낸다'), ('사면체의 결합', '이웃한 사면체가 산소를 함께 가진다')]
    for i, (n, s) in enumerate(caps):
        x = 3 + 230 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 124, '#fff', CARD_LN, 8, 1.3)
        if i == 0:
            b += _tetra_ball(c - 14, 70, 40)
            b += line(c - 2, 30, c + 46, 30, GRAY, 1) + T(c + 49, 34, '산소', 11.5, OX_LN, 'start', 700)
            b += line(c - 5, 63, c + 46, 52, GRAY, 1) + T(c + 49, 56, '규소', 11.5, INK, 'start', 700)
        elif i == 1:
            r = 42
            cs = [(c - 16 + r * math.cos(math.radians(a)), 74 + r * math.sin(math.radians(a))) for a in (-90, 30, 150)]
            b += _tri(c - 16, 74, cs, 5.5) + ''.join(circle(px, py, 5.5, OX, OX_LN, 0.9) for px, py in cs)
            b += line(c - 10, 72, c + 36, 50, GRAY, 1) + T(c + 39, 47, '위쪽 산소', 11, INK, 'start') + T(c + 39, 61, '(아래에 규소)', 10.5, MUTED, 'start')
        else:
            r = 34
            c1, c2 = (c - 30, 62), (c + 30, 78)
            t1 = [(c1[0] + r * math.cos(math.radians(a)), c1[1] + 8 + r * math.sin(math.radians(a))) for a in (-90, 30, 150)]
            c1 = (c1[0], c1[1] + 8)
            sx, sy = t1[1]
            t2 = [(sx, sy), (sx + r * C30 * 2, sy), (sx + r * C30, sy + 0)]
            cc = (sx + r * C30, sy - r * 0.5)
            t2 = [(sx, sy), (sx + 2 * r * C30, sy), (sx + r * C30, sy - 1.5 * r)]
            b += _tri(*c1, t1, 4.2) + _tri(*cc, t2, 4.2) + ''.join(circle(px, py, 4.2, OX, OX_LN, 0.9) for px, py in t1 + t2)
            b += circle(sx, sy, 7.5, 'none', RED, 1.8) + T(sx, sy + 24, '함께 가진 산소', 11.5, RED, weight=700)
        b += T(c, 146, n, 12.5, INK, weight=700) + T(c, 163, s, 11.5, MUTED)
    return svg(680, 168, b)


def fig_silicates():
    """규산염 광물의 다섯 가지 골격"""
    data = [('독립형', '사면체가 하나씩 떨어져 있다', '감람석', 'free'), ('단사슬', '한 줄로 길게 이어진다', '휘석', 'single'), ('복사슬', '두 줄이 나란히 이어진다', '각섬석', 'double'),
            ('판상', '넓은 판 모양으로 이어진다', '흑운모', 'sheet'), ('망상', '입체 그물 모양이다', '석영, 장석', 'net')]
    b, cw = '', 132
    for i, (n, s, m, k) in enumerate(data):
        x = 3 + 135.5 * i
        c = x + cw / 2
        b += rect(x, 2, cw, 168, '#fff', CARD_LN, 8, 1.2)
        if k == 'net':
            b += framework(c, 57, 41)
        elif k == 'free':
            b += silicate('free', c - 2, 58, 19.5, 2.4)
        else:
            b += silicate(k, c, 57, 17, 2.1, cols=7, rows=4)
        b += T(c, 124, n, 13, INK, weight=700) + T(c, 141, s, 10, MUTED) + T(c, 160, m, 12, '#7a5a1a', weight=700)
    return svg(680, 172, b)


def fig_peptide():
    """아미노산 → 폴리펩타이드 → 단백질"""
    b = rect(3, 2, 236, 134, '#fff', CARD_LN, 8, 1.3) + rect(251, 2, 214, 134, '#fff', CARD_LN, 8, 1.3) + rect(477, 2, 200, 134, '#fff', CARD_LN, 8, 1.3)
    b += bead(36, 40, 0, 13) + T(62, 45, '+', 15, INK, weight=700) + bead(88, 40, 1, 13) + arrow(110, 40, 134, 40, GRAY, 2, 8)
    b += chain([(158, 40), (198, 40)], (0, 1), 13, 3.4) + T(62, 72, '아미노산 2개', 11.5, INK) + T(178, 72, '펩타이드 결합', 11.5, RED, weight=700) + line(178, 62, 178, 44, RED, 1.2)
    b += arrow(122, 50, 122, 88, BLUE, 1.6, 7) + T(122, 104, '물 분자가 빠져나온다', 11.5, BLUE, weight=700) + T(122, 125, '① 펩타이드 결합', 12.5, INK, weight=700)
    pts = [(272 + 21.5 * k, 48 + (7 if k % 2 else -7)) for k in range(9)]
    b += chain(pts, KIND[:9], 9.5, 3.2) + T(358, 88, '아미노산이 길게 이어진 사슬', 11.5, INK) + T(358, 104, '(폴리펩타이드)', 11.5, MUTED) + T(358, 125, '② 폴리펩타이드', 12.5, INK, weight=700)
    b += _fold(578, 50, 1.12, r=8) + T(577, 104, '접히고 꼬인 입체 구조', 11.5, INK) + T(577, 125, '③ 단백질', 12.5, INK, weight=700)
    b += _next(240.5, 52) + _next(466.5, 52)
    return svg(680, 138, b)


def fig_order():
    """배열 순서가 다르면 입체 구조가 다르다"""
    A = [0, 1, 2, 3, 0, 4, 1, 2, 3, 4]
    B = [2, 0, 4, 1, 3, 1, 0, 3, 2, 4]
    f1 = [(-34, 12), (-26, -4), (-10, -12), (6, -6), (8, 10), (-6, 18), (20, 20), (32, 8), (28, -10), (14, -22)]
    f2 = [(-52, -6), (-37, 5), (-22, -6), (-7, 5), (8, -6), (23, 5), (38, -6), (46, 11), (30, 21), (14, 17)]
    b = ''
    for i, (k, f, n, s) in enumerate(((A, f1, '단백질 (가)', '둥글게 뭉친 모양'), (B, f2, '단백질 (나)', '길게 늘어난 모양'))):
        y = 34 + 70 * i
        b += rect(3, y - 32, 674, 64, '#fff', CARD_LN, 8, 1.2)
        b += chain([(34 + 24 * j, y) for j in range(10)], k, 9.5, 3.2)
        b += arrow(284, y, 326, y, GRAY, 2.2, 9) + T(305, y - 10, '접힘', 11.5, INK)
        b += _fold(402, y, 1.0, f, k, 7.5) + T(490, y - 4, n, 12.5, INK, 'start', 700) + T(490, y + 14, s + ', 하는 일도 다르다', 11.5, MUTED, 'start')
    return svg(680, 138, b)


def fig_dna():
    """뉴클레오타이드, 폴리뉴클레오타이드, DNA 이중 나선"""
    b = ''
    y = 92
    b += nucleotide(44, y, 'A') + rect(28, y - 22, 114, 44, 'none', MUTED, 6, 0.9, ' stroke-dasharray="3 2"')
    for x, tx, ty, s in ((44, 44, y - 48, '인산'), (119, 119, y - 48, '염기'), (80, 80, y + 50, '당')):
        b += line(x, y - 12 if ty < y else y + 14, tx, ty + 5 if ty < y else ty - 11, GRAY, 1) + T(tx, ty, s, 11.5, INK, weight=700)
    b += T(85, y + 82, '염기: A, G, C, T 가운데 하나', 11, MUTED)
    b += ladder(222, 414, 26, 'ATGCA', 34)
    b += T(318, 194, 'A는 T와, G는 C와 짝을 이룬다', 11, MUTED)
    hx, hy, hl, amp = 566, 14, 158, 25
    b += helix(hx, hy, hl, amp, 1.7, (DNA1, DNA2), True, True, 3.2)
    b += line(hx + 20, hy + 23, 616, hy + 14, GRAY, 1) + T(619, hy + 18, '가닥 1', 11, DNA1, 'start', 700) + line(hx - 20, hy + 23, 512, hy + 14, GRAY, 1) + T(509, hy + 18, '가닥 2', 11, '#5a7cc8', 'end', 700)
    b += line(hx + 8, hy + 96, 616, hy + 104, GRAY, 1) + T(619, hy + 108, '염기쌍', 11, INK, 'start', 700)
    for x, s in ((85, '(가) 뉴클레오타이드'), (318, '(나) 두 가닥을 펼친 모습'), (hx, '(다) DNA의 이중 나선')):
        b += T(x, 218, s, 12.5, INK, weight=700)
    return svg(680, 224, b)


# ── 예제와 문제 ───────────────────────────────────────────
def fig_ex_sil():
    """예제 2: 두 규산염 광물의 골격"""
    b = silicate('single', 66, 44, 20, 2.6, True, cols=6) + T(66, 98, '(가)', 12, INK, weight=700)
    b += silicate('double', 206, 44, 20, 2.6, True, cols=6) + T(206, 98, '(나)', 12, INK, weight=700)
    return svg(272, 104, b)


def fig_ex_pep():
    """예제 3: 아미노산 6개가 이어진 사슬"""
    b = chain([(24 + 38 * k, 34) for k in range(6)], range(6), 12, 3, True, list('가나다가라나'))
    b += line(100 + 19, 34, 119, 58, INK, 1) + T(119, 73, '㉠', 12.5, INK, weight=700) + line(214, 46, 214, 58, INK, 1) + T(214, 73, '㉡', 12.5, INK, weight=700)
    return svg(238, 80, b)


def fig_ex_dna():
    """예제 5"""
    b = ladder(24, 206, 24, 'TCAG', 30, 58, True, {(2, 1): '㉠', (2, 2): '㉡', (2, 3): '㉢'})
    return svg(232, 136, b)


def fig_q_sil():
    """마무리 1"""
    b = silicate('free', 60, 50, 19, 2.5, True) + T(60, 112, '(가)', 12, INK, weight=700)
    b += silicate('sheet', 200, 48, 19, 2.3, True, cols=6, rows=3) + T(200, 112, '(나)', 12, INK, weight=700)
    return svg(272, 118, b)


def fig_q_pep():
    """마무리 2"""
    b = bead(24, 40, 0, 14, True, 'A') + T(50, 45, '+', 14, INK, weight=700) + bead(76, 40, 0, 14, True, 'B') + arrow(98, 40, 128, 40, INK, 1.5, 7)
    b += chain([(152, 40), (198, 40)], (0, 0), 14, 3, True, ['A', 'B']) + T(222, 45, '+', 14, INK, weight=700) + T(248, 45, '물', 13, INK, weight=700)
    b += line(175, 43, 175, 62, INK, 1) + T(175, 77, '결합 ㉠', 11.5, INK, weight=700) + T(50, 77, '아미노산', 11.5, INK)
    return svg(266, 86, b)


def fig_q_elements():
    """마무리 5: 지각과 사람의 원소 질량비"""
    x0, W = 30, 240
    b = ''
    for i, (n, parts) in enumerate((('(가)', [('A', 46), ('B', 28), ('알루미늄', 8), ('기타', 18)]), ('(나)', [('A', 65), ('C', 18), ('수소', 10), ('기타', 7)]))):
        y, x = 6 + 62 * i, x0
        b += T(14, y + 26, n, 12, INK, weight=700)
        for e, v in parts:
            w = W * v / 100
            b += rect(f'{x:.1f}', y, f'{w:.1f}', 42, {'A': '#d5dae3', 'B': '#fff', 'C': '#eef0f4'}.get(e, '#fff'), INK, 0, 1)
            if e in 'ABC':
                b += T(x + w / 2, y + 19, e, 13, INK, weight=700) + T(x + w / 2, y + 35, f'{v} %', 11)
            elif e == '알루미늄':
                b += T(x + w / 2, y + 15, '알루', 8.6) + T(x + w / 2, y + 26, '미늄', 8.6) + T(x + w / 2, y + 38, f'{v}', 10)
            else:
                b += T(x + w / 2, y + 19, e, 10 if w > 22 else 8.2) + T(x + w / 2, y + 35, f'{v}', 10)
            x += w
    return svg(274, 114, b)


def fig_q_dna():
    """마무리 6: DNA의 일부"""
    b = ladder(34, 214, 24, 'AGC', 34, 58, True, {(2, 0): '㉠', (2, 2): '㉡'})
    b += rect(21, 40, 95, 34, 'none', INK, 4, 1, ' stroke-dasharray="4 3"') + T(11, 62, 'X', 13, INK, weight=700)
    return svg(240, 122, b)
