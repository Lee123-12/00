"""통합과학1 Ⅲ-1-01 지구시스템의 구성 요소 그림

색 약속은 geo.py: 지권 갈색, 수권 파랑, 기권 하늘색, 생물권 초록, 외권 남보라. 지구 내부는 맨틀 주황, 외핵 노랑, 내핵 연노랑.
기온과 수온은 빨간 선. 마무리 문제 그림은 단색 위주.
"""
import math

from draw import *  # noqa: F401,F403
from draw import _gid
from geo import (ATM, ATM_F, BIO, BIO_F, CORE_I, CORE_O, CRUST, CRUST_C, CRUST_O, EXO, EXO_F, GEO, GEO_F, HYD, HYD_F, MANTLE, SPACE, SPHERE,
                 bird, broadleaf, clip, cloud, conifer, fish, grad, grass, interior, rabbit, rain, starfield, tag, volcano, waves, whale)
from icons import earth, moon, satellite, sun

CARD_LN = '#c9d2e3'


def _card(x, y, w, h, fill='#ffffff', ln=CARD_LN, rx=7):
    return rect(x, y, w, h, fill, ln, rx, 1.2)


# ── 첫머리: 태양계라는 시스템 ─────────────────────────────
def fig_open():
    """태양계. 크기와 거리는 실제 비율이 아니다."""
    d, f = grad([(0, '#141b3f'), (1, '#27336b')], 0, 0, 1, 0)
    b = d + rect(0, 0, 680, 150, f, 'none', 0, 0) + starfield(60, 4, 616, 142, 60, 7)
    cy = 74
    b += circle(-46, cy, 96, '#ffd25e', '#f0a92e', 3) + T(20, cy + 5, '태양', 13, '#7c4408', weight=700)
    dat = [('수성', 88, 5, '#b9a58c'), ('금성', 130, 8, '#e9c98a'), ('지구', 184, 10, None), ('화성', 238, 7, '#d9704a'), ('목성', 326, 25, '#e2bd92'),
           ('토성', 432, 20, '#ead6a0'), ('천왕성', 528, 13, '#a9dbe2'), ('해왕성', 606, 13, '#5d83d6')]
    for nm, x, r, c in dat:
        R = x + 46
        b += path(f'M{-46 + R * math.cos(math.asin(min(1, 74 / R))):.1f},{cy - 74} A{R},{R} 0 0 1 {-46 + R * math.cos(math.asin(min(1, 76 / R))):.1f},{cy + 76}', 'none', '#5a68a8', 0.9)
    for k in range(34):
        a = math.radians(-13 + k * 0.8 + (k * 7 % 5) * 0.12)
        R = 282 + 46 + (k * 13 % 11) - 5
        b += circle(-46 + R * math.cos(a), cy + R * math.sin(a), 0.9 + (k % 3) * 0.35, '#c9ccd8', 'none', 0)
    for nm, x, r, c in dat:
        if nm == '토성':
            b += ellipse(x, cy, r * 1.85, r * 0.5, 'none', '#d9c48a', 3.4, -14)
        if c:
            b += circle(x, cy, r, c, 'none', 0)
        else:
            b += earth(x, cy, r)
        if nm == '목성':
            b += ''.join(line(x - math.sqrt(r * r - dy * dy), cy + dy, x + math.sqrt(r * r - dy * dy), cy + dy, '#c08d5c', 2.4) for dy in (-11, -3, 6, 14))
        if nm == '토성':
            b += path(f'M{x - r * 1.8:.1f},{cy + 8.5:.1f} A{r * 1.85:.1f},{r * 0.5:.1f} -14 0 0 {x + r * 1.8:.1f},{cy - 8.5:.1f}', 'none', '#d9c48a', 3.4)
        b += T(x, cy + max(r, 10) + 20, nm, 11, '#ffffff', weight=700 if nm == '지구' else 400)
    b += circle(184, cy, 18, 'none', '#ffd84d', 1.8) + moon(200, cy - 13, 3)
    b += T(306, 24, '소행성', 10.5, '#c9ccd8') + T(184, cy - 28, '지구시스템', 11.5, '#ffd84d', weight=700)
    return svg(680, 152, clip(1, 1, 678, 148, b, 8, '#27336b'))


