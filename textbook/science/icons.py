"""통합과학 자습서에서 되풀이해 쓰는 작은 그림(아이콘)과 지도.

모두 (cx, cy) = 가운데, r 또는 h = 크기를 받는다. draw.py의 도구로 그린다.
"""
import math
import random

from draw import (ANION, ATOM, BLUE, CATION, CYTO, GRAY, GREEN, INK, LBLUE, LGREEN, LORANGE, MEMB, MUTED, ORANGE, PURPLE, RED,
                  T, _gid, ball, blob, circle, ellipse, group, line, mix, path, poly, rect, smooth)

SKY, NAVY, SEA, LAND, LAND_LN = '#e4effc', '#1b2550', '#dcebfa', '#e9efdc', '#93a873'


def ring(cx, cy, r, body, bg='#ffffff', ln='#c9d2e3', sw=1.4):
    """동그란 틀 안에 그림을 오려 넣는다. body는 (0, 0)을 가운데로 그린 그림이다."""
    cid = _gid('ic')
    return (f'<defs><clipPath id="{cid}"><circle cx="0" cy="0" r="{r}"/></clipPath></defs>'
            f'<g transform="translate({cx:.1f} {cy:.1f})"><g clip-path="url(#{cid})">{circle(0, 0, r, bg, "none", 0)}{body}</g>'
            f'{circle(0, 0, r, "none", ln, sw)}</g>')


# ── 물질과 생물 ───────────────────────────────────────────
def atom_icon(cx, cy, r, color=BLUE):
    b = ''
    for a in (0, 60, 120):
        b += ellipse(cx, cy, r, r * 0.38, 'none', color, max(1, r * 0.06), a)
    b += circle(cx, cy, r * 0.17, RED, 'none', 0)
    for a, t in ((0, 20), (60, 200), (120, 100)):
        x, y = r * math.cos(math.radians(t)), r * 0.38 * math.sin(math.radians(t))
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        b += circle(cx + x * c - y * s, cy + x * s + y * c, r * 0.09, color, 'none', 0)
    return b


def virus(cx, cy, r, color='#c2603c'):
    b = ''
    for k in range(12):
        a = math.radians(30 * k)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        b += line(cx + r * 0.68 * math.cos(a), cy + r * 0.68 * math.sin(a), x, y, color, r * 0.07) + circle(x, y, r * 0.09, color, 'none', 0)
    return b + circle(cx, cy, r * 0.7, '#f6d3c4', color, r * 0.07) + circle(cx - r * 0.2, cy - r * 0.15, r * 0.12, '#e7a78e', 'none', 0) \
        + circle(cx + r * 0.22, cy + r * 0.2, r * 0.14, '#e7a78e', 'none', 0)


def red_cell(cx, cy, r):
    return ellipse(cx, cy, r, r * 0.8, '#e06a62', '#a83a34', r * 0.07) + ellipse(cx, cy, r * 0.48, r * 0.34, '#f0a29c', 'none', 0)


def person(cx, cy, h, color=INK):
    """서 있는 사람. (cx, cy) = 발 사이의 바닥, h = 키"""
    u = h / 8
    b = circle(cx, cy - 7.1 * u, 0.85 * u, color, 'none', 0)
    b += path(f'M{cx},{cy - 6 * u} V{cy - 3.4 * u} M{cx},{cy - 3.4 * u} L{cx - 1.1 * u},{cy} M{cx},{cy - 3.4 * u} L{cx + 1.1 * u},{cy} '
              f'M{cx - 1.7 * u},{cy - 3.6 * u} L{cx},{cy - 5.6 * u} L{cx + 1.7 * u},{cy - 3.6 * u}', 'none', color, 0.95 * u)
    return b


