"""변이와 자연선택 그림: 무당벌레, 딱정벌레, 나방, 기린, 핀치, 세균, 낫모양 적혈구.

좌표 (x, y)는 따로 적지 않으면 그림의 가운데이고, s는 크기의 배율이다.
"""
import math

from draw import INK, T, circle, ellipse, group, line, mix, path, poly, rect, svg

# ── 곤충 ──────────────────────────────────────────────────
LADY = {                                    # 무당벌레의 변이: (딱지날개, 점, 점의 자리와 크기)
    'red': ('#d9432f', '#24221f', [(-4.5, -4, 2), (4.5, -4, 2), (-8, 2, 1.9), (8, 2, 1.9), (-3.6, 3.4, 1.9), (3.6, 3.4, 1.9), (-5.4, 8.6, 1.6), (5.4, 8.6, 1.6)]),
    'plain': ('#e8742a', '#24221f', []),
    'two': ('#26231f', '#dc4a34', [(-5.6, -0.6, 3.6), (5.6, -0.6, 3.6)]),
    'four': ('#26231f', '#ee8a3a', [(-5.6, -3.6, 3), (5.6, -3.6, 3), (-4.6, 5.6, 2.5), (4.6, 5.6, 2.5)]),
    'yellow': ('#f0b43a', '#24221f', [(-7, -1, 1.7), (7, -1, 1.7), (-3.4, 5, 1.7), (3.4, 5, 1.7)]),
    'many': ('#e8742a', '#24221f', [(-4, -5.6, 2.1), (4, -5.6, 2.1), (-8.6, -1, 2), (8.6, -1, 2), (-3.4, 0.6, 2.2), (3.4, 0.6, 2.2), (-7.4, 5, 2.1), (7.4, 5, 2.1), (-3, 7.2, 2), (3, 7.2, 2), (0, -8, 1.8)]),
}


def ladybird(x, y, s=1.0, kind='red', rot=0, plain=None):
    """위에서 본 무당벌레 (머리가 위, 지름 약 26)"""
    f, d, spots = LADY[kind] if plain is None else (plain[0], plain[1], LADY[kind][2])
    b = ''.join(line(sx * 9, yy, sx * 15.5, yy + dy, INK, 1.2) for sx in (-1, 1) for yy, dy in ((-4, -3), (1.5, 0.6), (7, 4)))
    b += path('M-2,-14 L-4.6,-18.6 M2,-14 L4.6,-18.6', 'none', INK, 0.9) + ellipse(0, -11.6, 6.4, 4.6, '#24221f', INK, 0.7)
    b += circle(-3.6, -12.4, 1.5, '#f6f0dc', 'none', 0) + circle(3.6, -12.4, 1.5, '#f6f0dc', 'none', 0)
    b += ellipse(0, 1.4, 12.4, 12, f, INK, 1) + ''.join(circle(p, q, r, d, 'none', 0) for p, q, r in spots) + line(0, -10.4, 0, 13.2, '#8a7d70' if f == '#26231f' else INK, 0.9)
    return group(b, x, y, s, rot)


def beetle(x, y, s=1.0, c=('#94cf72', '#3f7a2a'), rot=0):
    """위에서 본 딱정벌레 (머리가 위)"""
    b = ''.join(line(sx * 6, yy, sx * 13.5, yy + dy, INK, 1.1) for sx in (-1, 1) for yy, dy in ((-4, -4), (1, 0.6), (6, 5)))
    b += path('M-2,-14 Q-6,-19 -9,-20 M2,-14 Q6,-19 9,-20', 'none', INK, 0.9) + circle(0, -11.4, 4.2, mix(c[1], '#000000', 0.2), INK, 0.8)
    return group(b + ellipse(0, 2, 8.6, 11, c[0], c[1], 1.2) + line(0, -8.5, 0, 13, c[1], 1), x, y, s, rot)


def moth(x, y, s=1.0, dark=False, rot=0, plain=False):
    """날개를 편 나방 (폭 약 52)"""
    f, d, q = ('#4a453f', '#24211d', '#6b645b') if dark else ('#f3f0e6', '#8d8574', '#6f6858')
    if plain:
        f, d, q = ('#5b6270', INK, '#5b6270') if dark else ('#ffffff', INK, '#ffffff')
    b = ''
    for sx in (-1, 1):
        b += f'<g transform="scale({sx} 1)">' + path('M2,2 C8,3 17,5 18,11 C15,16 6,14 2,9Z', f, d, 0.9) + path('M2,-5 C9,-11 20,-14 26,-12 C26,-6 22,2 14,5 C9,6 4,5 2,3Z', f, d, 1)
        b += ''.join(circle(px, py, r, q, 'none', 0) for px, py, r in ((9, -5, 1), (14, -8, 1.2), (18, -4, 1.1), (12, -1, 0.9), (21, -9, 1), (8, 0, 0.8), (16, 1, 0.8), (9, 8, 0.9), (13, 11, 0.8))) + '</g>'
    b += path('M-1,-9 L-5,-15 M1,-9 L5,-15', 'none', d, 0.9) + ellipse(0, 0, 2.6, 9.5, mix(f, d, 0.35), d, 0.9)
    return group(b, x, y, s, rot)