# ── 1. 다섯 구성 요소 ────────────────────────────────────
def fig_spheres():
    d1, sky = grad([(0, '#141b3f'), (0.2, '#24357a'), (0.4, '#6fa6dd'), (1, '#e3f3fb')])
    d2, sea = grad([(0, '#6fb0ea'), (1, '#255a9c')])
    b = d1 + d2 + rect(0, 0, 680, 172, sky, 'none', 0, 0) + starfield(0, 2, 680, 42, 46, 4)
    b += sun(628, 26, 13) + moon(520, 20, 7) + satellite(430, 24, 0.62, -18)
    # 땅
    b += poly([(0, 172), (0, 150), (60, 148), (190, 150), (300, 152), (366, 160), (410, 186), (470, 214), (680, 222), (680, 252), (0, 252)], '#b58a5e', '#6b4a30', 1.4)
    b += poly([(0, 190), (120, 184), (300, 190), (400, 206), (470, 230), (680, 238), (680, 252), (0, 252)], '#94683f', 'none', 0)
    b += poly([(0, 222), (160, 216), (330, 222), (450, 240), (680, 247), (680, 252), (0, 252)], '#74502f', 'none', 0)
    b += volcano(96, 151, 132, 66)
    b += path('M88,151 Q84,196 96,236', 'none', '#e2572c', 5) + ellipse(98, 240, 30, 9, '#e2572c', '#a83a18', 1)
    # 바다
    b += path('M362,160 L410,186 L470,214 L680,222 V158 Z', sea, 'none', 0) + waves(362, 682, 159, '#ffffff', 1.6)
    b += fish(520, 196, 0.9) + fish(556, 206, 0.8, '#e2c14e', '#94751c') + whale(622, 190, 0.85) + fish(462, 188, 0.7, '#ef8a8a', '#a8443c', True)
    # 생물
    b += conifer(214, 151, 36) + conifer(234, 152, 30) + broadleaf(262, 152, 38) + broadleaf(332, 156, 28) + rabbit(298, 154, 0.52) + grass(280, 153, 0.9) + grass(316, 155, 0.8)
    b += bird(346, 98, 0.9) + bird(366, 88, 0.75)
    # 하늘
    b += cloud(420, 92, 70) + cloud(474, 108, 52) + rain(442, 116, 50, 6) + cloud(196, 84, 48)
    lab = [('외권', 44, 22), ('기권', 44, 74), ('지권', 200, 208), ('수권', 566, 178), ('생물권', 270, 100)]
    for nm, x, y in lab:
        b += tag(x, y, nm, size=12.5, h=21)
    return svg(680, 254, clip(1, 1, 678, 250, b))


# ── 2. 지권과 기권 ───────────────────────────────────────
def _layers_panel(x, y, w, rows):
    b = ''
    for c, nm, dep, st, ds, h in rows:
        b += rect(x, y, 14, h, c, '#5e3b1e', 0, 0.9)
        b += T(x + 24, y + h / 2 - 3, nm, 13, INK, 'start', 700) + T(x + 24, y + h / 2 + 13, dep, 10.8, MUTED, 'start')
        b += T(x + 142, y + h / 2 - 3, st, 12, RED if '액체' in st else INK, 'start', 700) + T(x + 142, y + h / 2 + 13, ds, 11.2, INK, 'start')
        b += line(x + 14, y + h, x + w, y + h, CARD_LN, 1)
        y += h
    return b


def fig_interior():
    cx, cy, r = 118, 112, 104
    b = interior(cx, cy, r, -80, 80)
    b += T(cx + r * 0.76, cy + 5, '맨틀', 12.5, '#5e2f0c', weight=700) + T(cx + r * 0.375, cy + 5, '외핵', 11.5, '#6b4a08', weight=700) + T(cx + 11.6, cy + 3.4, '내핵', 8.3, '#6b4a08', weight=700)
    a = math.radians(-58)
    b += line(cx + r * math.cos(a), cy + r * math.sin(a), cx + r + 24, cy - r + 12, GRAY, 1.1) + T(cx + r + 27, cy - r + 16, '지각', 12, INK, 'start', 700)
    rows = [(CRUST, '지각', '두께 약 5~35 km', '고체', '규산염 암석으로 된 얇은 겉층', 48), (MANTLE, '맨틀', '깊이 약 2900 km까지', '고체', '부피의 약 80 %, 천천히 대류한다', 52),
            (CORE_O, '외핵', '깊이 약 5100 km까지', '액체', '철과 니켈, 지구 자기장을 만든다', 52), (CORE_I, '내핵', '중심(약 6400 km)까지', '고체', '철과 니켈, 온도와 압력이 가장 높다', 52)]
    b += _layers_panel(300, 10, 378, rows)
    return svg(680, 222, b)