def runner(cx, cy, h, color=INK):
    """오른쪽으로 달리는 사람. (cx, cy) = 바닥"""
    u = h / 8
    b = circle(cx + 1.0 * u, cy - 7.1 * u, 0.85 * u, color, 'none', 0)
    b += path(f'M{cx + 0.6 * u:.1f},{cy - 6 * u:.1f} L{cx - 0.4 * u:.1f},{cy - 3.4 * u:.1f} L{cx + 1.5 * u:.1f},{cy - 2.2 * u:.1f} L{cx + 1.0 * u:.1f},{cy:.1f} '
              f'M{cx - 0.4 * u:.1f},{cy - 3.4 * u:.1f} L{cx - 1.1 * u:.1f},{cy - 1.7 * u:.1f} L{cx - 2.7 * u:.1f},{cy - 1.4 * u:.1f} '
              f'M{cx + 0.5 * u:.1f},{cy - 5.6 * u:.1f} L{cx + 1.9 * u:.1f},{cy - 4.2 * u:.1f} L{cx + 2.9 * u:.1f},{cy - 5.0 * u:.1f} '
              f'M{cx + 0.5 * u:.1f},{cy - 5.6 * u:.1f} L{cx - 1.3 * u:.1f},{cy - 4.8 * u:.1f} L{cx - 1.7 * u:.1f},{cy - 3.4 * u:.1f}', 'none', color, 0.9 * u)
    return b


def mountain(cx, cy, w, h):
    """산. (cx, cy) = 바닥 가운데"""
    b = poly([(cx - w * 0.5, cy), (cx - w * 0.08, cy - h), (cx + w * 0.34, cy)], '#8fae86', '#5d7d55', 1.1)
    b += poly([(cx + w * 0.02, cy), (cx + w * 0.26, cy - h * 0.62), (cx + w * 0.5, cy)], '#a9c4a0', '#5d7d55', 1.1)
    return b + poly([(cx - w * 0.08, cy - h), (cx - w * 0.19, cy - h * 0.72), (cx - w * 0.1, cy - h * 0.78), (cx - w * 0.03, cy - h * 0.7),
                     (cx + w * 0.04, cy - h * 0.72)], '#ffffff', '#5d7d55', 0.7)


def heart(cx, cy, r, color=RED):
    return path(f'M{cx},{cy + r * 0.85:.1f} C{cx - r * 1.6:.1f},{cy - r * 0.2:.1f} {cx - r * 0.75:.1f},{cy - r * 1.2:.1f} {cx},{cy - r * 0.35:.1f} '
                f'C{cx + r * 0.75:.1f},{cy - r * 1.2:.1f} {cx + r * 1.6:.1f},{cy - r * 0.2:.1f} {cx},{cy + r * 0.85:.1f}Z', '#f2b1b1', color, 1.4)


def eye(cx, cy, r):
    return (path(f'M{cx - r},{cy} Q{cx},{cy - r * 0.95} {cx + r},{cy} Q{cx},{cy + r * 0.95} {cx - r},{cy}Z', '#fff', INK, 1.3)
            + circle(cx, cy, r * 0.38, '#7a5a3a', INK, 0.8) + circle(cx, cy, r * 0.17, INK, 'none', 0) + circle(cx + r * 0.1, cy - r * 0.12, r * 0.08, '#fff', 'none', 0))


# ── 우주 ──────────────────────────────────────────────────
def earth(cx, cy, r):
    b = circle(cx, cy, r, '#6fa9e6', '#3d6fb0', max(0.9, r * 0.04))
    s = r / 43
    for d in ('M-34,-22 q12,-14 26,-9 q2,11 -8,15 q-4,12 -13,8 q-9,-3 -5,-14Z', 'M-24,8 q13,-6 19,5 q-1,14 -10,18 q-11,-8 -9,-23Z',
              'M4,-39 q14,-1 22,9 q-10,9 -21,3Z', 'M8,-14 q16,-8 27,3 q1,15 -9,24 q-12,-2 -12,-14 q-8,-3 -6,-13Z'):
        b += f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})">{path(d, "#8fc98a", "none", 0)}</g>'
    return b


def sun(cx, cy, r, rays=True):
    b = ''
    if rays:
        for k in range(12):
            a = math.radians(30 * k)
            b += line(cx + r * 1.22 * math.cos(a), cy + r * 1.22 * math.sin(a), cx + r * 1.55 * math.cos(a), cy + r * 1.55 * math.sin(a), '#f0a92e', max(1, r * 0.1))
    return b + circle(cx, cy, r, '#ffd25e', '#e59a1a', max(1, r * 0.07))


