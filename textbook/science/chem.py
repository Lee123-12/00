"""화학 변화 그림 도구: 화학 반응식과 산화·환원 화살표, 수용액 속 이온, 금속 원자, 전자, 알코올램프, 유리관.

색 약속(Ⅰ-2): 산화 = 빨강 OX, 환원 = 파랑 RE. 이온은 종류마다 색이 정해져 있고(ION), 금속 원자는 METAL의 색으로 칠한다.
"""
import re

from draw import INK, T, ball, chs, circle, ellipse, group, line, mix, path, rect, svg
from lab import GLASS

OX, RE = '#c2453a', '#2f5fb8'
OX_F, RE_F = '#fdeceb', '#e9f0fc'

# 이온: (칠, 테두리와 글자)
ION = {'H+': ('#fbd0cb', '#b93a2e'), 'OH-': ('#c9dbf8', '#2f5fb8'), 'Na+': ('#eadff5', '#7650a3'), 'K+': ('#f3dcec', '#a14a86'), 'Cl-': ('#d8edd4', '#43803f'), 'Cu^2+': ('#a9d3f5', '#1f62a8'), 'Ag+': ('#e6e9ef', '#606b7d'),
       'NO3-': ('#fdf1cb', '#97761a'), 'Zn^2+': ('#dedaf3', '#5d52a3'), 'SO4^2-': ('#fde6cd', '#a8621c'), 'Mg^2+': ('#dcebea', '#3f7f7a'), 'Fe^2+': ('#e2ecd2', '#5f7a2c'), 'CO3^2-': ('#efe3d2', '#7a5a2e'), 'Ca^2+': ('#f3e0d6', '#96553a')}
METAL = {'Cu': ('#e0966a', '#8a4520'), 'Ag': ('#dfe3ea', '#6b7488'), 'Zn': ('#c3cbd8', '#55607a'), 'Mg': ('#d9dee6', '#66718a'), 'Fe': ('#a9b0bc', '#444d5e')}

# 지시약 색: 산성, 중성, 염기성일 때 (용액의 칠)
BTB = ('#f8e07a', '#9ed48f', '#86b3ec')
PHEN = ('#f3f7fb', '#f3f7fb', '#f08bb4')
METHYL = ('#ee8474', '#f8d765', '#f8d765')
LITMUS_R, LITMUS_B = '#e78f96', '#8fb0e6'
ACID, NEUT, BASE = '#b4442f', '#3b7a35', '#2f5fb8'       # 액성을 쓰는 글자 색

# 본고딕(굵게)의 글자 폭(em). 반응식에서 화살표를 화학식의 가운데에 맞출 때 쓴다.
_W = dict(zip('ABCDEFGHIKLMNOPRSTUVWXYZabcdefghiklmnoprstuvwxyz()', (.641, .681, .656, .714, .615, .585, .717, .757, .33, .686, .578, .853, .749, .77, .667, .682, .624, .625, .748, .619, .915, .627, .58, .613,
                                                                          .591, .644, .527, .644, .581, .372, .597, .64, .304, .604, .315, .964, .641, .626, .644, .436, .495, .421, .637, .576, .863, .562, .574, .511, .378, .378)))


def fw(f, size, charge=True):
    """화학식 f를 size 크기로 굵게 썼을 때의 폭"""
    base, _, ch = f.partition('^')
    if not ch and len(f) > 1 and f[-1] in '+-':
        base, ch = f[:-1], f[-1]
    w, sub = 0, False
    for k, c in enumerate(base):
        sub = c.isdigit() and k > 0 and (base[k - 1].isalpha() or base[k - 1] == ')' or sub)
        w += 0.59 * (0.72 if sub else 1) if c.isdigit() else _W.get(c, 0.6)
    return size * (w + 0.7 * 0.59 * len(ch) * charge)


def eq(x, y, s, size=15, color=INK, arrow_w=34, cmap=None):
    """화학 반응식을 왼쪽 x에서부터 쓴다. s = '2CuO + C -> 2Cu + CO2', cmap = {화학식: 색}.
    돌려주는 값: (그림, [화학식마다 가운데 x], 오른쪽 끝)"""
    b, mids = '', []
    for tok in s.split():
        if tok == '->':
            b += line(x + 7, y - size * 0.34, x + arrow_w - 6, y - size * 0.34, color, 1.7) + path(f'M{x + arrow_w - 11},{y - size * 0.34 - 4} l6,4 l-6,4', 'none', color, 1.7)
            x += arrow_w
        elif tok == '+':
            b += T(x + size * 0.62, y, '+', size, color, weight=700)
            x += size * 1.24
        else:
            n, f = re.match(r'(\d*)(.+)', tok).groups()
            w0, w = 0.59 * size * len(n), fw(f, size)
            b += T(round(x, 1), y, n + chs(f, size), size, (cmap or {}).get(f, color), 'start', 700)
            mids.append(round(x + w0 + w / 2, 1))
            x += w0 + w
    return b, mids, x


def eq_w(s, size=15, arrow_w=34):
    return eq(0, 0, s, size, arrow_w=arrow_w)[2]


def mids(cx, s, size=15, arrow_w=34):
    """가운데가 cx인 반응식에서 화학식마다 가운데 x (입자 그림을 화학식에 맞출 때)"""
    return eq(cx - eq_w(s, size, arrow_w) / 2, 0, s, size, arrow_w=arrow_w)[1]