# 표준 대기의 높이(km)별 기온(°C)
AIR = [(0, 15), (11, -56.5), (20, -56.5), (32, -44.5), (47, -2.5), (51, -2.5), (71, -58.5), (80, -76.5), (86, -86.9), (91, -86.3), (100, -78), (108, -40), (113, 0), (116, 28)]


def _air_graph(x, y, w, h, plain=False, names=True, top=116):
    X = lambda t: x + (t + 100) / 150 * w
    Y = lambda z: y + h - z / top * h
    b = ''
    bands = [('대류권', 0, 11, '#cfe8f8'), ('성층권', 11, 50, '#e4f2fb'), ('중간권', 50, 80, '#d9e3f6'), ('열권', 80, top, '#cfd3ee')]
    for nm, z0, z1, c in bands:
        b += rect(x, f'{Y(z1):.1f}', w, f'{Y(z0) - Y(z1):.1f}', '#ffffff' if plain else c, 'none', 0, 0)
        if z1 < top:
            b += line(x, Y(z1), x + w, Y(z1), GRAY, 1, '4 3')
    return b, X, Y, bands


def fig_atm():
    x, y, w, h = 48, 12, 236, 236
    b, X, Y, bands = _air_graph(x, y, w, h)
    b += rect(x, y, w, h, 'none', INK, 0, 1.2)
    for z in range(0, 101, 20):
        b += line(x - 4, Y(z), x, Y(z), INK, 1.1) + T(x - 8, Y(z) + 4, str(z), 10.5, INK, 'end')
    for t in (-80, -40, 0, 40):
        b += line(X(t), y + h, X(t), y + h + 4, INK, 1.1) + T(X(t), y + h + 17, str(t).replace('-', '−'), 10.5, INK)
    b += T(x + w + 4, y + h + 17, '기온(°C)', 10.5, INK, 'start') + f'<text transform="translate(12 {y + h / 2:.0f}) rotate(-90)" text-anchor="middle" font-size="10.5" fill="{INK}">높이(km)</text>'
    pts = [(X(t), Y(z)) for z, t in AIR ]
    b += '<polyline points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in pts) + f'" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linejoin="round"/>'
    # 오존층
    b += rect(X(-26), f'{Y(30):.1f}', 82, f'{Y(20) - Y(30):.1f}', '#bfe3c9', '#36883f', 4, 1, ' stroke-dasharray="3 2"') + T(X(-26) + 41, (Y(20) + Y(30)) / 2 + 4, '오존층', 10.8, '#1f6b2f', weight=700)
    info = [('열권', 80, 116, '높이 올라갈수록 기온이 높아진다', '공기가 매우 희박하고 오로라가 나타난다'), ('중간권', 50, 80, '높이 올라갈수록 기온이 낮아진다', '대류는 일어나지만 수증기가 거의 없어 구름과 비가 없다'),
            ('성층권', 11, 50, '높이 올라갈수록 기온이 높아진다', '공기가 안정하다. 오존층이 자외선을 흡수한다'), ('대류권', 0, 11, '높이 올라갈수록 기온이 낮아진다', '대류와 함께 구름, 비, 눈이 나타난다')]
    ys = [12, 72, 132, 192]
    for (nm, z0, z1, s1, s2), yy in zip(info, ys):
        c = {'열권': '#cfd3ee', '중간권': '#d9e3f6', '성층권': '#e4f2fb', '대류권': '#cfe8f8'}[nm]
        b += path(f'M{x + w},{(Y(z0) + Y(z1)) / 2:.1f} C{x + w + 14},{(Y(z0) + Y(z1)) / 2:.1f} {x + w + 12},{yy + 27} {x + w + 26},{yy + 27}', 'none', GRAY, 1.1)
        b += rect(x + w + 26, yy, 366, 54, c, '#9fb3d3', 6, 1.1) + T(x + w + 40, yy + 32, nm, 13, '#24457a', 'start', 700)
        b += T(x + w + 94, yy + 22, s1, 11.6, INK, 'start', 700) + T(x + w + 94, yy + 41, s2, 11.2, INK, 'start')
    return svg(680, 270, b)


