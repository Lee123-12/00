"""통합과학1 Ⅲ-3-01 생명 시스템의 기본 단위: 그림.

색: 세포막의 인지질 = 노랑 계열, 막단백질 = 보라, 물 = 파랑, 물질(포도당·이온·설탕) = 초록·주황. 물질 이동 화살표 = 파랑.
"""
import math
import random
import re

from draw import (BLUE, CYTO, ER, GOLGI, GRAY, GREEN, INK, MEMB, MUTED, NUC, RED, RIBO, VAC, WALL, T, arrow, chloro, circle, ellipse, er, golgi, group,
                  line, mito, node, nucleus, path, poly, rect, ribosomes, smooth, svg)
from geo import clip, grad

CARD, CARDLN = '#f7f9fd', '#c9d2e3'
HEAD, HEADLN, TAIL = '#f2b94f', '#a8741a', '#c9a25f'
PROT, PROTLN = '#cdb9ec', '#7a5aa8'
OUT, IN = '#e8f4fc', '#fdf5e2'                 # 세포 밖, 세포 안
MUSC = ('#f3b1aa', '#a8423a')
SUGAR, SUGARLN = '#f4a24a', '#a35a12'


def _card(x, w, h, y=2):
    return rect(x, y, w, h, CARD, CARDLN, 8, 1.1)


def gray(s):
    """색을 회색으로 바꾼다(시험지처럼 보이게)."""
    def f(m):
        h = m.group(1)
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        v = round(0.3 * r + 0.59 * g + 0.11 * b)
        v = min(255, round(v * 0.96 + 12)) if v > 150 else v
        return f'#{v:02x}{v:02x}{v:02x}'
    return re.sub(r'#([0-9a-fA-F]{6})\b', f, s)


# ── 첫머리: 배추 절이기 ───────────────────────────────────
def _cabbage(x, y, wilt=False):
    """배추 반 포기(단면). (x, y) = 바닥 가운데"""
    sx, sy = (1.16, 0.62) if wilt else (1, 1)
    c = ['#7fb35a', '#a5cf78', '#cbe39b', '#e9f1bd', '#f8f3c9'] if not wilt else ['#8a9f58', '#a9b873', '#c8cd92', '#dfdcab', '#ece4b8']
    b = ''
    for k, f in enumerate(c):
        w, h = 58 - 10 * k, 108 - 15 * k
        w, h = w * sx, h * sy
        d = f'M{x - 10:.1f},{y} C{x - w * 1.25:.1f},{y - h * 0.18:.1f} {x - w * 1.2:.1f},{y - h * 0.92:.1f} {x - w * 0.42:.1f},{y - h:.1f} '
        d += f'Q{x - w * 0.18:.1f},{y - h * 1.08:.1f} {x:.1f},{y - h * 0.98:.1f} Q{x + w * 0.18:.1f},{y - h * 1.08:.1f} {x + w * 0.42:.1f},{y - h:.1f} '
        d += f'C{x + w * 1.2:.1f},{y - h * 0.92:.1f} {x + w * 1.25:.1f},{y - h * 0.18:.1f} {x + 10:.1f},{y}Z'
        b += path(d, f, '#5d7f3a' if not wilt else '#6f7a48', 1.2)
    for dx in (-22, -9, 9, 22):
        b += path(f'M{x + dx * 0.4:.1f},{y - 3} Q{x + dx * sx:.1f},{y - 34 * sy:.1f} {x + dx * 1.1 * sx:.1f},{y - 62 * sy:.1f}', 'none', '#ffffff', 3)
    return b + ellipse(x, y - 2, 15 * sx, 5, '#f7f4e3', '#8c8a5c', 1.1)


def _drop(x, y, s=1.0, f='#7db8ea', ln='#3f7fb8'):
    return group(path('M0,-8 C5,-1 6,2 6,4 A6,6 0 0 1 -6,4 C-6,2 -5,-1 0,-8Z', f, ln, 1), x, y, s)