def insect(x, y, s=1.0):
    b = ''.join(line(dx, 0, dx + sx * 4, 5, INK, 0.9) + line(dx, 0, dx - sx * 4, -5, INK, 0.9) for dx, sx in ((-2, 1), (1.5, -1), (4.5, 1)))
    b += ellipse(0, 0, 7, 3.4, '#5b4a3a', INK, 0.8) + circle(8, -0.5, 2.6, '#5b4a3a', INK, 0.8) + path('M9.5,-2.5 Q12,-7 15,-7', 'none', INK, 0.8)
    return group(b + ellipse(-1, -3.5, 5, 2.2, '#d8e6f2', '#7f9cc4', 0.6, -15), x, y, s)


# ── 기린과 나무 ───────────────────────────────────────────
def giraffe(x, yg, neck, s=1.0, faded=False):
    """오른쪽을 보는 기린. (x, yg) = 몸통 가운데 아래 땅, neck = 목 길이"""
    fill, ln, spot = ('#dfe1e5', '#a6abb4', '#c9cdd4') if faded else ('#f2c66e', '#9a6a2a', '#b9772f')
    yb = -30
    b = ''.join(line(lx, yb + 4, lx + sh, 0, ln, 2.6) for lx, sh in ((-10, -1), (-6, 1), (7, -1), (11, 1)))
    b += path(f'M-14,{yb - 4} Q-19,{yb + 2} -18,{yb + 10}', 'none', ln, 1.2)
    xt, yt = 12 + neck * 0.22, yb - 6 - neck
    b += poly([(6, yb - 6), (14, yb - 2), (xt + 3.5, yt + 3), (xt - 2.5, yt)], fill, ln, 1.1) + ellipse(0, yb, 15, 8.5, fill, ln, 1.2)
    b += ''.join(rect(dx - 2.2, yb + dy - 1.8, 4.4, 3.6, spot, 'none', 1.2, 0) for dx, dy in ((-7, -2), (1, -4), (-2, 3), (7, 1)))
    for t in (0.3, 0.6):
        b += rect(round(8.4 + (xt - 10) * t, 1), round(yb - 5.6 + (yt - yb + 4) * t, 1), 3.4, 3.2, spot, 'none', 1, 0)
    b += line(xt - 1, yt - 1, xt - 2, yt - 6, ln, 1.3) + line(xt + 1.5, yt - 1, xt + 1, yt - 6, ln, 1.3)
    return group(b + ellipse(xt + 4, yt + 0.5, 6.5, 3.4, fill, ln, 1.1, 18) + circle(xt + 2.5, yt - 0.5, 0.8, ln, 'none', 0), x, yg, s)


def tall_tree(x, yg, top, leaves):
    """키 큰 나무. leaves = [(dx, y, r)] (y는 그림 좌표)"""
    b = poly([(x - 3.4, yg), (x + 3.4, yg), (x + 2, top), (x - 2, top)], '#a87f58', '#6f5236', 1)
    return b + ''.join(circle(x + dx, y, r, '#86c274', '#4f8f45', 1) for dx, y, r in leaves)


# ── 핀치와 먹이 ───────────────────────────────────────────
FINCH, FINCH_O = ('#7a6b5c', '#3f362d'), ('#a39a6e', '#5f5a3e')
BEAKS = {'큰 씨': (21, 16, 2, -1), '작은 씨': (9, 9, 1, 0), '선인장': (8, 21, 4.5, 2.5), '곤충': (5, 13, 1, 0), '조상': (12, 12, 1.5, 0)}