def moon(cx, cy, r):
    b = circle(cx, cy, r, '#d9dce3', '#8a94a6', max(0.8, r * 0.05))
    for dx, dy, q in ((-0.35, -0.3, 0.2), (0.3, 0.1, 0.26), (-0.15, 0.45, 0.16), (0.35, -0.45, 0.12)):
        b += circle(cx + dx * r, cy + dy * r, r * q, '#bfc4cf', 'none', 0)
    return b


def galaxy(cx, cy, r, seed=3, core='#ffe9b0', arm='#b9c9ff'):
    """소용돌이 은하"""
    rnd = random.Random(seed)
    b = ellipse(cx, cy, r * 0.95, r * 0.95, '#2b3772', 'none', 0)
    for k in range(2):
        pts = []
        for i in range(26):
            a = math.pi * k + i * 0.24
            q = r * (0.12 + 0.034 * i)
            pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
        d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        b += path(d, 'none', arm, r * 0.13, extra=' stroke-opacity="0.75"')
    for _ in range(int(r * 1.3)):
        a, q = rnd.uniform(0, 6.283), r * 0.92 * math.sqrt(rnd.random())
        b += circle(cx + q * math.cos(a), cy + q * math.sin(a), 0.6 + rnd.random() * 0.5, '#ffffff', 'none', 0)
    return b + circle(cx, cy, r * 0.17, core, 'none', 0)


def stars(x, y, w, h, n, seed=1, color='#ffffff'):
    rnd = random.Random(seed)
    return ''.join(circle(x + rnd.random() * w, y + rnd.random() * h, 0.6 + rnd.random() * 0.9, color, 'none', 0) for _ in range(n))


def many_galaxies(r, seed=5):
    """은하가 흩어진 우주 (ring 안에 넣는다)"""
    rnd = random.Random(seed)
    b = ''
    for _ in range(26):
        a, q = rnd.uniform(0, 6.283), r * 0.95 * math.sqrt(rnd.random())
        x, y, s, rot = q * math.cos(a), q * math.sin(a), rnd.uniform(1.4, 3.6), rnd.uniform(0, 180)
        b += ellipse(x, y, s, s * 0.42, rnd.choice(['#ffe2a6', '#c7d4ff', '#ffd0c2']), 'none', 0, round(rot))
    return b


# ── 기기 ──────────────────────────────────────────────────
def satellite(cx, cy, s=1.0, rot=0):
    b = rect(-7, -6, 14, 12, '#d9dee8', INK, 2, 1.1)
    for d in (-1, 1):
        b += line(d * 7, 0, d * 11, 0, INK, 1.4) + rect(11 if d > 0 else -29, -5.5, 18, 11, '#7d9fe0', INK, 1, 1)
        for k in (1, 2):
            x = (11 if d > 0 else -29) + 6 * k
            b += line(x, -5.5, x, 5.5, INK, 0.6)
    b += path('M-4,6 Q0,12 4,6', 'none', INK, 1.2)
    return group(b, cx, cy, s, rot)


def phone(cx, cy, w=20, h=36, screen='#cfe0fb'):
    return (rect(cx - w / 2, cy - h / 2, w, h, INK, INK, 3.5, 1) + rect(cx - w / 2 + 2, cy - h / 2 + 4, w - 4, h - 8.5, screen, 'none', 1, 0)
            + circle(cx, cy + h / 2 - 2.3, 1.2, '#8a94a6', 'none', 0))


def clock(cx, cy, r, hh=10, mm=10, face='#fff'):
    b = circle(cx, cy, r, face, INK, max(1.2, r * 0.08))
    for k in range(12):
        a = math.radians(30 * k)
        b += line(cx + r * 0.8 * math.cos(a), cy + r * 0.8 * math.sin(a), cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a), INK, max(0.7, r * 0.05))
    for deg, q, w in ((30 * hh + mm / 2 - 90, 0.5, 0.11), (6 * mm - 90, 0.74, 0.07)):
        a = math.radians(deg)
        b += line(cx, cy, cx + r * q * math.cos(a), cy + r * q * math.sin(a), INK, max(1.1, r * w))
    return b + circle(cx, cy, r * 0.07, INK, 'none', 0)