def fig_open():
    out = ''
    for k, s in enumerate(('소금을 뿌리기 전: 싱싱하고 뻣뻣하다', '소금에 절인 뒤: 물이 나와 숨이 죽는다')):
        ox = 344 * k
        d, f = grad([(0, '#eef6ec'), (1, '#ffffff')])
        b = d + rect(ox + 2, 2, 332, 158, f, 'none', 0, 0) + rect(ox + 2, 132, 332, 30, '#d9c29a', 'none', 0, 0) + line(ox + 2, 132, ox + 334, 132, '#9a7a45', 1.3)
        if k:
            b += ellipse(ox + 168, 136, 128, 11, '#cfe6f7', '#6aa3cf', 1.1)
        b += _cabbage(ox + 168, 134, k == 1)
        if k == 0:
            b += group(path('M-12,-14 H12 L15,14 H-15Z', '#ffffff', '#6f7a8c', 1.4) + path('M-12,-14 Q0,-24 12,-14Z', '#aab1bd', '#6f7a8c', 1.4), ox + 278, 40, 1, 205) + T(ox + 279, 41, '소금', 11, INK, weight=700)
            for x, y in ((244, 62), (252, 72), (236, 74), (228, 60), (244, 84), (220, 72), (232, 92), (218, 86)):
                b += rect(ox + x, y, 3.4, 3.4, '#ffffff', '#8a94a6', 0, 0.8)
        else:
            for x, y in ((62, 118), (82, 104), (258, 106), (276, 120), (96, 124), (242, 124)):
                b += _drop(ox + x, y, 0.95)
        out += clip(ox + 2, 2, 332, 158, b) + T(ox + 168, 180, s, 13, INK, weight=700)
    return svg(680, 186, out)


# ── 1절: 구성 단계와 세포 ─────────────────────────────────
def _muscle(x, y, w=70, n=3, gap=14):
    b = ''
    for k in range(n):
        yy = y + k * gap
        b += rect(x, yy, w, 11, MUSC[0], MUSC[1], 5, 1.1)
        for j in range(1, int(w / 5)):
            b += line(x + j * 5, yy + 1.5, x + j * 5, yy + 9.5, '#dd8d85', 0.7)
        b += ellipse(x + w * (0.3 + 0.2 * k), yy + 5.5, 4.4, 2.8, NUC[0], NUC[1], 0.8)
    return b


def _heart(x, y, s=1.0):
    b = path('M-18,-20 L-18,-38', 'none', '#4f74bd', 6) + path('M4,-20 C4,-36 18,-40 24,-30', 'none', '#c84a42', 6.5) + path('M-6,-22 L-10,-36', 'none', '#6b8fd0', 4.5)
    b += path('M0,-18 C-6,-30 -30,-28 -28,-6 C-26,10 -8,22 4,30 C14,20 30,8 30,-8 C30,-26 8,-30 0,-18Z', '#e47b73', '#9e2f2a', 1.5)
    return group(b + path('M-2,-14 C-6,0 -2,14 4,26', 'none', '#b5453e', 1), x, y, s)


def _circulatory(x, y, s=1.0, plain=False):
    """사람 윤곽(발 가운데가 (x, y)). plain이 아니면 심장과 혈관을 그린다."""
    f, ln = ('#f3cfae', '#9b6b46') if plain else ('#fbf1e8', '#d0b39a')
    b = circle(0, -112, 13, f, ln, 1.4)
    b += path('M-20,-92 Q0,-100 20,-92 L24,-48 L14,-46 L13,-6 L3,-6 L0,-40 L-3,-6 L-13,-6 L-14,-46 L-24,-48Z', f, ln, 1.4)
    b += path('M-22,-90 L-30,-52 L-25,-50 L-16,-80', f, ln, 1.3) + path('M22,-90 L30,-52 L25,-50 L16,-80', f, ln, 1.3)
    if not plain:
        for c, o in (('#c84a42', 1.6), ('#4f74bd', -1.6)):
            for ex, ey in ((0, -110), (-27, -52), (27, -52), (-8, -8), (8, -8)):
                mx, my = (3 + ex) / 2, (-78 + ey) / 2
                b += path(f'M{3 + o:.1f},-78 Q{mx + o * 2:.1f},{my:.1f} {ex + o:.1f},{ey:.1f}', 'none', c, 1.7)
        b += _heart(3, -78, 0.34)
    return group(b, x, y, s)


def fig_levels():
    items = [('세포', '심장 근육 세포'), ('조직', '근육 조직'), ('기관', '심장'), ('기관계', '순환계'), ('개체', '사람')]
    b = ''
    for k, (n, s) in enumerate(items):
        x = 2 + 139 * k
        cx = x + 60
        b += _card(x, 120, 140)
        b += (_muscle(cx - 36, 52, 72, 1), _muscle(cx - 36, 36, 72, 3, 15), _heart(cx, 62, 0.95), _circulatory(cx, 104, 0.78), _circulatory(cx, 104, 0.78, True))[k]
        b += T(cx, 121, n, 13, BLUE, weight=700) + T(cx, 136, s, 11.5, INK)
        if k < 4:
            b += arrow(x + 121, 64, x + 138, 64, MUTED, 2, 8)
    return svg(680, 144, b)


