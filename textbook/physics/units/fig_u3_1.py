"""Ⅲ-1 빛의 중첩과 간섭: 그림

색 약속: 파동 1 = 파랑, 파동 2 = 주황, 합성파 = 검정 굵은 선, 물결파의 마루 = 실선, 골 = 점선,
상쇄 간섭이 일어나는 곳(마디선) = 연한 빨강 띠, 보강 간섭 = 검은 점, 상쇄 간섭 = 흰 점,
흰빛 광선 = 노랑, 레이저 빛과 간섭무늬 = 실제 빛의 색
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import panel

W1, W2 = BLUE, ORANGE           # 파동 1, 파동 2
NODE = '#efa3a3'                # 상쇄 간섭이 일어나는 곳을 이은 선
RAY = '#e0a526'                 # 흰빛 광선
LASER_R, LASER_G, LASER_B = '#e53935', '#2e9e44', '#3b5bd6'
SCREEN_BG = '#1d2029'
FILM = '#cfe3f3'                # 얇은 막(비눗물, 코팅 막)
GLASS = '#e6eef6'
LAM = I('λ')


# ── 공용 도구 ─────────────────────────────────────────────
def _g(lam, mu, s1, s2):
    return math.exp(-0.5 * ((lam - mu) / (s1 if lam < mu else s2)) ** 2)


def _xyz(lam):
    """CIE 1931 등색 함수의 근사식(Wyman 등, 2013)"""
    x = 1.056 * _g(lam, 599.8, 37.9, 31.0) + 0.362 * _g(lam, 442.0, 16.0, 26.7) - 0.065 * _g(lam, 501.1, 20.4, 26.2)
    y = 0.821 * _g(lam, 568.8, 46.9, 40.5) + 0.286 * _g(lam, 530.9, 16.3, 31.1)
    z = 1.217 * _g(lam, 437.0, 11.8, 36.0) + 0.681 * _g(lam, 459.0, 26.0, 13.8)
    return x, y, z


def _lin_rgb(X, Y, Z):
    return (3.2406 * X - 1.5372 * Y - 0.4986 * Z, -0.9689 * X + 1.8758 * Y + 0.0415 * Z,
            0.0557 * X - 0.2040 * Y + 1.0570 * Z)


_LAMS = list(range(400, 701, 5))
_CMF = [_xyz(lam) for lam in _LAMS]
_WHITE = _lin_rgb(*[sum(c[i] for c in _CMF) for i in range(3)])


def spectral(refl, gain=1.0):
    """파장(nm)마다의 세기 refl(λ)를 눈에 보이는 색(sRGB)으로 바꾼다. 모든 파장에서 1이면 흰색."""
    X = Y = Z = 0.0
    for lam, (x, y, z) in zip(_LAMS, _CMF):
        r = refl(lam)
        X, Y, Z = X + r * x, Y + r * y, Z + r * z
    out = []
    for c, wt in zip(_lin_rgb(X, Y, Z), _WHITE):
        v = max(0.0, min(1.0, gain * c / wt))
        v = 12.92 * v if v <= 0.0031308 else 1.055 * v ** (1 / 2.4) - 0.055
        out.append(int(255 * v + 0.5))
    return 'rgb({},{},{})'.format(*out)


def pl(pts, color=INK, w=2.0, dash=None, op=1.0, fill='none', extra=''):
    """점들을 잇는 꺾은선(점이 촘촘하면 곡선)."""
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    o = f' opacity="{op}"' if op != 1 else ''
    return (f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" '
            f'stroke-linejoin="round" stroke-linecap="round"{ds}{o}{extra}/>')


def sine(x1, x2, y0, lam, A, phase=0.0, color=W1, w=2.0, dash=None, step=2.0):
    """y0을 기준선으로 하는 사인 곡선. x1에서 위상 phase(0이면 마루)."""
    n = max(2, int(abs(x2 - x1) / step))
    pts = [(x1 + (x2 - x1) * k / n,
            y0 - A * math.cos(2 * math.pi * (x2 - x1) * k / n / lam + phase)) for k in range(n + 1)]
    return pl(pts, color, w, dash)


def wave_along(x1, y1, x2, y2, lam, A, phase=0.0, color=W1, w=2.0, head=True):
    """(x1, y1)에서 (x2, y2)로 나아가는 물결선(빛이나 소리가 파동임을 나타낼 때)."""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    px, py = -uy, ux
    end = L - (9 if head else 0)
    n = max(2, int(end / 1.5))
    pts = []
    for k in range(n + 1):
        s = end * k / n
        off = A * math.sin(2 * math.pi * s / lam + phase)
        pts.append((x1 + ux * s + px * off, y1 + uy * s + py * off))
    b = pl(pts, color, w)
    if head:
        b += arrow(x1 + ux * (L - 12), y1 + uy * (L - 12), x2, y2, color, w, 8)
    return b


def ray(x1, y1, x2, y2, color=RAY, w=2.2, mid=True, op=1.0):
    """광선: 가운데쯤에 화살촉을 단 직선."""
    b = line(x1, y1, x2, y2, color, w)
    if mid:
        mx, my = x1 + (x2 - x1) * 0.55, y1 + (y2 - y1) * 0.55
        L = math.hypot(x2 - x1, y2 - y1)
        ux, uy = (x2 - x1) / L, (y2 - y1) / L
        b += arrow(mx - ux * 8, my - uy * 8, mx + ux * 4, my + uy * 4, color, w, 9)
    return f'<g opacity="{op}">{b}</g>' if op != 1 else b


def pulse(x1, x2, y0, c, h, s=14, color=W1, w=2.6, dash=None, extra=''):
    """종 모양 펄스(가우스 꼴). c = 꼭대기 위치, h = 높이(위쪽 +)."""
    pts = []
    x = x1
    while x <= x2 + 0.01:
        pts.append((x, y0 - h * math.exp(-((x - c) / s) ** 2)))
        x += 1.5
    return pl(pts, color, w, dash, extra=extra)


def fringes(x, y, w, h, period, color, horizontal=True, center=None, bg=SCREEN_BG, step=1.0, env=0.0):
    """이중 슬릿 간섭무늬. horizontal=True면 밝은 무늬가 세로 띠로 가로 방향에 늘어선다
    (스크린을 정면에서 본 모습을 눕힌 것). period = 밝은 무늬 사이 간격(px), center = 가운데 밝은 무늬.
    color가 'white'이면 빨강·초록·파랑 무늬를 더해 흰빛 무늬를 만든다. env = 가장자리로 갈수록 어두워지는 정도."""
    L = w if horizontal else h
    c0 = (x + w / 2 if horizontal else y + h / 2) if center is None else center
    b = rect(x, y, w, h, bg, 'none', 2, 0)
    t = 0.0
    while t < L:
        pos = (x if horizontal else y) + t
        d = pos + step / 2 - c0
        e = 1 - env * min(1, (d / (L / 2)) ** 2)
        if color == 'white':
            fill, op = spectral(lambda lam: e * math.cos(math.pi * d / (period * lam / 550)) ** 2), 1
        else:
            fill, op = color, e * math.cos(math.pi * d / period) ** 2
        if op > 0.02:
            if horizontal:
                b += f'<rect x="{pos:.1f}" y="{y}" width="{step + 0.4:.1f}" height="{h}" fill="{fill}" opacity="{op:.2f}"/>'
            else:
                b += f'<rect x="{x}" y="{pos:.1f}" width="{w}" height="{step + 0.4:.1f}" fill="{fill}" opacity="{op:.2f}"/>'
        t += step
    return b


def dot(x, y, filled=True, r=4.5):
    return circle(x, y, r, INK if filled else '#fff', INK, 1.6)


def vdim(x, y1, y2, label, color=MUTED, left=True, size=11):
    """세로 치수선"""
    tx = x - 6 if left else x + 6
    return (arrow(x, (y1 + y2) / 2, x, y1, color, 1.1, 7) + arrow(x, (y1 + y2) / 2, x, y2, color, 1.1, 7)
            + line(x - 5, y1, x + 5, y1, color, 1) + line(x - 5, y2, x + 5, y2, color, 1)
            + T(tx, (y1 + y2) / 2 + 4, label, size, color, 'end' if left else 'start', 700))


def clip(cid, x, y, w, h, body):
    return (f'<clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath>'
            f'<g clip-path="url(#{cid})">{body}</g>')


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 142, 58, '#fff', color, 9, 2)
                + T(x + 71, 39, title, 12.5, color, weight=700) + T(x + 71, 59, subt, 10.5, MUTED))
    b = node_(4, '① 파동의 중첩', '중첩 원리, 독립성', BLUE)
    b += node_(170, '② 파동의 간섭', '보강·상쇄, 경로차', PURPLE)
    b += node_(336, '③ 빛의 간섭', '이중 슬릿, 빛의 파동성', RED)
    b += node_(502, '④ 간섭의 이용', '비눗방울, 반사 방지', GREEN)
    for x in (146, 312, 478):
        b += arrow(x + 1, 43, x + 23, 43, MUTED, 1.8, 8)
    return svg(648, 86, b)


# ── 1. 파동의 중첩 ────────────────────────────────────────
def fig_wave_parts():
    y0, A, lam = 96, 38, 160
    b = line(20, y0, 612, y0, GRAY, 1)
    b += sine(60, 600, y0, lam, A, 0, W1, 2.6)
    # 진폭
    b += vdim(60, y0, y0 - A, '진폭 ' + I('A'), MUTED, True)
    # 파장 (마루와 마루 사이)
    b += line(220, y0 - A - 4, 220, 30, MUTED, 1, '3 3') + line(380, y0 - A - 4, 380, 30, MUTED, 1, '3 3')
    b += dim(220, 380, 34, '파장 ' + LAM, MUTED)
    # 마루, 골
    b += T(540, y0 - A - 9, '마루', 12, INK, weight=700) + T(300, y0 + A + 18, '골', 12, INK, weight=700)
    # 진행 방향
    b += arrow(500, 22, 586, 22, BLUE, 2.4, 9) + T(543, 13, '진행 방향', 11, BLUE)
    # 위상을 비교할 점
    for x, y, name in ((220, y0 - A, 'a'), (380, y0 - A, 'b'), (460, y0 + A, 'c')):
        b += dot(x, y, True, 4)
        b += T(x, y + (17 if y < y0 else -9), I(name), 14, INK, weight=700)
    b += T(190, 176, f'{I("a")}와 {I("b")}: 같은 위상(한 파장 차이)', 11, MUTED)
    b += T(450, 176, f'{I("a")}와 {I("c")}: 반대 위상(반 파장 차이)', 11, MUTED)
    return svg(640, 184, b)


def fig_pulses():
    cols = ((64, '(가) 같은 쪽으로 볼록한 두 펄스', 1), (356, '(나) 반대쪽으로 볼록한 두 펄스', -1))
    rows = ((70, '만나기 전'), (138, '겹칠 때'), (206, '지나간 뒤'))
    b = ''
    for ox, title, sgn in cols:
        b += T(ox + 140, 14, title, 12, INK, weight=700)
        for k, (y0, _) in enumerate(rows):
            b += line(ox, y0, ox + 280, y0, GRAY, 1)
            h1, h2 = 22, 22 * sgn
            if k == 1:
                c = ox + 140
                b += pulse(ox + 90, ox + 190, y0, c, h1, color=W1, w=1.6, dash='4 3')
                b += pulse(ox + 90, ox + 190, y0, c, h2, color=W2, w=1.6, dash='4 3', extra=' stroke-dashoffset="3.5"')
                b += pulse(ox + 4, ox + 276, y0, c, h1 + h2, color=INK, w=2.8)
                if sgn > 0:
                    b += T(c + 30, y0 - 36, '합성파: 변위가 두 배', 11, INK, 'start', 700)
                else:
                    b += T(c + 40, y0 + 16, '합성파: 변위 0', 11, INK, 'start', 700)
            else:
                c1, c2 = (ox + 60, ox + 220) if k == 0 else (ox + 220, ox + 60)
                b += pulse(c1 - 40, c1 + 40, y0, c1, h1, color=W1)
                b += pulse(c2 - 40, c2 + 40, y0, c2, h2, color=W2)
                b += arrow(c1 - 14, y0 - 34, c1 + 16, y0 - 34, W1, 2.2, 8)
                ya = y0 - 34 if sgn > 0 else y0 + 34
                b += arrow(c2 + 14, ya, c2 - 16, ya, W2, 2.2, 8)
    for y0, name in rows:
        b += T(4, y0 + 4, name, 11, MUTED, 'start', 700)
    return svg(640, 232, b)


def _ripple(ox, oy, w, h, s1, s2, lam, nmax, cid, nodal=True):
    """두 점파원 s1, s2(같은 위상)에서 퍼지는 물결파. 마루 = 실선, 골 = 점선. (ox, oy, w, h) 밖은 자른다."""
    body = ''
    if nodal:
        c = (s2[0] - s1[0]) / 2
        mx, my = (s1[0] + s2[0]) / 2, s1[1]
        m = 0
        while (m + 0.5) * lam < 2 * c:
            a = (m + 0.5) * lam / 2
            bb = math.sqrt(c * c - a * a)
            for sgn in (1, -1):
                pts = []
                t = 0.0
                while t < 4:
                    pts.append((mx + sgn * a * math.cosh(t), my - bb * math.sinh(t)))
                    t += 0.02
                body += pl(pts, NODE, 6, op=0.75)
            m += 1
    for (sx, sy) in (s1, s2):
        for n in range(1, nmax + 1):
            body += circle(sx, sy, n * lam, 'none', W1, 1.3)
            body += circle(sx, sy, (n - 0.5) * lam, 'none', W1, 1.2, '4 3')
    return clip(cid, ox, oy, w, h, body)


def fig_ripple():
    b = panel(4, 4, 384, 248)
    s1, s2 = (156, 224), (236, 224)
    b += _ripple(6, 34, 380, 190, s1, s2, 40, 6, 'u31rip')
    b += line(6, 224, 386, 224, GRAY, 1)
    b += dot(*s1, True, 4) + dot(*s2, True, 4)
    b += T(s1[0] - 8, 238, sb('S', '1'), 13, INK, 'end', 700) + T(s2[0] + 8, 238, sb('S', '2'), 13, INK, 'start', 700)
    for x, y, name, filled in ((196, 67, 'A', True), (136, 126, 'B', True), (233.5, 84, 'C', False)):
        b += dot(x, y, filled, 5)
        b += T(x + 9, y - 6, name, 14, INK, 'start', 700, halo=True)
    # 범례
    b += line(16, 20, 40, 20, W1, 1.3) + T(44, 24, '마루', 10.5, MUTED, 'start')
    b += line(82, 20, 106, 20, W1, 1.2, '4 3') + T(110, 24, '골', 10.5, MUTED, 'start')
    b += line(136, 20, 160, 20, NODE, 6) + T(164, 24, '상쇄 간섭이 일어나는 곳', 10.5, MUTED, 'start')
    b += dot(296, 20, True, 4) + T(304, 24, '보강', 10.5, MUTED, 'start')
    b += dot(340, 20, False, 4) + T(348, 24, '상쇄', 10.5, MUTED, 'start')
    b += T(196, 270, '(가) 어느 순간의 물결파 모습', 11.5, INK, weight=700)
    # (나) 시간에 따른 수면의 높이
    b += panel(396, 4, 240, 248)
    for k, (name, sub, amp) in enumerate((('A', '마루 + 마루', 1), ('B', '골 + 골', -1), ('C', '마루 + 골', 0))):
        yc = 50 + 74 * k
        b += T(410, yc - 2, name, 14, INK, 'start', 700) + T(410, yc + 14, sub, 10, MUTED, 'start')
        b += arrow(478, yc + 26, 478, yc - 28, MUTED, 1, 6) + arrow(478, yc, 626, yc, MUTED, 1, 6)
        if amp:
            b += sine(478, 616, yc, 69, 21 * amp, 0, INK, 2.2)
        else:
            b += line(478, yc, 616, yc, INK, 2.6)
        b += T(626, yc + 14, '시간', 9.5, MUTED, 'end')
    b += T(516, 270, '(나) 시간에 따른 수면의 높이', 11.5, INK, weight=700)
    return svg(640, 276, b)


def _path_panel(ox, diff_half):
    """경로차 그림 한 칸. diff_half = 경로차가 반파장의 몇 배인지."""
    lam, A = 56, 13
    P = ox + 270
    y1, y2 = 58, 116
    x1 = P - 3 * lam
    x2 = P - 3 * lam - diff_half * lam / 2
    b = panel(ox, 4, 312, 190)
    b += line(P, 30, P, 138, MUTED, 1.2, '4 3') + T(P, 24, I('P'), 14, INK, weight=700)
    b += line(x1, y1, P + 10, y1, GRAY, 0.8) + line(x2, y2, P + 10, y2, GRAY, 0.8)
    b += sine(x1, P, y1, lam, A, 0, W1, 2.4) + sine(x2, P, y2, lam, A, 0, W2, 2.4)
    for x, y, name, col in ((x1, y1, '1', W1), (x2, y2, '2', W2)):
        b += circle(x, y, 4.5, col, INK, 1.2)
        b += T(x - 8, y + 5, sb('S', name), 13, INK, 'end', 700)
    end2 = y2 - A * math.cos(math.pi * (3 * 2 + diff_half))
    b += dot(P, y1 - A, True, 4) + dot(P, end2, True, 4)
    b += line(x1, y1 + 8, x1, 150, MUTED, 1, '3 3')
    lab = '경로차 = ' + (LAM if diff_half == 2 else LAM + '/2')
    b += dim(x2, x1, 154, lab, MUTED, below=True)
    if diff_half % 2 == 0:
        b += T(ox + 156, 186, '마루와 마루가 만난다(같은 위상) → 보강 간섭', 11.5, INK, weight=700)
    else:
        b += T(ox + 156, 186, '마루와 골이 만난다(반대 위상) → 상쇄 간섭', 11.5, INK, weight=700)
    return b


def fig_path():
    b = _path_panel(4, 2) + _path_panel(324, 1)
    b += T(160, 216, f'(가) 경로차가 {LAM}일 때', 12, INK, weight=700)
    b += T(480, 216, f'(나) 경로차가 {LAM}/2일 때', 12, INK, weight=700)
    return svg(640, 222, b)


def fig_noise():
    b = T(6, 14, '바깥 소음', 11, MUTED, 'start', 700)
    b += sine(10, 290, 36, 62, 13, 0.6, GRAY, 2.2)
    b += T(6, 66, '이어폰이 만든 소리(반대 위상)', 11, W1, 'start', 700)
    b += sine(10, 290, 88, 62, 13, 0.6 + math.pi, W1, 2.2)
    b += T(6, 118, '귀에 들리는 소리', 11, INK, 'start', 700)
    b += line(10, 134, 290, 134, INK, 2.6)
    return svg(300, 142, b)


# ── 3. 빛의 간섭 ──────────────────────────────────────────
def _slit_panel(ox, wave):
    b = panel(ox, 4, 312, 176)
    bx, top, bot = ox + 74, 24, 160
    s1, s2 = 80, 104
    scr = ox + 228
    # 들어오는 빛
    for y in (60, 80, 92, 104, 124):
        b += arrow(ox + 14, y, ox + 56, y, LASER_R, 1.8, 7)
    # 이중 슬릿
    b += rect(bx, top, 6, s1 - 4 - top, '#5b6578', 'none', 0, 0)
    b += rect(bx, s1 + 4, 6, s2 - s1 - 8, '#5b6578', 'none', 0, 0)
    b += rect(bx, s2 + 4, 6, bot - s2 - 4, '#5b6578', 'none', 0, 0)
    b += line(scr, top - 4, scr, bot + 4, '#5b6578', 3)
    if wave:
        body = ''
        for (sy) in (s1, s2):
            for n in range(1, 12):
                body += circle(bx + 6, sy, n * 14, 'none', LASER_R, 1.1)
        b += clip(f'u31sl{ox}', bx + 7, top - 4, scr - bx - 8, bot - top + 8, f'<g opacity="0.7">{body}</g>')
        b += fringes(ox + 248, top, 48, bot - top, 16, LASER_R, horizontal=False, center=(s1 + s2) / 2, env=0.35)
    else:
        for sy in (s1, s2):
            for x in range(int(bx) + 16, scr - 6, 14):
                b += circle(x, sy + ((x * 7) % 5 - 2) * 0.8, 2.6, INK, 'none', 0)
        body = ''
        for sy in (s1, s2):
            body += f'<rect x="{ox + 248}" y="{sy - 6}" width="48" height="12" fill="{LASER_R}" opacity="0.95"/>'
            body += f'<rect x="{ox + 248}" y="{sy - 9}" width="48" height="18" fill="{LASER_R}" opacity="0.4"/>'
        b += rect(ox + 248, top, 48, bot - top, SCREEN_BG, 'none', 2, 0) + body
    b += T(bx + 3, 18, '이중 슬릿', 10.5, MUTED) + T(scr, 18, '스크린', 10.5, MUTED)
    b += T(ox + 272, 18, '무늬', 10.5, MUTED)
    return b


def fig_young():
    b = _slit_panel(4, False) + _slit_panel(324, True)
    b += T(160, 174, '알갱이가 곧게 지나가 슬릿 뒤에만 부딪친다', 10.5, MUTED)
    b += T(480, 174, '두 슬릿에서 퍼져 나온 빛이 겹쳐 간섭한다', 10.5, MUTED)
    b += T(160, 200, '(가) 빛이 입자라면: 밝은 줄이 두 개', 12, INK, weight=700)
    b += T(480, 200, '(나) 실제 결과: 밝고 어두운 무늬가 번갈아 여러 개', 12, INK, weight=700)
    return svg(640, 208, b)


def fig_double_slit():
    b = ''
    cy = 124
    s1, s2 = cy - 10, cy + 10
    bx, scr = 152, 420
    # 레이저와 빛
    b += rect(16, cy - 12, 62, 24, '#4a5163', INK, 4, 1.2) + T(47, cy + 34, '레이저', 11, MUTED)
    b += f'<rect x="78" y="{cy - 15}" width="{bx - 78}" height="30" fill="{LASER_R}" opacity="0.28"/>'
    b += line(78, cy, bx, cy, LASER_R, 2)
    # 이중 슬릿
    b += rect(bx, 26, 6, s1 - 3 - 26, '#5b6578', 'none', 0, 0)
    b += rect(bx, s1 + 3, 6, s2 - s1 - 6, '#5b6578', 'none', 0, 0)
    b += rect(bx, s2 + 3, 6, 222 - s2 - 3, '#5b6578', 'none', 0, 0)
    b += T(bx - 6, s1 - 18, sb('S', '1'), 12, INK, 'end', 700) + T(bx - 6, s2 + 28, sb('S', '2'), 12, INK, 'end', 700)
    b += T(bx + 3, 240, '이중 슬릿', 11, MUTED)
    # 스크린과 중심선
    b += line(bx + 6, cy, scr, cy, GRAY, 1, '5 4')
    b += line(scr, 20, scr, 228, '#5b6578', 3) + T(scr, 240, '스크린', 11, MUTED)
    # 두 슬릿에서 P까지
    py = cy - 40
    b += line(bx + 6, s1, scr, py, W1, 1.8) + line(bx + 6, s2, scr, py, W2, 1.8)
    b += T(300, py + 6, sb('S', '1') + I('P'), 11, W1, 'middle', 700, halo=True)
    b += T(300, py + 42, sb('S', '2') + I('P'), 11, W2, 'middle', 700, halo=True)
    b += T(scr - 6, py - 6, I('P'), 13, INK, 'end', 700) + T(scr - 6, cy - 6, I('O'), 13, INK, 'end', 700)
    # 스크린 정면 무늬
    b += fringes(436, 20, 26, 208, 40, LASER_R, horizontal=False, center=cy, env=0.3)
    rows = ((cy, '밝은 무늬', '경로차 0', 'O'), (cy - 20, '어두운 무늬', f'경로차 {LAM}/2', ''),
            (cy - 40, '밝은 무늬', f'경로차 {LAM}', 'P'), (cy - 60, '어두운 무늬', f'경로차 3{LAM}/2', ''),
            (cy - 80, '밝은 무늬', f'경로차 2{LAM}', ''))
    for y, kind, pd, name in rows:
        bright = kind.startswith('밝')
        b += line(464, y, 476, y, MUTED, 1)
        b += T(480, y + 4, kind, 10.5, LASER_R if bright else INK, 'start', 700)
        b += T(548, y + 4, pd, 10.5, INK, 'start')
        if name:
            b += T(626, y + 4, f'({I(name)})', 10.5, MUTED, 'end')
    b += T(540, cy + 36, '아래쪽도 위쪽과 대칭이다.', 10.5, MUTED)
    b += T(540, cy + 54, '밝은 무늬: 경로차 = 짝수 × ' + LAM + '/2', 10.5, INK)
    b += T(540, cy + 72, '어두운 무늬: 경로차 = 홀수 × ' + LAM + '/2', 10.5, INK)
    b += T(449, 240, '정면', 11, MUTED)
    return svg(640, 248, b)


def fig_spacing():
    b = ''
    cols = ((4, '(가) 빛의 색(파장)', (('빨간빛(파장이 길다)', 26, LASER_R), ('초록빛', 21, LASER_G),
                                     ('파란빛(파장이 짧다)', 17, LASER_B), ('흰빛', 27, 'white'))),
            (218, '(나) 두 슬릿 사이의 간격', (('간격이 좁을 때', 30, LASER_R), ('간격이 넓을 때', 15, LASER_R))),
            (432, '(다) 슬릿과 스크린 사이의 거리', (('거리가 멀 때', 30, LASER_R), ('거리가 가까울 때', 15, LASER_R))))
    for ox, title, rows in cols:
        b += panel(ox, 4, 204, 178)
        for k, (lab, per, col) in enumerate(rows):
            y = 24 + 38 * k
            b += T(ox + 12, y, lab, 10.5, INK, 'start', 700)
            b += fringes(ox + 12, y + 5, 180, 20, per, col, env=0.25)
        b += T(ox + 102, 200, title, 11.5, INK, weight=700)
    for cx, l1 in ((320, '두 슬릿 사이의 간격이 좁을수록'), (534, '슬릿과 스크린 사이가 멀수록')):
        b += rect(cx - 92, 112, 184, 50, '#fff', '#d5dbe6', 6, 1)
        b += T(cx, 132, l1, 10.5, INK, weight=700) + T(cx, 150, '무늬 간격이 넓다', 10.5, PURPLE, weight=700)
    return svg(640, 206, b)


# ── 4. 빛의 간섭을 이용한 기술과 현상 ──────────────────────
def fig_thin_film():
    b = panel(4, 4, 330, 196)
    top, bot = 112, 142
    b += f'<rect x="6" y="{top}" width="326" height="{bot - top}" fill="{FILM}"/>'
    b += line(6, top, 332, top, '#7fa7c9', 1.4) + line(6, bot, 332, bot, '#7fa7c9', 1.4)
    b += T(322, top + 20, '비누막', 11, '#3d6f99', 'end', 700)
    b += T(322, 34, '공기', 10.5, MUTED, 'end') + T(322, 186, '공기', 10.5, MUTED, 'end')
    ax, cx = 96, 136
    bxx = (ax + cx) / 2
    b += ray(20, 30, ax, top, RAY, 2.4)
    b += T(18, 24, '흰빛', 11, '#a37512', 'start', 700)
    b += ray(ax, top, bxx, bot, RAY, 1.8, False) + ray(bxx, bot, cx, top, W2, 1.8, False)
    b += ray(bxx, bot, bxx + 26, 190, RAY, 1.4, False, op=0.5)
    b += ray(ax, top, ax + 82, 30, W1, 2.4) + ray(cx, top, cx + 82, 30, W2, 2.4)
    b += T(ax + 74, 26, '①', 12, W1, 'end', 700) + T(cx + 88, 34, '②', 12, W2, 'start', 700)
    b += T(226, 64, '① 윗면에서 반사', 10.5, W1, 'start', 700)
    b += T(226, 80, '② 아랫면에서 반사', 10.5, W2, 'start', 700)
    b += T(226, 96, '→ 두 빛이 간섭한다', 10.5, INK, 'start', 700)
    b += T(169, 216, '(가) 얇은 막의 두 면에서 반사한 빛', 11.5, INK, weight=700)
    # (나) 세워 둔 비누막
    b += panel(342, 4, 294, 196)
    cx2, cy2, rx, ry = 452, 100, 62, 82
    body = ''
    for k in range(int(2 * ry)):
        y = cy2 - ry + k
        t = 950 * (k / (2 * ry)) ** 1.2
        col = spectral(lambda lam: math.sin(2 * math.pi * 1.33 * t / lam) ** 2, 1.0)
        body += f'<rect x="{cx2 - rx}" y="{y}" width="{2 * rx}" height="1.4" fill="{col}"/>'
    b += (f'<clipPath id="u31film"><ellipse cx="{cx2}" cy="{cy2}" rx="{rx}" ry="{ry}"/></clipPath>'
          f'<g clip-path="url(#u31film)">{body}</g>')
    b += f'<ellipse cx="{cx2}" cy="{cy2}" rx="{rx}" ry="{ry}" fill="none" stroke="#6b7280" stroke-width="4"/>'
    b += line(cx2, cy2 + ry + 2, cx2, 196, '#6b7280', 4)
    b += arrow(540, 34, 540, 166, MUTED, 1.6, 8)
    b += T(550, 38, '막이 얇다', 10.5, INK, 'start', 700) + T(550, 168, '막이 두껍다', 10.5, INK, 'start', 700)
    b += T(550, 96, '두께에 따라', 10.5, MUTED, 'start') + T(550, 111, '보강되는 색이', 10.5, MUTED, 'start')
    b += T(550, 126, '다르다', 10.5, MUTED, 'start')
    b += T(489, 216, '(나) 세워 둔 비누막의 색 띠', 11.5, INK, weight=700)
    return svg(640, 222, b)


def fig_struct_color():
    b = panel(4, 4, 330, 196)
    # 여러 층 구조
    layers = (84, 108, 132, 156)
    for y in layers:
        b += rect(28, y, 176, 8, '#8fa3bd', 'none', 2, 0)
    b += T(116, 186, '얇은 층이 겹겹이 쌓여 있다', 10.5, MUTED)
    b += ray(16, 30, 90, layers[0], RAY, 2.4)
    b += T(14, 22, '흰빛', 11, '#a37512', 'start', 700)
    b += line(90, layers[0], 90 + 18 * 3, layers[3], RAY, 1.2)
    for k, y in enumerate(layers):
        x = 90 + 18 * k
        ex = x + 0.8 * (y - 34)
        b += line(x, y, ex - 6, 40, LASER_B, 2.0) + arrow(ex - 8, 41.5, ex, 34, LASER_B, 2.0, 8)
    b += T(238, 62, '여러 층에서', 10.5, LASER_B, 'start', 700)
    b += T(238, 77, '반사한 파란빛이', 10.5, LASER_B, 'start', 700)
    b += T(238, 92, '보강 간섭한다', 10.5, LASER_B, 'start', 700)
    b += T(238, 112, '→ 파랗게 보인다', 10.5, INK, 'start', 700)
    b += T(169, 216, '(가) 모르포 나비 날개 비늘의 단면(모형)', 11.5, INK, weight=700)
    # (나) 보는 방향에 따라 바뀌는 색
    b += panel(342, 4, 294, 196)
    b += rect(366, 44, 104, 70, '#f4f1ea', INK, 6, 1.2)
    b += f'<polygon points="522,52 612,40 612,108 522,118" fill="#f4f1ea" stroke="{INK}" stroke-width="1.2"/>'
    b += circle(418, 79, 20, '#2fa36b', 'none', 0)
    b += '<ellipse cx="567" cy="79" rx="17" ry="21" fill="#6a4fc8"/>'
    b += T(418, 136, '정면에서 볼 때', 11, INK, weight=700) + T(567, 136, '기울여 볼 때', 11, INK, weight=700)
    b += T(489, 164, '보는 방향이 바뀌면 경로차가 바뀌어', 10.5, MUTED)
    b += T(489, 180, '보강 간섭하는 빛의 색이 달라진다', 10.5, MUTED)
    b += T(489, 216, '(나) 색이 변하는 잉크(모형)', 11.5, INK, weight=700)
    return svg(640, 222, b)


def fig_coating():
    b = ''
    for ox, coated in ((4, False), (324, True)):
        b += panel(ox, 4, 312, 196)
        gtop = 112
        ctop = gtop - 14 if coated else gtop
        b += f'<rect x="{ox + 2}" y="{gtop}" width="308" height="84" fill="{GLASS}"/>'
        b += line(ox + 2, gtop, ox + 310, gtop, '#8aa4bf', 1.4)
        b += T(ox + 300, 186, '유리(렌즈)', 10.5, '#4f6b88', 'end', 700)
        if coated:
            b += f'<rect x="{ox + 2}" y="{ctop}" width="308" height="14" fill="#cbe7d6"/>'
            b += line(ox + 2, ctop, ox + 310, ctop, '#5fa47a', 1.2)
            b += T(ox + 300, ctop + 11, '코팅 막', 10, '#2f7a4c', 'end', 700)
        ix = ox + 120
        b += ray(ox + 40, 30, ix, ctop, RAY, 2.4)
        b += T(ox + 38, 24, '빛', 11, '#a37512', 'start', 700)
        if coated:
            jx = ix + 8
            b += line(ix, ctop, jx, gtop, RAY, 1.6) + line(jx, gtop, jx + 8, ctop, W2, 1.6)
            b += wave_along(ix, ctop, ix + 50, 40, 18, 5, 0, W1, 1.8)
            b += wave_along(jx + 8, ctop, jx + 58, 40, 18, 5, math.pi, W2, 1.8)
            b += T(ox + 204, 50, '두 반사광이 반대 위상', 10.5, INK, 'start', 700)
            b += T(ox + 204, 66, '→ 상쇄 간섭', 10.5, RED, 'start', 700)
            b += T(ox + 204, 82, '→ 반사광이 거의 없다', 10.5, INK, 'start', 700)
            b += ray(jx, gtop, jx + 30, 192, RAY, 3.4, True)
            b += T(jx + 38, 170, '투과하는 빛이 많다', 10.5, INK, 'start', 700)
            b += T(ox + 156, 222, '(나) 반사 방지 코팅을 한 렌즈', 11.5, INK, weight=700)
        else:
            b += ray(ix, ctop, ix + 80, 30, W1, 3.4)
            b += T(ox + 210, 46, '반사광이 많다', 10.5, INK, 'start', 700)
            b += T(ox + 210, 61, '(렌즈가 번쩍인다)', 10.5, MUTED, 'start')
            b += ray(ix, gtop, ix + 26, 192, RAY, 2.0, True)
            b += T(ix + 34, 170, '투과하는 빛', 10.5, INK, 'start', 700)
            b += T(ox + 156, 222, '(가) 코팅하지 않은 렌즈', 11.5, INK, weight=700)
    return svg(640, 228, b)


# ── 예제와 문제 그림 ──────────────────────────────────────
def _grid(ox, oy, u=18, xmax=12, ymin=-2, ymax=3):
    """1 cm = u px인 모눈과 축. (ox, oy) = 원점의 화면 좌표."""
    b = ''
    for i in range(xmax + 1):
        b += line(ox + i * u, oy - ymax * u, ox + i * u, oy - ymin * u, '#dde2ea', 0.8)
    for j in range(ymin, ymax + 1):
        b += line(ox, oy - j * u, ox + xmax * u, oy - j * u, '#dde2ea', 0.8)
    b += arrow(ox, oy, ox + xmax * u + 14, oy, MUTED, 1.2, 7)
    b += arrow(ox, oy - ymin * u, ox, oy - ymax * u - 12, MUTED, 1.2, 7)
    for i in range(0, xmax + 1, 2):
        b += T(ox + i * u, oy - ymin * u + 13, str(i), 10, MUTED)
    for j in range(ymin, ymax + 1):
        if j:
            b += T(ox - 5, oy - j * u + 4, str(j).replace('-', '−'), 10, MUTED, 'end')
    b += T(ox + xmax * u + 18, oy + 4, I('x') + '(cm)', 10.5, MUTED, 'start')
    b += T(ox + 6, oy - ymax * u - 10, I('y') + '(cm)', 10.5, MUTED, 'start')
    return b


def _rope(ox, oy, u, pts_cm, color, w=2.4):
    return pl([(ox + x * u, oy - y * u) for x, y in pts_cm], color, w)


def _pulse_problem(a_pts, b_pts, a_arrow_y, b_arrow_y):
    ox, oy, u = 32, 84, 18
    b = _grid(ox, oy, u)
    b += line(ox, oy, ox + 12 * u, oy, INK, 1.6)
    b += _rope(ox, oy, u, a_pts, W1, 2.6) + _rope(ox, oy, u, b_pts, W2, 2.6)
    xa = sum(p[0] for p in a_pts) / len(a_pts)
    xb = sum(p[0] for p in b_pts) / len(b_pts)
    ya, yb = oy - a_arrow_y * u, oy - b_arrow_y * u
    b += arrow(ox + (xa - 0.7) * u, ya, ox + (xa + 0.8) * u, ya, W1, 2, 7)
    b += T(ox + (xa + 1.0) * u, ya + 4, '1 cm/s', 10, W1, 'start', 700, halo=True)
    b += arrow(ox + (xb + 0.7) * u, yb, ox + (xb - 0.8) * u, yb, W2, 2, 7)
    b += T(ox + (xb + 0.9) * u, yb + 4, '1 cm/s', 10, W2, 'start', 700, halo=True)
    b += T(ox + (xa - 0.9) * u, oy - 1.2 * u, 'A', 12, W1, 'end', 700, halo=True)
    b += T(ox + (xb - 0.9) * u, oy + 1.0 * u, 'B', 12, W2, 'end', 700, halo=True)
    return svg(300, 140, b)


def fig_ex_pulse():
    return _pulse_problem([(1, 0), (2, 2), (3, 0)], [(7, 0), (8, -1), (9, 0)], 2.6, -1.6)


def fig_q_pulse():
    return _pulse_problem([(1, 0), (1, 1), (3, 1), (3, 0)], [(7, 0), (9, 2), (11, 0)], 1.6, 2.6)


def _ripple_problem(s1, s2, lam, nmax, pts, cid, w=300, h=214):
    b = panel(2, 2, w - 4, h - 4)
    b += _ripple(4, 8, w - 8, s1[1] - 8, s1, s2, lam, nmax, cid, nodal=False)
    b += line(4, s1[1], w - 4, s1[1], GRAY, 1)
    b += dot(*s1, True, 3.5) + dot(*s2, True, 3.5)
    b += T(s1[0] - 6, s1[1] + 15, sb('S', '1'), 12, INK, 'end', 700)
    b += T(s2[0] + 6, s2[1] + 15, sb('S', '2'), 12, INK, 'start', 700)
    for x, y, name in pts:
        b += circle(x, y, 4.2, RED, '#fff', 1.4)
        b += T(x + 8, y - 5, I(name), 13, RED, 'start', 700, halo=True)
    return svg(w, h, b)


def fig_ex_ripple():
    return _ripple_problem((110, 172), (182, 172), 36, 6,
                           ((146, 33, 'P'), (170.8, 82.7, 'Q'), (92, 83.8, 'R')), 'u31exr', h=196)


def fig_q_ripple():
    return _ripple_problem((100, 194), (196, 194), 32, 7,
                           ((148, 41.4, 'A'), (168, 85.6, 'B'), (96, 114.1, 'C')), 'u31qr', h=220)


def fig_ex_slit():
    b = fringes(14, 34, 272, 34, 44, LASER_R, center=140, env=0.3)
    for x, name in ((140, 'O'), (228, 'P'), (118, 'Q')):
        b += poly([(x, 30), (x - 5, 21), (x + 5, 21)], INK)
        b += T(x, 16, I(name), 12, INK, weight=700)
    b += T(150, 86, '스크린에 생긴 간섭무늬(정면)', 10.5, MUTED)
    return svg(300, 92, b)


def fig_q_patterns():
    b = ''
    for k, (name, per) in enumerate((('(가)', 22), ('(나)', 33), ('(다)', 15))):
        y = 6 + 34 * k
        b += T(30, y + 17, name, 12, INK, 'end', 700)
        b += fringes(40, y, 330, 24, per, '#f2f2f2', env=0.3)
    return svg(380, 108, b)


def fig_kit():
    b = floor(8, 292, 150)
    # 레이저 포인터
    b += rect(18, 98, 56, 16, '#4a5163', INK, 4, 1.2) + rect(36, 114, 8, 36, '#9aa3b2', INK, 1, 1)
    b += T(46, 92, '레이저 포인터', 10.5, MUTED)
    # 이중 슬릿
    b += rect(128, 74, 8, 64, '#5b6578', INK, 1, 1) + rect(124, 138, 16, 12, '#9aa3b2', INK, 1, 1)
    b += T(132, 66, '이중 슬릿', 10.5, MUTED)
    b += line(74, 106, 128, 106, LASER_R, 2)
    b += f'<polygon points="136,104 262,40 262,146 136,108" fill="{LASER_R}" opacity="0.12"/>'
    # 스크린
    b += rect(262, 30, 10, 120, '#fff', INK, 1, 1.2)
    b += fringes(263, 38, 8, 104, 13, LASER_R, horizontal=False, center=106, bg='#fff', env=0.4)
    b += T(258, 22, '스크린(흰 종이)', 10.5, MUTED)
    b += dim(136, 262, 166, '거리 ' + I('L'), MUTED, below=True)
    return svg(300, 190, b).replace('width="300" height="190"', 'width="258" height="163"', 1)