def microscope(cx, cy, s=1.0):
    b = rect(-13, 16, 26, 4, INK, INK, 1.5, 0.5) + path('M6,16 Q17,2 6,-10', 'none', INK, 3.4)
    b += group(rect(-3.5, -20, 7, 20, '#9fb6df', INK, 1.5, 1) + rect(-2, -24, 4, 5, INK, INK, 0.8, 0.5) + rect(-2, 0, 4, 5, INK, INK, 0.8, 0.5), 2, -2, 1, 18)
    return group(b + rect(-10, 8, 13, 2.6, INK, INK, 0.5, 0.4), cx, cy, s)


def telescope(cx, cy, s=1.0):
    b = line(0, 2, -9, 20, INK, 2) + line(0, 2, 9, 20, INK, 2) + line(0, 2, 0, 20, INK, 2)
    b += group(rect(-15, -4.5, 30, 9, '#9fb6df', INK, 1.5, 1.1) + rect(14, -6, 5, 12, '#c9d6f2', INK, 1, 1) + rect(-20, -2.5, 6, 5, INK, INK, 0.8, 0.5), 0, 0, 1, -32)
    return group(b, cx, cy, s)


# ── 지도 ──────────────────────────────────────────────────
# 한반도 윤곽(경도, 위도). 눈으로 알아볼 수 있을 만큼만 간단히 나타낸 것이다.
KOREA = [(124.4, 39.9), (125.1, 39.6), (125.2, 39.0), (124.9, 38.6), (124.7, 38.1), (125.4, 37.7), (126.3, 37.8), (126.6, 37.4), (126.8, 37.0),
         (126.2, 36.8), (126.5, 36.3), (126.6, 35.9), (126.4, 35.5), (126.3, 35.0), (126.3, 34.5), (126.6, 34.3), (127.1, 34.5), (127.4, 34.6),
         (127.7, 34.7), (128.1, 34.8), (128.6, 34.9), (129.0, 35.1), (129.4, 35.5), (129.5, 36.0), (129.4, 37.0), (129.1, 37.5), (128.6, 38.2),
         (128.2, 38.8), (127.5, 39.2), (127.5, 39.7), (128.3, 40.0), (129.2, 40.7), (129.7, 41.0), (129.8, 41.7), (130.6, 42.3), (130.0, 42.9),
         (129.1, 42.2), (128.0, 42.0), (126.9, 41.7), (126.0, 41.0), (125.0, 40.5)]
KYUSHU = [(129.7, 33.3), (130.4, 33.8), (131.0, 33.9), (131.7, 33.6), (132.0, 32.8), (131.5, 31.9), (131.3, 31.4), (130.7, 31.1), (130.2, 31.3),
          (130.2, 32.1), (129.8, 32.6)]
HONSHU = [(130.9, 34.0), (131.0, 34.4), (131.8, 34.8), (132.7, 35.4), (133.4, 35.6), (134.6, 35.7), (135.6, 35.6), (136.2, 36.2), (136.7, 37.3),
          (137.3, 36.8), (138.5, 37.3), (139.5, 38.6), (140.0, 39.9), (140.3, 41.1), (141.4, 41.3), (142.0, 39.6), (141.0, 38.2), (140.8, 36.9),
          (140.8, 35.7), (139.8, 35.0), (138.8, 34.8), (137.2, 34.6), (136.0, 33.6), (135.2, 34.1), (134.0, 34.6), (132.5, 34.2)]
SHIKOKU = [(132.4, 33.3), (133.0, 34.0), (134.2, 34.3), (134.7, 33.8), (134.0, 33.4), (133.0, 32.8)]