def _wcell(cx, cy, rx, ry, seed=2):
    def pt(a):
        r = math.radians(a)
        k = 1 + 0.035 * math.sin(3 * r + seed)
        return cx + rx * k * math.cos(r), cy + ry * k * math.sin(r)
    return smooth([pt(360 * i / 40) for i in range(40)], CYTO, MEMB, 2.0), pt


def fig_cells():
    """동물 세포와 식물 세포"""
    b = T(150, 16, '동물 세포', 13, INK, weight=700) + T(512, 16, '식물 세포', 13, INK, weight=700)
    acell, apt = _wcell(150, 136, 126, 104)
    b += acell + er(116, 142, [42, 50, 58], 12, 108) + nucleus(116, 142, 32, 29) + golgi(202, 92, 42, 12)
    b += mito(232, 138, 36, 16, 72) + mito(96, 70, 38, 17, 12) + mito(54, 166, 34, 15, 78) + mito(134, 212, 32, 15, -8)
    b += ribosomes([(222, 194), (229, 200), (221, 204), (246, 170), (186, 48), (162, 72), (64, 114), (52, 136), (72, 204), (196, 224), (250, 106), (40, 184)], 1.7)
    X, Y, Wd, Ht = 404, 26, 214, 216
    b += rect(X, Y, Wd, Ht, WALL[0], WALL[1], 7, 1.6) + rect(X + 7, Y + 7, Wd - 14, Ht - 14, CYTO, MEMB, 5, 1.6)
    b += rect(502, 56, 92, 148, VAC[0], VAC[1], 18, 1.3) + er(471, 158, [30, 37], 118, 208) + nucleus(471, 158, 22, 20) + golgi(448, 86, 34, 8)
    b += mito(434, 112, 30, 14, 62) + chloro(556, 44, 36, 15, 0) + chloro(603, 130, 34, 13, 90) + chloro(550, 222, 36, 14, 4) + chloro(486, 58, 30, 13, -12)
    b += ribosomes([(426, 204), (433, 210), (425, 214), (464, 204), (488, 224), (422, 148), (476, 108)], 1.7)
    names = [('세포막', 40, apt(-56), (411, 48)), ('골지체', 76, (206, 86), (444, 82)), ('미토콘드리아', 110, (230, 124), (429, 108)), ('핵', 144, (142, 148), (452, 162)),
             ('소포체', 178, (157, 166), (439, 176)), ('리보솜', 208, (224, 199), (427, 209)), ('세포질', 238, (190, 222), (464, 230))]
    xc = 336
    for nm, y, pa, pp in names:
        hw = sum(12 * (0.98 if ord(ch) > 0x2000 else 0.55) for ch in nm) / 2 + 4
        b += line(xc - hw, y, pa[0], pa[1], GRAY, 0.9) + circle(pa[0], pa[1], 1.8, GRAY, 'none', 0) + line(xc + hw, y, pp[0], pp[1], GRAY, 0.9) + circle(pp[0], pp[1], 1.8, GRAY, 'none', 0)
        b += T(xc, y + 4.2, nm, 12, INK, weight=700)
    for nm, y, p in (('엽록체', 44, (570, 45)), ('세포벽', 104, (615, 104)), ('액포', 168, (580, 168))):
        b += line(p[0], p[1], 632, y, GRAY, 0.9) + circle(p[0], p[1], 1.8, GRAY, 'none', 0) + T(636, y + 4.2, nm, 12, GREEN, 'start', 700)
    return svg(680, 250, b)


def fig_team():
    """단백질이 만들어져 세포 밖으로 나가는 길"""
    steps = [('핵', '유전 정보', NUC), ('리보솜', '단백질 합성', ('#e8e2f0', RIBO)), ('소포체', '단백질 운반', ER), ('골지체', '모아서 포장', GOLGI), ('세포막', '밖으로 내보냄', ('#f3ebdd', MEMB))]
    b = ''
    for k, (nm, sub, (fc, sc)) in enumerate(steps):
        x = 2 + 140 * k
        b += node(x, 4, 116, 50, nm, fc, sc, INK, 13, 700, 8, 1.5, sub, 11.5, INK)
        if k < 4:
            b += arrow(x + 118, 29, x + 138, 29, MUTED if k == 0 else BLUE, 2.6, 8)
    return svg(680, 58, b)