# ── 3. 수권, 생물권, 외권 ─────────────────────────────────
def fig_water():
    b = ''
    x, w = 64, 520
    b += T(x - 8, 28, '전체 물', 12, INK, 'end', 700) + rect(x, 10, w, 28, '#5b98dc', '#24598f', 3, 1.2) + T(x + w * 0.48, 29, '바닷물 약 97.5 %', 12.5, '#ffffff', weight=700)
    fw = 13
    b += rect(x + w - fw, 10, fw, 28, '#d6efe0', '#24598f', 0, 1.2) + line(x + w + 1, 24, x + w + 12, 24, GRAY, 1.1) + T(x + w + 15, 21, '담수', 12, '#1f6b2f', 'start', 700) + T(x + w + 15, 35, '약 2.5 %', 11, '#1f6b2f', 'start')
    y = 66
    b += poly([(x + w - fw, 38), (x + w, 38), (x + w, y), (x, y)], '#eef8f1', '#a9cdb5', 1)
    b += T(x - 8, y + 18, '담수', 12, INK, 'end', 700)
    cum = 0
    for p, nm, c in ((68.7, '빙하 약 69 %', '#cfe6f8'), (30.1, '지하수 약 30 %', '#d9c7a8'), (1.2, '', '#5fb07a')):
        ww = w * p / 100
        b += rect(f'{x + cum:.1f}', y, f'{ww:.1f}', 28, c, '#5b7fae', 0, 1.1)
        if nm:
            b += T(x + cum + ww / 2, y + 19, nm, 12, INK, weight=700)
        cum += ww
    b += line(x + w + 1, y + 14, x + w + 12, y + 14, GRAY, 1.1) + T(x + w + 15, y + 11, '강, 호수 등', 11.5, INK, 'start', 700) + T(x + w + 15, y + 25, '약 1 %', 11, INK, 'start')
    return svg(680, 98, b)


def _ocean_curve(kind):
    """(수온 °C, 깊이 m) 점: 적도 / 중위도 / 고위도 해역"""
    if kind == 'high':
        return [(2.6, 0), (2.5, 400), (2.3, 1400)]
    mix, t0, tb, kk = {'low': (50, 28, 900, 4.6), 'mid': (200, 19, 1000, 2.5)}[kind]
    pts = [(t0, 0), (t0, mix)]
    for k in range(1, 25):
        z = mix + (tb - mix) * k / 24
        q = (math.exp(-kk * k / 24) - math.exp(-kk)) / (1 - math.exp(-kk))
        pts.append((4 + (t0 - 4) * q, z))
    return pts + [(3.5, 1400)]