class MapView:
    """경도·위도를 화면 좌표로 바꾸는 간단한 지도 (동서 간격은 위도에 맞춰 줄인다)"""

    def __init__(self, x, y, w, h, lon0, lon1, lat0, lat1):
        self.x, self.y, self.w, self.h = x, y, w, h
        self.lon0, self.lon1, self.lat0, self.lat1 = lon0, lon1, lat0, lat1

    def P(self, lon, lat):
        return (self.x + (lon - self.lon0) / (self.lon1 - self.lon0) * self.w,
                self.y + (self.lat1 - lat) / (self.lat1 - self.lat0) * self.h)

    def draw(self, lands, sea=SEA, land=LAND, ln=LAND_LN, jeju=True):
        cid = _gid('mp')
        b = rect(self.x, self.y, self.w, self.h, sea, 'none', 4, 0)
        for pts in lands:
            b += smooth([self.P(*p) for p in pts], land, ln, 1)
        if jeju:
            x, y = self.P(126.55, 33.38)
            kx, ky = self.w / (self.lon1 - self.lon0), self.h / (self.lat1 - self.lat0)
            b += ellipse(x, y, 0.42 * kx, 0.17 * ky, land, ln, 1, -8)
        return (f'<defs><clipPath id="{cid}"><rect x="{self.x}" y="{self.y}" width="{self.w}" height="{self.h}" rx="4"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">{b}</g>' + rect(self.x, self.y, self.w, self.h, 'none', '#b7c4d8', 4, 1.1))


def p10(e, size=11, m=None):
    """그림 글자 속 10의 거듭제곱. p10(-10) → 10⁻¹⁰, p10(7, m='1.3') → 1.3×10⁷ (size = 그 글자의 크기)"""
    e = str(e).replace('-', '−')
    head = f'{m}×10' if m else '10'
    return f'{head}<tspan dy="-{size * 0.4:.1f}" font-size="{size * 0.72:.1f}">{e}</tspan><tspan dy="{size * 0.4:.1f}">​</tspan>'


def typhoon(cx, cy, r, cloud='#ffffff'):
    """위에서 본 태풍 (북반구: 시계 반대 방향으로 휘감아 들어간다)"""
    b = ''
    for k in range(4):
        pts = []
        for i in range(24):
            t = i / 23
            a = math.pi / 2 * k + t * 3.4
            q = r * (0.16 + 0.8 * t)
            pts.append((cx + q * math.cos(a), cy + q * math.sin(a), r * (0.34 - 0.26 * t)))
        b += ''.join(circle(x, y, f'{w:.1f}', cloud, 'none', 0) for x, y, w in pts)
    return b + circle(cx, cy, r * 0.11, '#3f6fb5', 'none', 0)


def bolt(cx, cy, s=1.0, color='#f6c22e'):
    """번개"""
    return group(poly([(-2, -16), (8, -16), (2, -4), (9, -4), (-6, 17), (-1, 2), (-8, 2)], color, '#b8860b', 1), cx, cy, s)


def orbit_earth(r):
    """해 둘레를 도는 지구 (ring 안, 가운데가 (0, 0))"""
    return ellipse(0, 0, r * 0.72, r * 0.42, 'none', '#8aa0d8', 1.2, 0, '3 2') + sun(0, 0, r * 0.2, False) + earth(r * 0.58, r * 0.25, r * 0.13)


def night_day(r):
    """낮과 밤이 있는 지구 (ring 안)"""
    b = earth(0, 0, r * 0.66)
    q = r * 0.66
    return b + path(f'M0,{-q:.1f} A{q:.1f},{q:.1f} 0 0 1 0,{q:.1f} Z', '#16204a', 'none', 0, extra=' fill-opacity="0.72"') + sun(-r * 0.98, -r * 0.2, r * 0.17, False)


# ── 측정 도구 ─────────────────────────────────────────────
def ruler(x, y, w, h, n, big=5, fill='#fbe7b5', stroke='#a8812f', top=True, sub=1):
    """자. n = 눈금 칸 수, big = 긴 눈금 간격(칸)"""
    b = rect(x, y, w, h, fill, stroke, 1.5, 1.2)
    for k in range(n * sub + 1):
        xx = x + w * k / (n * sub)
        ln = h * (0.5 if k % (big * sub) == 0 else 0.34 if k % sub == 0 else 0.2)
        b += line(xx, y if top else y + h, xx, y + ln if top else y + h - ln, stroke, 0.9)
    return b


def thermometer(cx, cy, h, level=0.6, color=RED, w=7):
    """온도계. (cx, cy) = 둥근 끝의 가운데, h = 관의 길이, level = 0~1"""
    b = rect(f'{cx - w / 2:.1f}', f'{cy - h:.1f}', w, h, '#ffffff', INK, w / 2, 1.2) + circle(cx, cy, w * 0.95, color, INK, 1.2)
    b += rect(f'{cx - w / 2 + 1.7:.1f}', f'{cy - h * level:.1f}', w - 3.4, f'{h * level:.1f}', color, 'none', 1, 0)
    for k in range(6):
        y = cy - h * (0.2 + 0.14 * k)
        b += line(cx + w / 2 + 2, y, cx + w / 2 + (6 if k % 2 == 0 else 4), y, INK, 0.9)
    return b