def fig_ex_cell():
    X, Y, Wd, Ht = 4, 6, 194, 134
    b = rect(X, Y, Wd, Ht, WALL[0], WALL[1], 7, 1.6) + rect(X + 7, Y + 7, Wd - 14, Ht - 14, CYTO, MEMB, 5, 1.5) + rect(X + 84, Y + 22, 88, 88, VAC[0], VAC[1], 14, 1.2)
    b += nucleus(X + 46, Y + 46, 21, 19) + chloro(X + 38, Y + 106, 32, 14, -8) + chloro(X + 130, Y + 121, 32, 12, 0) + chloro(X + 140, Y + 16, 30, 11, 0) + mito(X + 66, Y + 84, 28, 13, 50)
    for L, (px, py), ty in (('A', (X + 56, Y + 40), 24), ('B', (X + Wd - 3, Y + 58), 62), ('C', (X + 70, Y + 88), 100), ('D', (X + 144, Y + 121), 136)):
        b += line(px, py, 226, ty, INK, 1) + circle(px, py, 1.8, INK, 'none', 0) + T(231, ty + 4.4, L, 13, INK, 'start', 700)
    return svg(250, 148, b)


# ── 2절: 세포막의 구조 ────────────────────────────────────
def _lipid(x, y, up=True, k=1.0, hc=HEAD, hl=HEADLN, tc=TAIL):
    """인지질 하나. (x, y) = 머리 가운데, up = 머리가 위"""
    s = 1 if up else -1
    b = path(f'M{x - 1.8 * k:.1f},{y + s * 4 * k:.1f} q{-1.6 * k:.1f},{s * 5 * k:.1f} 0,{s * 9 * k:.1f} t0,{s * 8.4 * k:.1f} M{x + 1.8 * k:.1f},{y + s * 4 * k:.1f} q{1.6 * k:.1f},{s * 5 * k:.1f} 0,{s * 9 * k:.1f} t0,{s * 8.4 * k:.1f}', 'none', tc, 1.5 * k)
    return b + circle(round(x, 1), round(y, 1), round(4.6 * k, 1), hc, hl, 1.1)


def _bilayer(x0, x1, y, skip=(), k=1.0, gap=10.2, **kw):
    """인지질 2중층. y = 가운데, skip = 비워 둘 구간 [(왼쪽, 오른쪽)]"""
    b, n = '', int((x1 - x0) / (gap * k))
    for i in range(n + 1):
        x = x0 + i * gap * k
        if any(a < x < c for a, c in skip):
            continue
        b += _lipid(x, y - 23 * k, True, k, **kw) + _lipid(x, y + 23 * k, False, k, **kw)
    return b


def _channel(x, y, w=46, h=62, f=PROT, ln=PROTLN):
    """가운데가 뚫린 막단백질"""
    a = w / 2
    b = path(f'M{x - 7},{y - h / 2} C{x - a - 6},{y - h / 2 - 7} {x - a - 4},{y - 8} {x - a},{y} C{x - a - 4},{y + 8} {x - a - 6},{y + h / 2 + 7} {x - 7},{y + h / 2} C{x - 3},{y + 12} {x - 3},{y - 12} {x - 7},{y - h / 2}Z', f, ln, 1.4)
    return b + path(f'M{x + 7},{y - h / 2} C{x + a + 6},{y - h / 2 - 7} {x + a + 4},{y - 8} {x + a},{y} C{x + a + 4},{y + 8} {x + a + 6},{y + h / 2 + 7} {x + 7},{y + h / 2} C{x + 3},{y + 12} {x + 3},{y - 12} {x + 7},{y - h / 2}Z', f, ln, 1.4)


def _water(pts, r=2.3):
    return ''.join(circle(x, y, r, '#8cc0ec', 'none', 0) for x, y in pts)


def _scatter(x0, x1, y0, y1, n, seed=1, gap=13):
    """서로 gap보다 가까이 붙지 않게 흩어 놓은 점"""
    rnd, pts = random.Random(seed), []
    for _ in range(4000):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if all(math.hypot(x - a, y - b) > gap for a, b in pts):
            pts.append((round(x, 1), round(y, 1)))
        if len(pts) == n:
            break
    return pts