def fig_ocean():
    """왼쪽: 깊이에 따른 수온과 세 층 / 오른쪽: 위도에 따른 층의 두께"""
    x, y, w, h = 56, 26, 214, 176
    X = lambda t: x + t / 24 * w
    Y = lambda z: y + z / 1400 * h
    b = ''
    for z0, z1, c, nm, ds in ((0, 200, '#bfe0f8', '혼합층', '수온이 거의 일정'), (200, 1000, '#8dbbe8', '수온 약층', '수온이 급격히 낮아짐'), (1000, 1400, '#5a87c2', '심해층', '수온이 낮고 일정')):
        b += rect(x, f'{Y(z0):.1f}', w, f'{Y(z1) - Y(z0):.1f}', c, 'none', 0, 0)
        col = '#ffffff' if nm == '심해층' else '#173a66'
        yy = (Y(z0) + Y(z1)) / 2
        b += T(x + w - 8, yy + (4 if nm != '수온 약층' else 26), nm, 12.5, col, 'end', 700)
    for z in (200, 1000):
        b += line(x, Y(z), x + w, Y(z), '#ffffff', 1.2, '4 3')
    b += rect(x, y, w, h, 'none', INK, 0, 1.2)
    pts = ' '.join(f'{X(t):.1f},{Y(z):.1f}' for t, z in _ocean_curve('mid'))
    b += f'<polyline points="{pts}" fill="none" stroke="{RED}" stroke-width="2.6" stroke-linejoin="round"/>'
    for t in (0, 10, 20):
        b += line(X(t), y - 4, X(t), y, INK, 1.1) + T(X(t), y - 8, str(t), 10.5, INK)
    b += T(x + w + 3, y - 8, '수온(°C)', 10.5, INK, 'start')
    for z in (0, 500, 1000):
        b += line(x - 4, Y(z), x, Y(z), INK, 1.1) + T(x - 7, Y(z) + 4, str(z), 10.5, INK, 'end')
    b += f'<text transform="translate(13 {y + h / 2 + 6:.0f}) rotate(-90)" text-anchor="middle" font-size="10.5" fill="{INK}">깊이(m)</text>'
    b += T(x + w / 2, y + h + 22, '(가) 깊이에 따른 수온(중위도)', 12, INK, weight=700)
    # 오른쪽 단면
    x2, w2 = 330, 344
    mixd = lambda u: 60 + 170 * math.exp(-((u - 0.5) / 0.2) ** 2) if u < 0.86 else 0
    body = rect(x2, y, w2, h, '#5a87c2', 'none', 0, 0)
    ths, mxs = [], []
    for k in range(0, 61):
        u = k / 60
        lim = 0.8
        if u <= lim:
            m = 60 + 150 * math.exp(-((u - 0.45) / 0.18) ** 2)
            th = 940 + 90 * math.exp(-((u - 0.42) / 0.25) ** 2)
            f_ = 1.0 if u < 0.62 else max(0.0, 1 - ((u - 0.62) / (lim - 0.62)) ** 1.5)
            mxs.append((x2 + u * w2, Y(m * f_)))
            ths.append((x2 + u * w2, Y(th * f_)))
    body += poly([(x2, y)] + ths + [(ths[-1][0], y)], '#8dbbe8') + poly([(x2, y)] + mxs + [(mxs[-1][0], y)], '#bfe0f8')
    body += '<polyline points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in ths) + '" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="4 3"/>'
    body += '<polyline points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in mxs) + '" fill="none" stroke="#ffffff" stroke-width="1.2" stroke-dasharray="4 3"/>'
    b += body + rect(x2, y, w2, h, 'none', INK, 0, 1.2)
    b += T(x2 + w2 * 0.43, Y(80) + 5, '혼합층', 12, '#173a66', weight=700) + T(x2 + w2 * 0.3, Y(560), '수온 약층', 12.5, '#173a66', weight=700) + T(x2 + w2 * 0.5, Y(1230) + 4, '심해층', 12.5, '#ffffff', weight=700)
    b += T(x2 + w2 * 0.9, Y(330), '층이', 11.5, '#ffffff', weight=700) + T(x2 + w2 * 0.9, Y(330) + 16, '나뉘지', 11.5, '#ffffff', weight=700) + T(x2 + w2 * 0.9, Y(330) + 32, '않는다', 11.5, '#ffffff', weight=700)
    for u, s in ((0.0, '적도'), (0.45, '중위도'), (1.0, '고위도')):
        b += T(x2 + u * w2, y - 8, s, 11, INK, {0.0: 'start', 1.0: 'end'}.get(u, 'middle'), 700)
    b += T(x2 + w2 / 2, y + h + 22, '(나) 위도에 따른 층의 두께', 12, INK, weight=700)
    return svg(680, 230, b)


