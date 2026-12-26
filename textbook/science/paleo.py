"""옛 대륙 분포 지도: 판게아(약 2억 5천만 년 전), 갈라지는 중(약 1억 년 전), 현재.

오늘날의 해안선(worldmap.WORLD)을 대륙 조각으로 나누고, 조각마다 구면 위에서 회전시켜 옛 위치에 놓는다.
- 약 2억 5천만 년 전: Torsvik 외(2008, Reviews of Geophysics) 표 2의 남아프리카 기준 회전값, 표 4의 고지자기 극(2억 4천만 년 전)
  오스트레일리아는 바다 밑의 대륙붕만큼 남극 대륙에 더 붙여 그린다.
- 약 1억 년 전: 대서양은 해저 자기 줄무늬로 정한 회전값 두 개(약 8천4백만, 1억 2천만 년 전) 사이의 값, 나머지는 어림값
중국과 동남아시아처럼 따로 떨어져 있던 조각은 나누지 않고 유라시아에 붙여 단순하게 그린다.

    globe(120, 60, 216, 250) + globe(350, 60, 216, 100) + globe(580, 60, 216, 0)
"""
import math

import worldmap as wm
from draw import INK, T, _gid, ellipse, path

D = math.pi / 180


# ── 구면 위의 회전 ────────────────────────────────────────
def rot(lat, lon, ang):
    """극 (lat, lon)을 축으로 ang도 돌리는 회전 행렬 (반시계 방향이 +)"""
    x, y, z = math.cos(lat * D) * math.cos(lon * D), math.cos(lat * D) * math.sin(lon * D), math.sin(lat * D)
    c, s = math.cos(ang * D), math.sin(ang * D)
    t = 1 - c
    return ((t * x * x + c, t * x * y - s * z, t * x * z + s * y), (t * x * y + s * z, t * y * y + c, t * y * z - s * x), (t * x * z - s * y, t * y * z + s * x, t * z * z + c))


def mul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)) for i in range(3))


def inv(a):
    return tuple(zip(*a))


def move(m, lon, lat):
    v = (math.cos(lat * D) * math.cos(lon * D), math.cos(lat * D) * math.sin(lon * D), math.sin(lat * D))
    x, y, z = (sum(m[i][k] * v[k] for k in range(3)) for i in range(3))
    return math.atan2(y, x) / D, math.asin(max(-1, min(1, z))) / D


# ── 대륙 조각 ─────────────────────────────────────────────
_E, _A = wm.WORLD[0], wm.WORLD[1]
_HIM = [(92, 26), (89, 27), (84, 28), (78, 32), (74, 35), (70, 33), (67, 29)]          # 인도와 유라시아가 맞닿은 곳
_ZAG = [(46, 33), (44, 36), (40, 37.5)]                                                  # 아라비아와 유라시아가 맞닿은 곳
_ANT = [(-57, -63.5), (-64, -66), (-68, -69), (-75, -72.5), (-90, -72.8), (-100, -72.3), (-115, -74), (-135, -74.6), (-150, -77), (-160, -78.2), (-180, -78.4), (-195, -78),
        (-190, -73), (-200, -70), (-215, -67.5), (-225, -66.6), (-240, -66.8), (-255, -65.8), (-270, -66.6), (-280, -67), (-290, -69.5), (-300, -67.5), (-310, -66),
        (-320, -68.5), (-335, -70), (-350, -70.3), (-364, -70.8), (-375, -73), (-388, -76.5), (-400, -78), (-418, -77), (-421, -74), (-422, -69), (-417, -64)]
BLOCK = {
    'AFR': [_E[103:187] + _ZAG[::-1]],
    'IND': [_E[86:98] + _HIM[::-1]],
    'EUR': [_E[0:86] + _HIM + _E[97:104] + _ZAG + _E[186:]],
    'NAM': [_A[0:86] + _A[158:], wm.WORLD[4], wm.WORLD[5], wm.WORLD[8]],
    'SAM': [_A[86:158]],
    'GRE': [wm.WORLD[3]],
    'MAD': [wm.WORLD[9]],
    'AUS': [wm.WORLD[2], wm.WORLD[34]],
    'ANT': [_ANT],
}
NOW = [('EUR', wm.WORLD[k]) for k in (6, 7, 10, 11, 12, 14, 19, 24, 25, 27, 28, 29, 32)] + [('AUS', wm.WORLD[k]) for k in (18, 22)]   # 현재 지도에만 그리는 섬
COLOR = {'AFR': '#f3cd98', 'SAM': '#bcdca0', 'NAM': '#cdbfe8', 'EUR': '#f4bcb0', 'IND': '#f7e294', 'AUS': '#aadbd2', 'ANT': '#f4f6fa', 'GRE': '#dfe4ee', 'MAD': '#f3cd98'}

# 약 2억 5천만 년 전 (남아프리카 기준)
FIT = {'AFR': rot(0, 0, 0), 'EUR': rot(51.9, 5.3, 44.5), 'GRE': rot(65.2, 5.6, 67.5), 'NAM': rot(67.7, -11.5, 78.3), 'SAM': rot(50.0, -32.5, 55.1),
       'MAD': rot(14.8, 137.5, -15.4), 'IND': rot(29.8, 42.1, -60.5), 'AUS': rot(44.3, 130.9, -53.0), 'ANT': rot(10.5, 148.8, -58.2)}