def fig_membrane():
    b = rect(2, 2, 440, 108, OUT, 'none', 0, 0) + rect(2, 110, 440, 104, IN, 'none', 0, 0)
    b += _water(_scatter(12, 432, 40, 76, 34, 1)) + _water(_scatter(12, 432, 146, 188, 34, 2))
    b += _bilayer(12, 436, 110, ((94, 159), (243, 301)))
    b += _channel(126, 110) + path('M272,78 C246,72 246,100 252,110 C246,122 248,148 272,143 C298,148 296,122 292,110 C298,100 296,72 272,78Z', PROT, PROTLN, 1.4)
    b += T(14, 20, '세포 밖', 13, INK, 'start', 700) + T(14, 206, '세포 안', 13, INK, 'start', 700) + T(434, 206, '파란 점은 물 분자', 11.5, BLUE, 'end')
    b += line(130, 74, 180, 34, PROTLN, 1.2) + line(270, 74, 226, 34, PROTLN, 1.2) + T(203, 28, '막단백질', 12.5, PROTLN, weight=700)
    b += path('M330,82 V74 H424 V82', 'none', HEADLN, 1.2) + line(377, 74, 377, 36, HEADLN, 1.2) + T(377, 28, '인지질 2중층', 12.5, HEADLN, weight=700)
    out = clip(2, 2, 440, 212, b)
    out += _card(454, 224, 212) + T(566, 24, '인지질 한 개', 12.5, INK, weight=700) + _lipid(516, 74, True, 4.2)
    out += line(536, 72, 558, 66, GRAY, 1) + T(562, 62, '머리(친수성)', 12.5, HEADLN, 'start', 700) + T(562, 79, '물과 잘 어울린다', 12, INK, 'start')
    out += line(526, 130, 558, 134, GRAY, 1) + T(562, 132, '꼬리(소수성)', 12.5, HEADLN, 'start', 700) + T(562, 149, '물과 섞이지 않는다', 12, INK, 'start')
    return svg(680, 218, out)


# ── 3절: 확산 ─────────────────────────────────────────────
def _o2(x, y, r=4.6, f='#e2564d', ln='#9c2f28'):
    return circle(round(x - r * 0.75, 1), y, r, f, ln, 1) + circle(round(x + r * 0.75, 1), y, r, f, ln, 1)


def _hexa(x, y, r=7.5, f='#86c98f', ln='#2f7a3d'):
    return poly([(x + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i))) for i in range(6)], f, ln, 1.2)


def fig_diffusion():
    out = ''
    for k, (t, s) in enumerate((('인지질 2중층을 직접 통과한다', '산소, 이산화 탄소처럼 크기가 작은 기체'), ('막단백질을 통해 통과한다', '포도당, 아미노산, 이온'))):
        ox = 344 * k
        b = rect(ox + 2, 26, 332, 94, OUT, 'none', 0, 0) + rect(ox + 2, 120, 332, 74, IN, 'none', 0, 0)
        b += _bilayer(ox + 12, ox + 330, 120, ((ox + 134, ox + 202),) if k else ())
        if k == 0:
            for x, y in ((30, 62), (62, 80), (96, 60), (134, 78), (202, 62), (236, 80), (270, 60), (306, 78)):
                b += _o2(ox + x, y)
            for x, y in ((70, 164), (262, 162)):
                b += _o2(ox + x, y)
            b += arrow(ox + 168, 58, ox + 168, 164, BLUE, 4, 12)
        else:
            b += _channel(ox + 168, 120, 52, 66)
            for x, y in ((30, 62), (62, 78), (96, 60), (132, 74), (204, 74), (238, 60), (272, 78), (306, 62)):
                b += _hexa(ox + x, y)
            for x, y in ((74, 166), (262, 164)):
                b += _hexa(ox + x, y)
            b += arrow(ox + 168, 58, ox + 168, 170, BLUE, 4, 12)
        b += T(ox + 12, 43, '세포 밖', 12, INK, 'start', 700) + T(ox + 326, 43, '농도가 높은 쪽', 12, BLUE, 'end', 700)
        b += T(ox + 12, 187, '세포 안', 12, INK, 'start', 700) + T(ox + 326, 187, '농도가 낮은 쪽', 12, BLUE, 'end', 700)
        out += clip(ox + 2, 26, 332, 168, b) + T(ox + 168, 17, t, 13, INK, weight=700) + T(ox + 168, 212, s, 12.5, INK)
    return svg(680, 218, out)