def fig_shield():
    """외권: 태양 에너지와 태양풍, 지구 자기장"""
    d, f = grad([(0, '#141b3f'), (1, '#27336b')], 0, 0, 1, 0)
    b = d + rect(0, 0, 680, 170, f, 'none', 0, 0) + starfield(90, 4, 580, 160, 50, 11)
    cy = 86
    b += circle(-30, cy, 78, '#ffd25e', '#f0a92e', 3) + T(20, cy + 5, '태양', 12.5, '#7c4408', weight=700)
    ex = 452
    # 자기장
    for q in (0.55, 0.8, 1.05):
        b += path(f'M{ex},{cy - 17} C{ex - 34 - 52 * q:.0f},{cy - 40 - 42 * q:.0f} {ex - 40 - 62 * q:.0f},{cy + 40 + 42 * q:.0f} {ex},{cy + 17}', 'none', '#8fd0f0', 1.5)
        b += path(f'M{ex},{cy - 17} C{ex + 40 + 90 * q:.0f},{cy - 44 - 38 * q:.0f} {ex + 46 + 110 * q:.0f},{cy + 44 + 38 * q:.0f} {ex},{cy + 17}', 'none', '#8fd0f0', 1.5)
    b += earth(ex, cy, 19)
    # 태양풍: 자기장에 막혀 비켜 간다
    for y0, bend in ((22, -1), (52, -1), (120, 1), (150, 1)):
        yb = cy + bend * (80 if abs(y0 - cy) > 50 else 72)
        b += path(f'M92,{y0} H{330 if abs(y0 - cy) > 50 else 318} C{370},{y0} {380},{yb} {452},{yb} H560', 'none', '#f29b57', 2, '7 4') + poly([(560, yb - 5), (572, yb), (560, yb + 5)], '#f29b57')
    # 태양 에너지(빛)
    from astro import ray
    b += ray(70, cy, ex - 26, cy, '#ffe28a', 2.4, 22, 3.6)
    b += T(218, cy - 10, '태양 에너지(빛)', 12, '#ffe28a', weight=700) + T(200, 40, '태양풍(전하를 띤 입자의 흐름)', 11.5, '#ffc08a', weight=700)
    b += T(ex + 168, cy + 5, '지구 자기장', 12, '#bfe6fa', weight=700)
    return svg(680, 172, clip(1, 1, 678, 168, b, 8, '#27336b'))


# ── 예제·문제 그림 ───────────────────────────────────────
def _wedge(cx, cy, r, labs, plain=True):
    """부채꼴 지구 단면 (위가 지표)"""
    a0, a1 = -116, -64
    b = ''

    def sec(q, c):
        R, p, s = r * q, math.radians(a0), math.radians(a1)
        return path(f'M{cx},{cy} L{cx + R * math.cos(p):.1f},{cy + R * math.sin(p):.1f} A{R:.1f},{R:.1f} 0 0 1 {cx + R * math.cos(s):.1f},{cy + R * math.sin(s):.1f}Z', c, INK, 1.2)

    for q, c in ((1.0, '#aab3c2'), (0.96, '#e6e9ef'), (0.546, '#ffffff'), (0.2, '#cdd3de')):
        b += sec(q, c)
    for q, s in labs:
        b += T(cx, cy - r * q + 5, s, 13, INK, weight=700)
    return b


def fig_ex_geo():
    cx, cy, r = 92, 176, 166
    b = _wedge(cx, cy, r, ((0.75, 'B'), (0.37, 'C'), (0.12, 'D')))
    b += line(cx + 30, cy - r * 0.965, cx + 62, cy - r - 2, GRAY, 1.1) + T(cx + 71, cy - r + 1, 'A', 13, INK, weight=700)
    for q, s in ((0.96, '약 5~35 km'), (0.546, '약 2900 km'), (0.2, '약 5100 km')):
        a = math.radians(-64)
        x, y = cx + r * q * math.cos(a), cy + r * q * math.sin(a)
        b += line(x, y, 176, y, GRAY, 1, '3 2') + T(180, y + 4, s, 10.8, INK, 'start')
    return svg(250, 182, b)