# 약 1억 년 전
_nam, _ant = rot(71.9, -20.3, 40.9), rot(-4, -35, 28)
MID = {'AFR': rot(0, 0, 0), 'MAD': rot(0, 0, 0), 'SAM': rot(57.8, -34.5, 42.5), 'NAM': _nam, 'GRE': mul(_nam, mul(inv(FIT['NAM']), FIT['GRE'])),
       'EUR': mul(_nam, mul(inv(FIT['NAM']), FIT['EUR'])), 'IND': mul(inv(FIT['MAD']), FIT['IND']), 'ANT': _ant, 'AUS': mul(_ant, mul(inv(FIT['ANT']), FIT['AUS']))}


def _pole(lat, lon):
    """남극이 (lat, lon)에 있던 때로 되돌리는 회전"""
    return rot(0, lon + 90, 90 + lat) if lat < 0 else rot(0, 0, 0)


AGE = {250: (FIT, _pole(-53.5, 47.4)), 100: (MID, _pole(-67.7, 60.8)), 0: ({k: rot(0, 0, 0) for k in BLOCK}, rot(0, 0, 0))}
LON0 = {250: 18, 100: 8, 0: 10}          # 지도의 가운데 경도


# ── 몰바이데 도법 ─────────────────────────────────────────
def _theta(lat):
    t = lat * D
    if abs(lat) > 89.9:
        return math.copysign(math.pi / 2, lat)
    for _ in range(12):
        t -= (2 * t + math.sin(2 * t) - math.pi * math.sin(lat * D)) / (2 + 2 * math.cos(2 * t))
    return t


def xy(cx, cy, w, dlon, lat):
    """가운데 (cx, cy), 폭 w인 지도에서 가운데 경도로부터 dlon도 떨어진 곳의 화면 좌표"""
    r = w / (4 * math.sqrt(2))
    t = _theta(lat)
    return cx + r * 2 * math.sqrt(2) / 180 * dlon * math.cos(t), cy - r * math.sqrt(2) * math.sin(t)


def where(age, block, lon, lat):
    """오늘날 (lon, lat)인 곳이 age 때 있던 곳: 지도 가운데 경도에서 떨어진 각도와 위도"""
    rel, frame = AGE[age]
    a, b = move(mul(frame, rel[block]), lon, lat)
    return (a - LON0[age] + 540) % 360 - 180, b


def _outline(cx, cy, w, m, lon0, pts):
    """(칠할 모양, 해안선)의 path. 극을 품은 조각은 극까지 이어 닫되 이은 선은 긋지 않는다."""
    q, last = [], None
    for lon, lat in pts + pts[:1]:
        a, b = move(m, lon, lat)
        a = (a - lon0 + 540) % 360 - 180
        if last is not None:
            a += 360 * round((last - a) / 360)
        q.append((a, b))
        last = a
    pole = []
    if abs(q[-1][0] - q[0][0]) > 180:
        s = -90 if sum(b for _, b in q) < 0 else 90
        pole = [(q[-1][0], s), (q[0][0], s)]
    P = lambda pts, k: 'M' + 'L'.join('%.1f,%.1f' % xy(cx, cy, w, a + k, b) for a, b in pts)
    ks = [k for k in (-360, 0, 360) if min(a for a, _ in q) + k < 180 and max(a for a, _ in q) + k > -180]
    return ''.join(P(q + pole, k) + 'Z' for k in ks), ''.join(P(q, k) for k in ks)


def globe(cx, cy, w, age, color=None, sea='#d9e9f8', ln='#8a7a5c', sw=0.6, frame='#8fa3bf', grid=True):
    """age(250, 100, 0)백만 년 전의 대륙 분포. color를 주면 모든 대륙을 한 색으로 칠한다."""
    rel, fr = AGE[age]
    c = _gid('gl')
    b = ellipse(cx, cy, w / 2, w / 4, sea, 'none', 0)
    if grid:
        for lat in (-60, -30, 0, 30, 60):
            (x1, y1), (x2, y2) = xy(cx, cy, w, -180, lat), xy(cx, cy, w, 180, lat)
            b += path(f'M{x1:.1f},{y1:.1f} H{x2:.1f}', 'none', '#b9cfe6' if lat else '#8fb0d6', 0.5 if lat else 0.8)
    lands = [(k, p, mul(fr, rel[k])) for k, polys in BLOCK.items() for p in polys]
    if age == 0:
        lands += [(k, p, fr) for k, p in NOW]
    for k, p, m in lands:
        f, d = _outline(cx, cy, w, m, LON0[age], p)
        b += path(f, color or COLOR[k], 'none', 0) + path(d, 'none', ln, sw)
    return (f'<defs><clipPath id="{c}"><ellipse cx="{cx}" cy="{cy}" rx="{w / 2}" ry="{w / 4}"/></clipPath></defs><g clip-path="url(#{c})">{b}</g>'
            + ellipse(cx, cy, w / 2, w / 4, 'none', frame, 1.2))


def fig_sheet():
    from draw import svg
    b = globe(340, 170, 660, 250)
    for k, a in enumerate((250, 100, 0)):
        b += globe(112 + 228 * k, 400, 216, a) + T(112 + 228 * k, 474, f'{a}백만 년 전' if a else '현재', 12, INK)
    return svg(680, 484, b)