def fig_ex_transport():
    b = rect(2, 2, 256, 62, '#ffffff', 'none', 0, 0) + rect(2, 64, 256, 62, '#f3f4f7', 'none', 0, 0)
    kw = dict(hc='#ffffff', hl=INK, tc='#8a94a6')
    b += _bilayer(10, 256, 64, ((156, 212),), 1.0, **kw) + _channel(184, 64, 48, 62, '#cfd5e0', INK)
    for x, y in ((40, 14), (62, 24), (84, 12), (106, 24), (28, 28)):
        b += circle(x, y, 4, '#4b5563', 'none', 0)
    b += circle(74, 116, 4, '#4b5563', 'none', 0)
    for x, y in ((158, 14), (184, 12), (212, 16), (236, 12), (140, 22)):
        b += _hexa(x, y, 6.5, '#ffffff', INK)
    b += _hexa(214, 114, 6.5, '#ffffff', INK)
    b += arrow(72, 32, 72, 106, INK, 2.6, 9) + arrow(184, 24, 184, 112, INK, 2.6, 9)
    out = clip(2, 2, 256, 124, b, 6, INK, 1.2)
    return svg(262, 148, out + T(72, 143, 'A의 이동', 12, INK, weight=700) + T(184, 143, 'B의 이동', 12, INK, weight=700))


# ── 4절: 삼투 ─────────────────────────────────────────────
def _utube(ox, hl, hr, sugar):
    """가운데에 막이 있는 U자관. hl, hr = 왼쪽, 오른쪽 물 높이의 y"""
    d = f'M{ox + 14},{hl} V128 Q{ox + 14},166 {ox + 52},166 H{ox + 118} Q{ox + 156},166 {ox + 156},128 V{hr} H{ox + 112} V122 H{ox + 58} V{hl}Z'
    b = path(d, '#cfe6f8', 'none', 0)
    b += _water([(ox + x, y) for x, y in ((24, 136), (36, 148), (48, 134), (60, 156), (72, 140), (30, 122), (46, 118), (24, 104), (40, 96), (66, 130), (100, 146), (114, 156), (126, 140), (140, 150), (122, 116), (146, 126), (134, 100), (96, 132)) if y > (hl if x < 85 else hr) + 6])
    for x, y in sugar:
        b += circle(ox + x, y, 5, SUGAR, SUGARLN, 1.1)
    b += path(f'M{ox + 14},30 V128 Q{ox + 14},166 {ox + 52},166 H{ox + 118} Q{ox + 156},166 {ox + 156},128 V30 M{ox + 58},30 V122 H{ox + 112} V30', 'none', '#6f7a8c', 2.4)
    b += line(ox + 14, hl, ox + 58, hl, '#3f7fb8', 1.8) + line(ox + 112, hr, ox + 156, hr, '#3f7fb8', 1.8)
    return b + line(ox + 85, 122, ox + 85, 166, '#7a5aa8', 3.4, '5 3.4')


def fig_osmosis():
    b = _card(2, 676, 200)
    s1 = ((122, 76), (142, 88), (128, 108), (146, 112), (120, 136), (136, 128), (104, 142), (126, 152), (24, 92))
    s2 = ((122, 62), (142, 78), (126, 98), (146, 106), (120, 130), (136, 122), (104, 142), (126, 152), (24, 118))
    b += _utube(14, 66, 66, s1) + _utube(224, 90, 42, s2) + arrow(184, 100, 222, 100, MUTED, 2.4, 9)
    b += T(99, 188, '처음', 12.5, INK, weight=700) + T(309, 188, '시간이 지난 뒤', 12.5, INK, weight=700)
    b += T(50, 22, '묽은 용액', 11.5, INK) + T(150, 22, '진한 용액', 11.5, INK)
    # 막 가까이
    x = 412
    b += rect(x, 40, 250, 122, '#eaf5fd', CARDLN, 6, 1.1) + T(x + 125, 28, '막을 가까이 보면', 12.5, INK, weight=700)
    for k in range(6):
        b += rect(x + 121, 42 + k * 20.6, 8, 13, PROT, PROTLN, 3, 1)
    b += _water([(x + a, y) for a, y in ((18, 54), (40, 72), (64, 52), (86, 80), (30, 98), (58, 110), (92, 118), (20, 134), (48, 146), (80, 146), (104, 62), (106, 98), (150, 60), (168, 150), (216, 122), (236, 70))], 3)
    for a, y in ((152, 86), (176, 62), (204, 84), (232, 100), (158, 122), (190, 142), (232, 146), (24, 78)):
        b += circle(x + a, y, 7, SUGAR, SUGARLN, 1.2)
    b += arrow(x + 88, 58.6 + 41, x + 172, 58.6 + 41, BLUE, 3.6, 11)
    b += circle(x + 14, 180, 3.2, '#8cc0ec', 'none', 0) + T(x + 21, 184, '물: 통과한다', 11.5, INK, 'start') + circle(x + 110, 180, 5, SUGAR, SUGARLN, 1) + T(x + 119, 184, '설탕: 통과하지 못한다', 11.5, INK, 'start')
    return svg(680, 204, b)