def finch(x, y, s=1.0, beak='작은 씨', c=FINCH, left=False):
    """옆에서 본 핀치. beak = BEAKS의 이름(부리 밑 높이, 길이, 끝이 내려가는 정도, 휘는 정도)"""
    h, L, td, cv = BEAKS[beak]
    b = poly([(-18, -2), (-36, 5), (-35, 12), (-16, 7)], c[0], c[1], 1)
    b += path('M-3,13 L-5,25 M5,13 L6,25 M-9,25 H0 M1,25 H10', 'none', '#6b5a48', 1.5)
    b += ellipse(0, 0, 21, 14, c[0], c[1], 1.2, -12) + ellipse(-5, 1, 13, 7.5, mix(c[0], c[1], 0.35), c[1], 0.9, -14) + circle(15, -13, 11, c[0], c[1], 1.2)
    bx, by = 23, -11.5
    up, lo, tx, ty = by - h / 2, by + h / 2, bx + L, by + td
    b += path(f'M{bx},{up:.1f} Q{bx + L * 0.55:.1f},{up + cv:.1f} {tx:.1f},{ty:.1f} Q{bx + L * 0.5:.1f},{lo + cv * 0.6:.1f} {bx},{lo:.1f}Z', '#e6d3a3', '#7d6a45', 1.1)
    b += line(bx, by + h * 0.08, bx + L * 0.78, by + td * 0.8 + h * 0.05, '#7d6a45', 0.8) + circle(18, -16, 2.3, '#ffffff', 'none', 0) + circle(18.6, -16, 1.3, INK, 'none', 0)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def seed(x, y, rx, ry, rot=0):
    return ellipse(x, y, rx, ry, '#a77b4f', '#5e3d1d', 1, rot) + ellipse(x - rx * 0.3, y - ry * 0.35, rx * 0.3, ry * 0.22, '#d9b88f', 'none', 0, rot)


def cactus(x, y, s=1.0):
    b = ellipse(0, 8, 8, 13, '#86c06e', '#3f7a2a', 1.1) + ''.join(circle(dx, dy, 0.8, '#3f7a2a', 'none', 0) for dx, dy in ((-3, 2), (3, 6), (-2, 12), (3, 15), (0, 19)))
    for a in range(0, 360, 60):
        t = math.radians(a)
        b += ellipse(round(4.5 * math.cos(t), 1), round(-7 + 4.5 * math.sin(t), 1), 3.6, 2.2, '#ffd75e', '#c79a12', 0.7, a)
    return group(b + circle(0, -7, 2.4, '#f08a24', 'none', 0), x, y, s)


# ── 세균과 적혈구 ─────────────────────────────────────────
GERM = {'보통': ('#a9d6a0', '#3f7a3a'), '내성': ('#f08a7a', '#a8332a')}


def germ(x, y, s=1.0, kind='보통', rot=0, dead=False, c=None, tail=True):
    """막대 모양 세균 (몸 길이 22). dead = 죽은 세균(회색 점선), c = 색을 따로 줄 때 (채우기, 선)"""
    f, d = c or GERM[kind]
    if dead:
        return group(rect(-11, -5, 22, 10, '#eceef2', '#a6abb4', 5, 1.1, 'stroke-dasharray="3 2.4"') + line(-3.4, -3.4, 3.4, 3.4, '#a6abb4', 1.2) + line(3.4, -3.4, -3.4, 3.4, '#a6abb4', 1.2), x, y, s, rot)
    b = (path('M11,0 q4,-3 7,0 q3,3 6,0', 'none', d, 1) if tail else '') + rect(-11, -5, 22, 10, f, d, 5, 1.2)
    return group(b + ''.join(circle(q, 0.6, 1, d, 'none', 0) for q in (-5, 0, 5)), x, y, s, rot)


def round_cell(x, y, s=1.0):
    return group(ellipse(0, 0, 12, 10.4, '#e06a62', '#a83a34', 1.1) + ellipse(0, 0, 5.6, 4.4, '#f0a29c', 'none', 0), x, y, s)


def sickle_cell(x, y, s=1.0, rot=0):
    """낫 모양으로 휘어진 적혈구"""
    return group(path('M-15,6 C-13,-12 13,-12 15,6 C10,0.6 5,-0.6 0,-0.6 C-5,-0.6 -10,0.6 -15,6Z', '#e06a62', '#a83a34', 1.1), x, y, s, rot)


def fig_sheet():
    """도구를 한 장에 모아 보기 (preview.py evo)"""
    b = ''.join(ladybird(40 + 60 * k, 40, 1.2, n) + T(40 + 60 * k, 76, n, 10) for k, n in enumerate(LADY))
    b += beetle(430, 40) + beetle(480, 40, c=('#b98250', '#6e4a25')) + moth(550, 40) + moth(630, 40, dark=True)
    b += giraffe(40, 200, 16) + giraffe(90, 200, 40) + giraffe(140, 200, 40, faded=True) + tall_tree(200, 200, 100, [(-8, 100, 9), (4, 94, 10), (13, 104, 8), (-2, 112, 7)])
    b += ''.join(finch(280 + 82 * k, 170, 0.9, n, FINCH_O if n == '곤충' else FINCH) + T(280 + 82 * k, 212, n, 10) for k, n in enumerate(BEAKS))
    b += germ(40, 250) + germ(90, 250, kind='내성', rot=20) + germ(140, 250, dead=True) + round_cell(200, 250) + sickle_cell(250, 250) + sickle_cell(300, 250, rot=40)
    b += seed(350, 250, 8, 6) + cactus(400, 245) + insect(450, 250)
    return svg(690, 280, b)