def fig_ex_air():
    """대류권에서 높이에 따른 기온"""
    b, X, Y, bands = _air_graph(40, 14, 176, 150, True)
    x, y, w, h = 40, 14, 176, 150
    pts = [(X(t), Y(z)) for z, t in AIR]
    b += '<polyline points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in pts) + f'" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
    b += rect(x, y, w, h, 'none', INK, 0, 1.2)
    for z in (0, 50, 100):
        b += line(x - 4, Y(z), x, Y(z), INK, 1.1) + T(x - 7, Y(z) + 4, str(z), 10.5, INK, 'end')
    for z, s in ((5, 'A'), (30, 'B'), (65, 'C'), (98, 'D')):
        b += T(x + w + 14, Y(z) + 5, s, 13, INK, weight=700)
    b += T(x + w / 2, y + h + 17, '기온(°C)', 10.5, INK) + f'<text transform="translate(10 {y + h / 2:.0f}) rotate(-90)" text-anchor="middle" font-size="10.5" fill="{INK}">높이(km)</text>'
    return svg(250, 186, b)


def _sea_graph(w, h, curves, labs):
    x, y = 42, 26
    X = lambda t: x + t / 30 * (w - 56)
    Y = lambda z: y + z / 1400 * (h - 34)
    b = arrow(x - 4, y, x + w - 44, y, INK, 1.2, 7) + arrow(x, y - 4, x, y + h - 26, INK, 1.2, 7)
    for t in (10, 20):
        b += line(X(t), y - 3, X(t), y + 3, INK, 1.1) + T(X(t), y - 8, str(t), 10.5, INK)
    b += T(x + w - 44, y - 9, '수온(°C)', 10.5, INK, 'end') + T(x - 6, y + 4, '0', 10.5, INK, 'end')
    for z in (500, 1000):
        b += line(x - 3, Y(z), x + 3, Y(z), INK, 1.1) + T(x - 6, Y(z) + 4, str(z), 10.5, INK, 'end')
    b += f'<text transform="translate(9 {y + h / 2:.0f}) rotate(-90)" text-anchor="middle" font-size="10.5" fill="{INK}">깊이(m)</text>'
    for kind, dash in curves:
        pts = ' '.join(f'{X(t):.1f},{Y(z):.1f}' for t, z in _ocean_curve(kind))
        b += f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="2.1" stroke-linejoin="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
    for t, z, s in labs:
        b += T(X(t), Y(z), s, 13, INK, weight=700)
    return b


def fig_q_sea():
    return svg(268, 190, _sea_graph(268, 186, (('low', None), ('mid', '6 3'), ('high', '2 2')), ((25.6, 250, 'A'), (12.8, 560, 'B'), (4.8, 160, 'C'))))


def fig_q_air():
    """높이에 따른 기온: A~D"""
    x, y, w, h = 42, 10, 190, 158
    b, X, Y, bands = _air_graph(x, y, w, h, True)
    pts = [(X(t), Y(z)) for z, t in AIR]
    b += '<polyline points="' + ' '.join(f'{a:.1f},{c:.1f}' for a, c in pts) + f'" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>' + rect(x, y, w, h, 'none', INK, 0, 1.2)
    for z in (0, 50, 100):
        b += line(x - 4, Y(z), x, Y(z), INK, 1.1) + T(x - 7, Y(z) + 4, str(z), 10.5, INK, 'end')
    for z, s in ((5, 'A'), (30, 'B'), (65, 'C'), (98, 'D')):
        b += T(x + w + 14, Y(z) + 5, s, 13, INK, weight=700)
    b += T(x + w / 2, y + h + 17, '기온', 10.8, INK) + f'<text transform="translate(10 {y + h / 2:.0f}) rotate(-90)" text-anchor="middle" font-size="10.5" fill="{INK}">높이(km)</text>'
    return svg(262, 190, b)


def fig_ex_moon():
    """지구와 달"""
    d, f = grad([(0, '#141b3f'), (1, '#27336b')])
    b = d + rect(0, 0, 220, 120, f, 'none', 0, 0) + starfield(4, 4, 212, 112, 24, 3) + earth(72, 56, 36) + moon(166, 56, 20)
    b += T(72, 110, '지구', 11.5, '#ffffff', weight=700) + T(166, 110, '달', 11.5, '#ffffff', weight=700)
    return svg(222, 122, clip(1, 1, 220, 118, b, 8, '#27336b'))


def fig_q_geo():
    cx, cy, r = 78, 158, 148
    b = _wedge(cx, cy, r, ((0.75, 'A'), (0.37, 'B'), (0.12, 'C')))
    return svg(156, 164, b)