def _rbc(x, y, state, plain=False):
    f, ln, c = ('#ffffff', INK, '#d9dde6') if plain else ('#e8706a', '#9c2f28', '#f4a9a4')
    if state < 0:
        return circle(x, y, 27, f, ln, 1.6)
    if state == 0:
        return circle(x, y, 21, f, ln, 1.6) + circle(x, y, 9.5, c, 'none', 0)
    pts = []
    for i in range(24):
        r = 18.5 if i % 2 == 0 else 13
        a = math.radians(15 * i)
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    return smooth(pts, f, ln, 1.6) + circle(x, y, 5, c, 'none', 0)


def _pcell(x, y, state, plain=False):
    """식물 세포(세포벽 96×60). state: -1 팽팽, 0 보통, 1 세포막이 떨어짐"""
    wf, wl, cf, cl, vf, vl = ('#ffffff', INK, '#ffffff', INK, '#e3e7ee', '#8a94a6') if plain else (WALL[0], WALL[1], CYTO, MEMB, VAC[0], VAC[1])
    a = 3 if state < 0 else 0
    b = rect(x - 48 - a, y - 30 - a, 96 + 2 * a, 60 + 2 * a, wf, wl, 6 + 2 * a, 2)
    if state < 1:
        b += rect(x - 42 - a, y - 24 - a, 84 + 2 * a, 48 + 2 * a, cf, cl, 5 + a, 1.4) + rect(x - 24 - a, y - 18 - a, 60 + 2 * a, 36 + 2 * a, vf, vl, 9, 1.1)
        return b + (nucleus(x - 33 - a, y - 6, 5.6, 5.6, False) if not plain else circle(x - 33 - a, y - 6, 5.6, '#aab1bd', INK, 1))
    b += rect(x - 42, y - 24, 84, 48, '#ffffff' if plain else '#fdf3ea', cl if plain else wl, 5, 0.9)
    b += smooth([(x - 32, y - 4), (x - 24, y - 18), (x - 4, y - 14), (x + 18, y - 19), (x + 32, y - 6), (x + 27, y + 14), (x + 6, y + 18), (x - 18, y + 15), (x - 31, y + 9)], cf, cl, 1.5)
    b += ellipse(x + 6, y, 17, 9.5, vf, vl, 1.1)
    return b + (nucleus(x - 20, y - 1, 5.2, 5.2, False) if not plain else circle(x - 20, y - 1, 5.2, '#aab1bd', INK, 1))


def _flow(x, y, r, state):
    """물이 드나드는 화살표. state < 0 들어감, 0 같음, > 0 나감"""
    b = ''
    if state < 0:
        b += arrow(x - r - 32, y, x - r - 4, y, BLUE, 4, 11) + arrow(x + r + 32, y, x + r + 4, y, BLUE, 4, 11)
    elif state > 0:
        b += arrow(x - r - 4, y, x - r - 32, y, BLUE, 4, 11) + arrow(x + r + 4, y, x + r + 32, y, BLUE, 4, 11)
    else:
        for s in (-1, 1):
            b += arrow(x + s * (r + 24), y - 6, x + s * (r + 4), y - 6, BLUE, 2.2, 7) + arrow(x + s * (r + 4), y + 6, x + s * (r + 24), y + 6, BLUE, 2.2, 7)
    return b