def candle(cx, cy, h=30):
    """양초. (cx, cy) = 바닥 가운데"""
    b = rect(cx - 7, cy - h, 14, h, '#fbf3dc', '#b9a36a', 2, 1.2) + line(cx, cy - h, cx, cy - h - 5, INK, 1.2)
    f = cy - h - 5
    return b + path(f'M{cx},{f - 19} Q{cx + 9},{f - 6} {cx},{f + 1} Q{cx - 9},{f - 6} {cx},{f - 19}Z', '#ffb43a', '#e07b1f', 1) \
        + path(f'M{cx},{f - 10} Q{cx + 4},{f - 4} {cx},{f} Q{cx - 4},{f - 4} {cx},{f - 10}Z', '#fff2b8', 'none', 0)


def bottle(cx, cy, h=46, w=20, fill='#cfe6fb', cap=BLUE):
    """물병. (cx, cy) = 바닥 가운데"""
    b = path(f'M{cx - w / 2},{cy} V{cy - h * 0.66:.1f} Q{cx - w / 2},{cy - h * 0.8:.1f} {cx - w * 0.2:.1f},{cy - h * 0.86:.1f} H{cx + w * 0.2:.1f} '
             f'Q{cx + w / 2},{cy - h * 0.8:.1f} {cx + w / 2},{cy - h * 0.66:.1f} V{cy} Z', fill, '#5b7fae', 1.3)
    b += rect(f'{cx - w * 0.2:.1f}', f'{cy - h:.1f}', f'{w * 0.4:.1f}', f'{h * 0.13:.1f}', cap, '#2b3772', 1, 0.8)
    return b + rect(f'{cx - w / 2:.1f}', f'{cy - h * 0.52:.1f}', w, f'{h * 0.24:.1f}', '#ffffff', '#5b7fae', 0, 0.9)


def scale_dish(cx, cy, w=54, text='', item=''):
    """전자저울. (cx, cy) = 바닥 가운데"""
    b = rect(cx - w / 2, cy - 15, w, 15, '#dfe4ee', INK, 3, 1.2) + rect(cx - w / 2 + 4, cy - 20, w - 8, 5, '#aeb8ca', INK, 1.5, 1)
    b += rect(cx - 17, cy - 12, 34, 9, '#1f3b2c', INK, 1, 0.7) + T(cx, cy - 4.8, text, 7.5, '#9df0b8', weight=700)
    return b + item


def balance(cx, cy, s=1.0, left='', right=''):
    """양팔저울. (cx, cy) = 바닥 가운데"""
    b = line(0, 0, 0, -52, INK, 3) + rect(-18, -4, 36, 5, INK, INK, 2, 1) + line(-34, -48, 34, -48, INK, 2.4) + circle(0, -50, 3, '#e0b13c', INK, 1)
    for x in (-34, 34):
        b += line(x, -48, x - 11, -22, GRAY, 1) + line(x, -48, x + 11, -22, GRAY, 1) + path(f'M{x - 13},-22 Q{x},-12 {x + 13},-22Z', '#d9dee8', INK, 1.1)
    return group(b + left + right, cx, cy, s)


def bulb(cx, cy, r=11, on=True):
    """전구"""
    b = circle(cx, cy, r, '#fff3b0' if on else '#f2f4f8', INK, 1.3) + rect(f'{cx - r * 0.42:.1f}', f'{cy + r * 0.85:.1f}', f'{r * 0.84:.1f}', f'{r * 0.6:.1f}', '#aeb8ca', INK, 1, 1)
    if on:
        for k in range(-2, 3):
            a = math.radians(-90 + 36 * k)
            b += line(cx + r * 1.3 * math.cos(a), cy + r * 1.3 * math.sin(a), cx + r * 1.7 * math.cos(a), cy + r * 1.7 * math.sin(a), '#e59a1a', 1.5)
    return b