def link(x1, x2, y, h, label, color, up=True, size=11.5):
    """반응 전의 물질(x1)과 반응 후의 물질(x2)을 잇는 ㄷ자 화살표. 글은 화살표 바깥쪽에 쓴다. y = 화학식 쪽 끝, h = 높이"""
    s = -1 if up else 1
    y2 = y + s * h
    b = path(f'M{x1},{y} V{y2} H{x2} V{y + s * 5}', 'none', color, 1.7) + path(f'M{x2 - 4},{y + s * 7} L{x2},{y} L{x2 + 4},{y + s * 7}Z', color, color, 0.6)
    return b + T((x1 + x2) / 2, y2 - 5 if up else y2 + size + 3, label, size, color, weight=700)


def redox(cx, y, s, ox=None, red=None, size=15, h=13, top='ox', arrow_w=34, ts=11.5):
    """산화·환원 화살표를 그린 화학 반응식. ox·red = (반응 전 화학식 번호, 반응 후 화학식 번호, 글). y = 글자의 밑줄, top = 위에 그릴 쪽.
    차지하는 높이: 위로 size + h + ts + 5, 아래로 0.42·size + h + ts + 6"""
    x = cx - eq_w(s, size, arrow_w) / 2
    b, m, _ = eq(x, y, s, size, arrow_w=arrow_w)
    for who, color, up in ((ox, OX, top == 'ox'), (red, RE, top != 'ox')):
        if who:
            i, j, t = who
            b += link(m[i], m[j], y - size * 1.0 if up else y + size * 0.42, h, t, color, up, ts)
    return b


# ── 입자 ──────────────────────────────────────────────────
def aq(x, y, f, r=12, size=None, plain=False):
    """수용액 속 이온"""
    c, d = ('#ffffff', INK) if plain else ION[f]
    size = size or round(min(r * 0.86, 1.78 * r / max(fw(f, 1), 1)), 1)
    return circle(x, y, r, c, d, 1.2) + T(x, y + size * 0.36, chs(f, size), size, d, weight=700)


def atom(x, y, f, r=12, size=None):
    """금속 원자"""
    c, d = METAL[f]
    size = size or round(r * 0.86, 1)
    return circle(x, y, r, c, d, 1.2) + T(x, y + size * 0.36, f, size, mix(d, '#000000', 0.35), weight=700)


def oxide(x, y, f, r=12, rot=0, ro=None):
    """금속 원자와 산소 원자가 하나씩 붙은 산화물(CuO, MgO)"""
    ro = ro or round(r * 0.86, 1)
    return group(ball(ro, 0, ro, 'O') + atom(-r, 0, f, r), x, y, 1, rot)


def electron(x, y, r=5.4):
    return circle(x, y, r, '#ffd95e', '#b8860b', 1) + line(x - r * 0.5, y, x + r * 0.5, y, '#6b4a00', 1.3)


def water(x, y, size=10.5):
    """중화 반응으로 생긴 물 분자"""
    return ellipse(x, y, size * 1.5, size, '#ffffff', '#7a94b8', 1.1) + T(x, y + size * 0.36, chs('H2O', size), size, '#44546e', weight=700)


# ── 기구 ──────────────────────────────────────────────────
def fire(x, y, h=30, c1='#f7a84a', c2='#ffe9a8', ln='#d9762a'):
    """불꽃. y = 아래 끝"""
    w = h * 0.42
    return (path(f'M{x},{y} C{x - w * 1.6},{y - h * 0.25} {x - w * 0.6},{y - h * 0.6} {x},{y - h} C{x + w * 0.6},{y - h * 0.6} {x + w * 1.6},{y - h * 0.25} {x},{y}Z', c1, ln, 1)
            + path(f'M{x},{y - 2} C{x - w * 0.7},{y - h * 0.2} {x - w * 0.3},{y - h * 0.4} {x},{y - h * 0.6} C{x + w * 0.3},{y - h * 0.4} {x + w * 0.7},{y - h * 0.2} {x},{y - 2}Z', c2, 'none', 0))


def lamp(x, y, s=1.0, on=True):
    """알코올램프. (x, y) = 바닥 가운데, 심지 끝은 y − 40"""
    b = path('M-20,0 C-24,-12 -18,-22 -7,-25 H7 C18,-22 24,-12 20,0Z', '#eaf3fb', GLASS, 1.4) + path('M-20.6,-8 C-19,-12 19,-12 20.6,-8 L20,-1 H-20Z', '#cfc4ea', 'none', 0)
    b += rect(-7.5, -31, 15, 7, '#b9a37c', '#6b5836', 1.5, 1) + rect(-2, -38, 4, 8, '#f3ead6', '#8a7a55', 0.5, 0.8) + line(0, -31, 0, -10, '#e4d9bf', 1.6)
    return group(b + (fire(0, -36, 30) if on else ''), x, y, s)


def plate(x, y, w, h, c, rot=0, tilt=9):
    """비스듬히 놓인 금속판. c = (칠, 테두리)"""
    return group(path(f'M{-w / 2},{h / 2} L{-w / 2 + tilt},{-h / 2} H{w / 2 + tilt} L{w / 2},{h / 2}Z', c[0], c[1], 1.2), x, y, 1, rot)


def fig_sheet():
    b = redox(170, 60, '2CuO + C -> 2Cu + CO2', (1, 3, '산소를 얻음: 산화'), (0, 2, '산소를 잃음: 환원'))
    b += redox(500, 60, 'Cu + 2Ag+ -> Cu^2+ + 2Ag', (0, 2, '전자를 잃음: 산화'), (1, 3, '전자를 얻음: 환원'))
    b += ''.join(aq(24 + 34 * k, 140, f, 14) for k, f in enumerate(ION)) + ''.join(atom(24 + 34 * k, 180, f, 14) for k, f in enumerate(METAL)) + electron(210, 180) + lamp(280, 210) + plate(380, 180, 60, 26, METAL['Cu']) + ellipse(460, 180, 20, 6, '#333', 'none', 0)
    return svg(680, 216, b)