def fig_cells_osmo():
    b = ''
    heads = ('농도가 낮은 용액', '세포 안과 농도가 같은 용액', '농도가 높은 용액')
    r1 = ('부풀다가 터지기도 한다', '모양이 그대로이다', '쭈그러든다')
    r2 = ('팽팽해진다', '모양이 그대로이다', '세포막이 세포벽에서 떨어진다')
    for k in range(3):
        x = 62 + 207 * k
        cx = x + 101
        b += rect(x, 2, 202, 234, ('#eef6fd', CARD, '#fdf3ea')[k], CARDLN, 8, 1.1) + T(cx, 22, heads[k], 12.5, INK, weight=700)
        b += _rbc(cx, 64, k - 1) + _flow(cx, 64, (27, 21, 19)[k], k - 1) + T(cx, 112, r1[k], 12, INK)
        b += line(x + 10, 124, x + 192, 124, CARDLN, 1) + _pcell(cx, 170, k - 1) + _flow(cx, 170, (51, 48, 48)[k], k - 1) + T(cx, 226, r2[k], 12, INK)
    b += T(30, 60, '적혈구', 12.5, RED, weight=700) + T(30, 76, '(동물)', 11.5, INK) + T(30, 166, '식물', 12.5, GREEN, weight=700) + T(30, 182, '세포', 12.5, GREEN, weight=700)
    return svg(680, 240, b)


def fig_ex_plasmo():
    b = ''
    for k, s in enumerate(('용액 A에 넣었을 때', '용액 B에 넣었을 때')):
        x = 66 + 134 * k
        b += _pcell(x, 48, -1 if k == 0 else 1, True) + T(x, 104, s, 12, INK, weight=700)
    b = group(b, 0, 12)
    b += line(120, 14, 110, 27, INK, 1) + line(146, 14, 158, 31, INK, 1) + T(133, 11, '세포벽', 11.5, INK)
    return svg(266, 122, b)


# ── 마무리 문제 ───────────────────────────────────────────
def fig_q_cells():
    # (가) 식물 세포, (나) 동물 세포
    X, Y, Wd, Ht = 4, 12, 122, 100
    b = rect(X, Y, Wd, Ht, WALL[0], WALL[1], 6, 2) + rect(X + 6, Y + 6, Wd - 12, Ht - 12, CYTO, MEMB, 4, 1.3) + rect(X + 54, Y + 20, 54, 58, VAC[0], VAC[1], 10, 1.1)
    b += nucleus(X + 30, Y + 34, 14, 13) + chloro(X + 28, Y + 78, 26, 12, -8) + chloro(X + 86, Y + 86, 26, 10, 0) + mito(X + 44, Y + 60, 18, 8, 50)
    acell, _ = _wcell(204, 62, 58, 50)
    b += acell + nucleus(196, 64, 17, 16) + mito(234, 46, 22, 10, 40) + mito(176, 34, 20, 9, -20) + mito(222, 88, 20, 9, 10)
    b = gray(b)
    b += line(X + 22, Y + 78, 40, 128, INK, 1) + T(40, 141, 'A', 13, INK, weight=700) + line(X + 34, Y + 36, 110, 128, INK, 1) + line(192, 70, 122, 128, INK, 1) + T(116, 141, 'B', 13, INK, weight=700)
    return svg(268, 164, b + T(66, 160, '(가)', 12.5, INK, weight=700) + T(204, 160, '(나)', 12.5, INK, weight=700))


def fig_q_memb():
    kw = dict(hc='#ffffff', hl=INK, tc='#8a94a6')
    b = T(8, 16, '세포 밖', 12, INK, 'start', 700) + T(8, 134, '세포 안', 12, INK, 'start', 700)
    b += _bilayer(12, 222, 74, ((78, 146),), 1.15, **kw) + _channel(111, 74, 48, 68, '#cfd5e0', INK)
    b += line(122, 48, 150, 24, INK, 1) + T(156, 24, 'A', 13, INK, 'start', 700)
    b += line(213, 48, 232, 40, INK, 1) + T(236, 42, '㉠', 13, INK, 'start', 700) + line(214, 66, 232, 72, INK, 1) + T(236, 77, '㉡', 13, INK, 'start', 700)
    return svg(258, 140, b)


def fig_q_rbc():
    b = ''
    for k, s in enumerate(('(가)', '(나)', '(다)')):
        x = 42 + 90 * k
        b += _rbc(x, 40, k - 1, True) + T(x, 92, s, 12.5, INK, weight=700)
    return svg(264, 98, b)
