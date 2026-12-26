"""통합과학1 Ⅰ-01 시간과 공간 그림

그림 약속: 미시 세계 보라, 거시 세계 파랑, 시간 주황. 규모 축의 한 칸은 10배이다.
"""
import math

from draw import *  # noqa: F401,F403
from draw import _gid
from icons import (atom_icon, bolt, clock, earth, galaxy, heart, many_galaxies, moon, mountain, night_day, orbit_earth, p10, person, phone,
                   red_cell, ring, satellite, stars, sun, typhoon, virus, NAVY, SKY)

MIC, MIC_LN, MIC_TX = '#efe6fa', '#b9a0dd', '#6a3fa6'
MAC, MAC_LN, MAC_TX = '#e6eefc', '#a9bfea', '#2f55a8'
TIM, TIM_LN, TIM_TX = '#fdeedd', '#e8b57f', '#b0610f'


# ── 첫머리: 규모가 다른 세 현상 ───────────────────────────
def fig_open():
    b = ''
    data = [('물 분자의 진동', '#f3f6fd', None, [f'크기 약 {p10(-10, 11.5)} m', f'한 번 진동에 약 {p10(-14, 11.5)}초']),
            ('태풍', '#6d9fd8', typhoon(0, 0, 34), [f'지름 약 {p10(6, 11.5)} m', f'약 일주일({p10(6, 11.5)}초쯤)']),
            ('우리은하의 회전', NAVY, galaxy(0, 0, 33), [f'지름 약 {p10(21, 11.5)} m', f'한 바퀴에 약 {p10(16, 11.5)}초'])]
    for i, (name, bg, body, lines) in enumerate(data):
        x = 3 + 229 * i
        b += rect(x, 2, 216, 96, '#fff', '#c9d2e3', 8, 1.3)
        if body is None:
            body = model('H2O', 0, 2, 27)
        b += ring(x + 48, 50, 38, body, bg)
        b += T(x + 96, 34, name, 13, INK, 'start', 700)
        b += T(x + 96, 58, lines[0], 11.5, MUTED, 'start') + T(x + 96, 78, lines[1], 11.5, MUTED, 'start')
    # 물 분자가 떨리는 모습(호 모양 줄)
    for dx, dy, a in ((-27, 24, 135), (27, 24, 45)):
        cx, cy = 51 + dx, 52 + dy - 6
        for q in (0, 1):
            r = 4 + 4 * q
            a0, a1 = math.radians(a - 40), math.radians(a + 40)
            b += path(f'M{cx + r * math.cos(a0):.1f},{cy + r * math.sin(a0):.1f} A{r},{r} 0 0 1 {cx + r * math.cos(a1):.1f},{cy + r * math.sin(a1):.1f}',
                      'none', ORANGE, 1.4)
    return svg(680, 100, b)


# ── 1절: 시간과 공간 좌표에 놓은 자연 현상 ────────────────
def fig_spacetime():
    W, H, L, Rr, Tp, B = 680, 312, 60, 70, 12, 28
    x0, x1, y0, y1 = -12, 23, -18, 18
    X = lambda v: L + (v - x0) / (x1 - x0) * (W - L - Rr)
    Y = lambda v: Tp + (y1 - v) / (y1 - y0) * (H - Tp - B)
    xm = X(-4)
    b = rect(L, Tp, f'{xm - L:.1f}', H - Tp - B, MIC, 'none', 0, 0) + rect(f'{xm:.1f}', Tp, f'{W - Rr - xm:.1f}', H - Tp - B, '#f0f5fe', 'none', 0, 0)
    for e in range(-10, 23, 5):
        b += line(X(e), Tp, X(e), H - B, '#ffffff', 1.3) + line(X(e), H - B, X(e), H - B + 4, INK, 1.1)
        b += T(X(e), H - B + 18, p10(e, 11), 11, INK)
    for e in range(-15, 18, 5):
        b += line(L, Y(e), W - Rr, Y(e), '#ffffff', 1.3) + line(L - 4, Y(e), L, Y(e), INK, 1.1)
        b += T(L - 7, Y(e) + 4, p10(e, 11), 11, INK, 'end')
    for v, s in ((0, '1초'), (4.94, '하루'), (7.5, '1년'), (9.4, '사람의 일생')):
        b += line(L, Y(v), W - Rr, Y(v), '#e0a35e', 1, '4 3') + T(W - Rr + 5, Y(v) + 4, s, 10.5, TIM_TX, 'start')
    b += arrow(L, H - B, W - Rr + 14, H - B, INK, 1.3, 8) + arrow(L, H - B, L, 2, INK, 1.3, 8)
    b += T(W - Rr + 14, H - B + 18, '길이(m)', 11, INK, 'middle', 700) + T(L + 7, 11, '시간(초)', 11, INK, 'start', 700)
    b += T((L + xm) / 2, Y(12.2), '미시 세계', 12, MIC_TX, 'middle', 700) + T(X(0.5), Y(12.2), '거시 세계', 12, MAC_TX, 'middle', 700)
    pts = [(-10, -16, '원자 속 전자의 움직임', 'r'), (-10, -14, '분자의 진동', 'r'), (-5, 5, '세포 분열', 'l'), (-1.2, -1.7, '벌새의 날갯짓', 'l'),
           (-1, 0, '심장 박동', 'u'), (3.5, -0.7, '번개', 'r'), (4, 3.5, '소나기', 'd'), (5.8, 5.8, '태풍', 'u'), (7.1, 4.94, '지구의 자전', 'r'),
           (11.5, 7.5, '지구의 공전', 'u'), (6.4, 15.2, '히말라야산맥이 솟아오른 과정', 'r'), (21, 15.9, '우리은하의 회전', 'b')]
    for px, py, s, pos in pts:
        x, y = X(px), Y(py)
        b += circle(x, y, 4.2, ORANGE, '#fff', 1.2)
        tx, ty, an = {'r': (x + 8, y + 4, 'start'), 'l': (x - 8, y + 4, 'end'), 'u': (x, y - 8, 'middle'), 'd': (x, y + 16, 'middle'),
                      'b': (x - 8, y - 7, 'middle')}[pos]
        b += T(tx, ty, s, 11.5, INK, an, 700, halo=True)
    return svg(W, H, b)


# ── 2절·3절: 규모 축 ──────────────────────────────────────
def _scale(e0, e1, step, bands, tops, bottoms, unit, W=680, m=36, r=24):
    """10의 거듭제곱 축. bands = [(시작, 끝, 바탕색, 글자색, 이름)], tops·bottoms = [(지수, 이름, 값, 바탕색, 그림)]"""
    X = lambda v: m + (v - e0) / (e1 - e0) * (W - 2 * m)
    b = ''
    for a, z, bg, tc, name in bands:
        xa, xz = X(a) - (m - 6 if a == e0 else 0), X(z) + (m - 6 if z == e1 else 0)
        b += rect(f'{xa:.1f}', 104, f'{xz - xa:.1f}', 42, bg, 'none', 0, 0)
        b += T((xa + xz) / 2, 140, name, 11, tc, 'middle', 700)
    for e in range(e0, e1 + 1):
        big = e % step == 0
        b += line(X(e), 104, X(e), 104 + (6 if big else 3.5), '#5b6578', 1.1 if big else 0.8)
        if big:
            b += T(X(e), 123, p10(e, 11), 11, INK, 'middle', 700)
    b += line(6, 104, W - 6, 104, '#5b6578', 1.3)
    for rows, up in ((tops, True), (bottoms, False)):
        for e, name, val, bg, body in rows:
            x = X(e)
            half = 5.6 * len(name) + 2
            cx = min(max(x, half), W - half)
            cy = 62 if up else 189
            b += (line(x, 104, cx, cy + r, GRAY, 1.1) if up else line(x, 146, cx, cy - r, GRAY, 1.1)) + circle(x, 104 if up else 146, 2.2, INK, 'none', 0)
            b += ring(cx, cy, r, body, bg)
            ty = 13 if up else 229
            b += T(cx, ty, name, 11.5, INK, 'middle', 700) + T(cx, ty + 15, val, 10.5, MUTED)
    return svg(W, 250, b)


def _sun_earth():
    return sun(-13, 0, 7, False) + earth(15, 0, 3) + line(-5, 0, 11, 0, '#8aa0d8', 1.2, '3 2')


def _nucleus():
    return circle(0, 0, 13, '#e9776f', '#a83a34', 1.4) + T(0, 5, '+', 15, '#fff', weight=700)


def _near_star():
    return stars(-24, -24, 48, 48, 14, 7) + sun(-12, 8, 4.5, False) + circle(12, -9, 3.6, '#ff9d7a', 'none', 0) + line(-6, 4, 8, -6, '#c7d4ff', 1, '2 2')


def fig_space():
    tops = [(-15, '원자핵', f'약 {p10(-15, 10.5)} m', '#fdf3f2', _nucleus()),
            (-7, '바이러스', f'약 {p10(-7, 10.5)} m', '#fdf6ee', virus(0, 0, 17)),
            (0.23, '사람의 키', '약 1.7 m', '#f3f6fd', person(0, 19, 38, BLUE)),
            (7.1, '지구의 지름', f'약 {p10(7, 10.5, "1.3")} m', NAVY, earth(0, 0, 17)),
            (16.6, '이웃 별까지의 거리', f'약 {p10(16, 10.5, "4")} m', NAVY, _near_star()),
            (26.95, '관측 가능한 우주', f'약 {p10(26, 10.5, "9")} m', '#141a3c', many_galaxies(24))]
    bottoms = [(-10, '원자', f'약 {p10(-10, 10.5)} m', '#f3f6fd', atom_icon(0, 0, 18)),
               (-5.1, '적혈구', f'약 {p10(-6, 10.5, "8")} m', '#fdf3f2', red_cell(0, 0, 16)),
               (3.29, '한라산의 높이', f'약 {p10(3, 10.5, "2")} m', '#eaf3fd', mountain(0, 14, 44, 27)),
               (11.18, '지구와 태양 사이', f'약 {p10(11, 10.5, "1.5")} m', NAVY, _sun_earth()),
               (21, '우리은하의 지름', f'약 {p10(21, 10.5)} m', NAVY, galaxy(0, 0, 21))]
    return _scale(-15, 27, 5, [(-15, -4, MIC, MIC_TX, '미시 세계(맨눈으로 볼 수 없다)'), (-4, 27, MAC, MAC_TX, '거시 세계(맨눈으로 보이는 물체부터 우주까지)')],
                  tops, bottoms, 'm')


def fig_zoom():
    """손을 100배씩 확대해 본 모습 (화면의 폭: 10 cm → 1 mm → 10 μm → 100 nm → 1 nm)"""
    out, S, gap = '', 108, 35
    skin, skin_ln = '#f7d7bd', '#c08a62'
    # 손
    hand = ''.join(group(rect(-6.5, -h, 13, h + 8, skin, skin_ln, 6.5, 1.3), dx, dy, 1, rot)
                   for dx, dy, h, rot in ((-19, -4, 34, -10), (-6.5, -8, 40, -3), (6.5, -8, 38, 3), (19, -3, 30, 10)))
    hand += group(rect(-7, -30, 14, 38, skin, skin_ln, 7, 1.3), 26, 24, 1, 48)
    hand += rect(-26, -10, 52, 46, skin, skin_ln, 14, 1.3) + rect(-23, -12, 46, 22, skin, 'none', 4, 0) + rect(-17, 28, 34, 40, skin, 'none', 3, 0)
    hand += path('M-18,8 Q0,16 18,2 M-20,16 Q-2,30 2,36', 'none', '#dba57e', 1.2)
    # 피부의 잔주름(지문 골 간격 약 0.5 mm)
    ridge = ''.join(path(f'M-60,{y} q15,-13 30,-4 t30,-3 t30,-4 t30,-3', 'none', '#e2ab84', 11) for y in (-46, -12, 22, 56))
    # 세포
    cell = ''.join(blob(x, y, r, 6, 0.05, i, '#fdf3dc', '#c9a56b', 1.6) for i, (x, y, r) in enumerate(((-52, -40, 34), (52, -44, 32), (-50, 46, 33), (54, 44, 34))))
    cell += blob(0, 0, 43, 7, 0.05, 2, '#fdf0d0', '#b98d4b', 2) + circle(4, 2, 17, '#d9c6ef', '#7b4fb3', 1.6)
    cell += ''.join(ellipse(x, y, 7, 3.6, '#f8c9a0', '#c57a35', 1, a) for x, y, a in ((-24, -14, 30), (-22, 18, -30), (26, -20, 60), (8, 31, 5)))
    # DNA가 단백질에 감긴 실
    pts = [(-58 + 14.5 * i, 24 * math.sin(i * 1.15)) for i in range(9)]
    dna = smooth(pts, 'none', BLUE, 2.4, False)
    dna += ''.join(circle(x, y, 8.5, '#f3b9a4', '#b5583a', 1.3) + path(f'M{x - 8:.1f},{y + 3:.1f} Q{x:.1f},{y - 4:.1f} {x + 8:.1f},{y - 3:.1f} M{x - 7:.1f},{y + 6:.1f} Q{x + 1:.1f},{y:.1f} {x + 8:.1f},{y + 1:.1f}', 'none', BLUE, 1.8)
                   for x, y in pts[1:-1])
    # 원자
    atoms = ''.join(ball(x, y, r, e, True) for x, y, r, e in ((-36, -34, 16, 'H'), (-14, -22, 19, 'C'), (14, -30, 18, 'O'), (40, -18, 19, 'C'), (-38, 2, 18, 'N'),
                    (-10, 12, 19, 'C'), (18, 6, 18, 'N'), (44, 18, 16, 'H'), (-32, 36, 18, 'O'), (4, 41, 19, 'C'), (32, 40, 16, 'H')))
    data = [('손', -1, '#eaf2fc', hand), ('피부의 잔주름', -3, skin, ridge), ('세포', -5, '#fbf6ea', cell), ('DNA가 감긴 실', -7, '#f3f6fd', dna), ('원자', -9, '#f3f6fd', atoms)]
    for i, (name, e, bg, body) in enumerate(data):
        x, y = (S + gap) * i, 2
        cx, cy = x + S / 2, y + S / 2
        cid = _gid('zm')
        out += (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{S}" height="{S}"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">{rect(x, y, S, S, bg, "none", 0, 0)}{group(body, cx, cy)}</g>' + rect(x, y, S, S, 'none', '#7f8ba3', 0, 1.3))
        if i < 4:
            out += line(cx + 4, cy - 4, x + S + gap, y, RED, 0.9, '3 2') + line(cx + 4, cy + 4, x + S + gap, y + S, RED, 0.9, '3 2')
            out += rect(cx - 4, cy - 4, 8, 8, 'none', RED, 0, 1.4)
            out += rect(x + S + 1.5, cy - 9, gap - 3, 18, '#ffffff', RED, 9, 1) + T(x + S + gap / 2, cy + 4, '×100', 10, RED, weight=700)
        out += T(cx, y + S + 17, name, 12, INK, weight=700) + T(cx, y + S + 33, f'화면의 폭 {p10(e, 11)} m', 11, MUTED)
    out += line(3, y + S + 44, (S + gap) * 1 + S - 3, y + S + 44, '#2f8a57', 3) + T((S + gap + S) / 2, y + S + 60, '맨눈', 11, GREEN, weight=700)
    out += line((S + gap) * 2 + 3, y + S + 44, (S + gap) * 2 + S - 3, y + S + 44, BLUE, 3) + T((S + gap) * 2 + S / 2, y + S + 60, '광학 현미경', 11, BLUE, weight=700)
    out += line((S + gap) * 3 + 3, y + S + 44, 677, y + S + 44, PURPLE, 3) + T((S + gap) * 3.5 + S / 2, y + S + 60, '전자 현미경', 11, PURPLE, weight=700)
    return svg(680, 178, out)


def fig_lighttime():
    b = ''
    data = [('태양', sun(0, 0, 13), '1.5억 km', '약 8분 20초 전'), ('이웃 별(프록시마)', stars(-30, -30, 60, 60, 16, 4) + circle(0, 0, 7, '#ff9d7a', '#ffd3c2', 1.4), '4.2광년', '약 4.2년 전'),
            ('안드로메다은하', stars(-30, -30, 60, 60, 10, 8) + group(galaxy(0, 0, 25, 11), 0, 0, 1, 0).replace('<g transform="translate(0.0 0.0)">', '<g transform="rotate(-28) scale(1 0.42)">'), '250만 광년', '약 250만 년 전')]
    for i, (name, body, d, t) in enumerate(data):
        x = 3 + 229 * i
        b += rect(x, 2, 216, 76, '#fff', '#c9d2e3', 8, 1.3) + ring(x + 41, 40, 30, body, NAVY)
        b += T(x + 82, 25, name, 12.5, INK, 'start', 700) + T(x + 82, 44, f'거리 {d}', 11.5, MUTED, 'start')
        b += T(x + 82, 64, f'<tspan fill="{RED}" font-weight="700">{t}</tspan>의 모습', 11.5, INK, 'start')
    return svg(680, 80, b)


def _beam():
    return rect(-19, -8, 6, 16, '#8a94a6', INK, 1, 1) + arrow(-11, 0, 18, 0, '#f0a92e', 3, 9) + T(3, -8, '10 m', 9, MUTED)


def fig_time():
    tops = [(-16, '원자 속 전자', f'약 {p10(-16, 10.5)}초', '#f3f6fd', atom_icon(0, 0, 18, PURPLE)),
            (-7.5, '빛이 10 m를 간다', f'약 {p10(-8, 10.5, "3")}초', '#fffaf0', _beam()),
            (0, '심장이 한 번 뛴다', '약 1초', '#fdf3f2', heart(0, 0, 14)),
            (7.5, '1년', f'약 {p10(7, 10.5, "3")}초', NAVY, orbit_earth(24)),
            (12.98, '인류의 역사', f'약 {p10(13, 10.5)}초', '#f7f1e6', person(-9, 17, 26, '#9a7b52') + person(6, 18, 33, '#5b4630')),
            (17.64, '우주의 나이', f'약 {p10(17, 10.5, "4")}초', '#141a3c', many_galaxies(24, 9))]
    bottoms = [(-14, '분자의 진동', f'약 {p10(-14, 10.5)}초', '#f3f6fd', model('H2O', 0, 1, 17)),
               (-3, '카메라 플래시', f'약 {p10(-3, 10.5)}초', '#30394f', bolt(0, 0, 1.0)),
               (4.94, '하루', f'약 {p10(4, 10.5, "9")}초', NAVY, night_day(24)),
               (9.4, '사람의 일생', f'약 {p10(9, 10.5, "3")}초', '#f3f6fd', person(-10, 15, 17, BLUE) + person(6, 17, 32, BLUE)),
               (17.16, '지구의 나이', f'약 {p10(17, 10.5, "1.5")}초', NAVY, earth(0, 0, 17))]
    return _scale(-18, 18, 3, [(-18, 18, TIM, TIM_TX, '한 칸 오른쪽으로 갈 때마다 시간이 10배로 길어진다')], tops, bottoms, '초')


# ── 우주 달력 ─────────────────────────────────────────────
def fig_calendar():
    """비유 상자 안에 넣는 그림(폭 636)"""
    W, b = 636, ''
    x0, w = 6, 52
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    for m in range(12):
        c = mix('#2b3772', '#fbe3c3', m / 11)
        b += rect(x0 + w * m, 44, w, 25, c, '#ffffff', 0, 1.2) + T(x0 + w * m + w / 2, 61, f'{m + 1}월', 11.5, '#ffffff' if m < 6 else INK, weight=700)
    X = lambda month, day: x0 + w * (month - 1) + w * (day - 1) / days[month - 1]
    for (mo, d), s1, s2, an, dx in (((1, 1), '1월 1일 0시', '우주의 시작(138억 년 전)', 'start', 0), ((9, 1), '9월 1일', '지구의 탄생(46억 년 전)', 'middle', -20),
                                    ((12, 30), '12월 30일', '공룡의 멸종(6600만 년 전)', 'end', 7)):
        x = X(mo, d) + (1 if mo == 1 else 0)
        b += line(x, 44, x, 33, RED, 1.6) + circle(x, 44, 3, RED, '#fff', 1)
        b += T(x + dx, 12, s1, 11.5, RED, an, 700) + T(x + dx, 27, s2, 11, INK, an)
    # 마지막 하루를 늘려 본다
    xa, xz, ya, xl = X(12, 31), x0 + 12 * w, 94, 100
    b += poly([(xa, 69), (xz, 69), (xz, ya), (xl, ya)], '#fbead3') + line(xa, 69, xl, ya, '#e8b57f', 1, '3 3')
    b += T(48, ya + 10, '12월 31일', 11.5, INK, 'middle', 700) + T(48, ya + 25, '마지막 하루', 11, MUTED)
    b += rect(xl, ya, xz - xl, 23, '#fbe3c3', '#e8b57f', 0, 1.1)
    H = lambda h: xl + (xz - xl) * h / 24
    for h in (0, 6, 12, 18):
        b += line(H(h), ya, H(h), ya + 5, INK, 1) + T(H(h) + (4 if h == 0 else 0), ya + 17, f'{h}시', 10.5, INK, 'start' if h == 0 else 'middle')
    x = H(23.81)
    b += rect(f'{x:.1f}', ya, f'{xz - x:.1f}', 23, RED, 'none', 0, 0) + line(x, ya + 23, x, ya + 31, RED, 1.6)
    b += T(xz, ya + 44, f'<tspan fill="{RED}" font-weight="700">밤 11시 48분</tspan> 현생 인류 등장(30만 년 전)', 11, INK, 'end')
    b += T(xl, ya + 44, '사람의 일생 80년은 약 0.2초', 11, INK, 'start')
    return svg(W, 142, b)


# ── 4절: 시계와 거리 재기 ─────────────────────────────────
def fig_clocks():
    b = ''
    cw = 158
    names = [('해시계', '해의 움직임(그림자)', '하루에 1번', '몇 분'), ('진자시계', '진자의 흔들림', '1초에 1번 안팎', '몇 초'),
             ('수정시계', '수정(석영)의 떨림', '1초에 32768번', '1초 이하'), ('세슘 원자시계', '세슘 원자의 전자기파', '1초에 9192631770번', '10억분의 1초 이하')]
    for i, (n, what, cnt, err) in enumerate(names):
        x = 3 + (cw + 14) * i
        c = x + cw / 2
        b += rect(x, 2, cw, 196, '#fff', '#c9d2e3', 8, 1.3)
        if i == 0:
            b += ellipse(c, 62, 44, 17, '#e9dfcc', '#a08a64', 1.4)
            for k in range(7):
                a = math.radians(200 + 23.3 * k)
                b += line(c + 34 * math.cos(a), 62 + 13 * math.sin(a), c + 40 * math.cos(a), 62 + 15.4 * math.sin(a), '#8a7550', 1)
            b += poly([(c, 62), (c - 26, 55), (c - 1, 58)], '#8c8674') + line(c, 62, c + 5, 24, INK, 3) + sun(c + 52, 20, 7)
        elif i == 1:
            b += rect(c - 21, 14, 42, 70, '#e7cda5', '#8a6a3c', 3, 1.5) + clock(c, 32, 13, 10, 10) + rect(c - 13, 50, 26, 30, '#fbf4e6', '#8a6a3c', 1, 1)
            b += line(c, 50, c - 7, 70, INK, 1.4) + circle(c - 7.6, 71.5, 4.4, '#e0b13c', '#8a6a3c', 1) + line(c, 50, c + 7, 70, '#c9b48c', 1.2, '2 2')
        elif i == 2:
            b += rect(c - 9, 8, 18, 18, '#5b6578', INK, 2, 1) + rect(c - 9, 68, 18, 18, '#5b6578', INK, 2, 1) + clock(c, 47, 24, 10, 10)
        else:
            b += rect(c - 47, 24, 94, 46, '#e9eef8', INK, 4, 1.3) + ''.join(circle(c - 33 + 11 * k + (k % 2) * 2, 40 + 11 * (k % 3), 4.2, '#c9a7e8', '#6a3fa6', 1) for k in range(5))
            b += rect(c + 20, 34, 21, 26, '#d5e2fb', BLUE, 2, 1)
            d = f'M{c - 72},47' + ''.join(f' q2.2,{-9 if k % 2 == 0 else 9} 4.4,0' for k in range(6))
            b += path(d, 'none', ORANGE, 1.7) + T(c + 30.5, 51, 'Cs', 11, BLUE, weight=700)
        b += T(c, 106, n, 13, INK, weight=700)
        b += T(c, 126, what, 11, TIM_TX, weight=700) + T(c, 144, cnt, 11, INK)
        b += line(x + 12, 154, x + cw - 12, 154, '#dbe1ec', 1) + T(c, 171, '하루 동안 생기는 오차', 10.5, MUTED) + T(c, 188, err, 12, BLUE, weight=700)
        if i < 3:
            b += poly([(x + cw + 2.5, 94), (x + cw + 11.5, 100), (x + cw + 2.5, 106)], GRAY)
    return svg(680, 200, b)


def _card(x, y, w, h, bg, body, ln='#c9d2e3'):
    """둥근 모서리 카드 안에 그림을 오려 넣는다."""
    cid = _gid('cd')
    return (f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{rect(x, y, w, h, bg, "none", 0, 0)}{body}</g>' + rect(x, y, w, h, 'none', ln, 8, 1.3))


def fig_ranging():
    out, cw, ch_ = '', 216, 186
    # (가) 레이저로 달까지
    b = stars(12, 30, 196, 100, 22, 2) + earth(22, 180, 44) + moon(188, 52, 17)
    b += arrow(58, 134, 171, 62, '#ff8a80', 2.4, 9) + arrow(178, 72, 67, 143, '#ffd0a8', 2.4, 9)
    b += T(94, 86, '레이저', 11, '#ffb3ab', 'middle', 700) + T(154, 116, '반사된 빛', 11, '#ffd0a8', 'middle', 700)
    b += T(144, 150, '왕복 시간 약 2.6초', 11.5, '#ffffff', 'middle', 700) + T(143, 171, '거리 = 빛의 속력 × 시간 ÷ 2', 10.5, '#dfe7fb')
    out += _card(3, 2, cw, ch_, NAVY, b + T(3 + cw / 2, 21, '(가) 레이저로 달까지', 12, '#ffffff', weight=700))
    # (나) GPS
    ox = 232
    b = path(f'M{ox - 4},178 Q{ox + 108},142 {ox + 220},178 V200 H{ox - 4}Z', '#cfe3c4', '#93a873', 1.1)
    px, py = ox + 108, 143
    for sx, sy, rot in ((ox + 34, 66, -30), (ox + 84, 45, -10), (ox + 138, 48, 12), (ox + 184, 72, 30)):
        b += line(sx, sy + 7, px, py - 16, BLUE, 1.3, '4 3') + satellite(sx, sy, 0.72, rot)
    b += phone(px, py, 15, 27) + T(ox + 48, 124, '위성까지의', 10.5, INK) + T(ox + 48, 138, '거리를 구한다', 10.5, INK)
    b += T(ox + 167, 124, '전파가 오는 데', 10.5, INK) + T(ox + 167, 138, '걸린 시간 이용', 10.5, INK)
    out += _card(ox, 2, cw, ch_, '#eaf2fc', b + T(ox + cw / 2, 21, '(나) 전파로 내 위치까지(GPS)', 12, INK, weight=700))
    # (다) 시차
    ox = 461
    cx, sy = ox + 108, 158
    b = stars(ox + 36, 32, 142, 10, 15, 6)
    b += ellipse(cx, sy, 62, 13, 'none', '#8aa0d8', 1.2, 0, '3 2') + sun(cx, sy, 7, False)
    ex = (cx - 62, cx + 62)
    b += line(ex[0], sy, cx + 26, 42, '#9fd0ff', 1.2) + line(ex[1], sy, cx - 26, 42, '#9fd0ff', 1.2) + line(cx, sy - 8, cx, 82, '#dfe7fb', 1, '2 3')
    nyy = sy - (sy - 42) * 62 / 88
    b += circle(cx, nyy, 5, '#ffd25e', '#fff3c9', 1)
    for e in ex:
        b += earth(e, sy, 6)
    b += T(cx + 12, nyy + 4, '가까운 별', 10.5, '#ffffff', 'start') + T(ox + 22, 42, '먼 별', 10.5, '#dfe7fb')
    b += T(ex[0], sy + 20, '1월의 지구', 10.5, '#dfe7fb') + T(ex[1], sy + 20, '7월의 지구', 10.5, '#dfe7fb')
    b += T(ox + 42, 92, '별이 보이는', 10.5, '#9fd0ff') + T(ox + 40, 106, '방향이', 10.5, '#9fd0ff') + T(ox + 38, 120, '달라진다', 10.5, '#9fd0ff')
    out += _card(ox, 2, cw, ch_, NAVY, b + T(ox + cw / 2, 21, '(다) 시차로 별까지', 12, '#ffffff', weight=700))
    return svg(680, 190, out)


# ── 예제·마무리 문제 ──────────────────────────────────────
def fig_q_axis():
    """마무리 1: 공간 규모 축 위의 A~D"""
    X = lambda v: 24 + (v + 12) / 36 * 262
    b = line(14, 62, 296, 62, INK, 1.5)
    for e in range(-12, 25):
        b += line(X(e), 62, X(e), 62 + (6 if e % 5 == 0 else 3), INK, 1)
        if e % 10 == 0:
            b += T(X(e), 82, p10(e, 11), 11)
    for e, s, body, bg in ((-10, 'A', atom_icon(0, 0, 13, '#5b6578'), '#fff'), (-5, 'B', circle(0, 0, 12, '#e5e8ef', INK, 1.2) + circle(0, 0, 5, '#c3c9d6', 'none', 0), '#fff'),
                           (7, 'C', earth(0, 0, 13), '#fff'), (21, 'D', galaxy(0, 0, 15), NAVY)):
        b += line(X(e), 62, X(e), 45, INK, 1.1) + ring(X(e), 29, 16, body, bg, INK, 1.1) + T(X(e), 9, s, 12, INK, weight=700)
    b += T(292, 100, '크기(m)', 11, INK, 'end')
    b += T(X(-10), 118, 'A: 수소 원자', 10.5, INK, 'middle') + T(X(-1.4), 118, 'B: 적혈구', 10.5) + T(X(7), 118, 'C: 지구', 10.5) + T(X(17), 118, 'D: 우리은하', 10.5)
    return svg(310, 124, b)


def fig_q_laser():
    """마무리: 레이저 거리 측정기"""
    b = floor(4, 246, 96) + rect(222, 18, 16, 78, '#d9dee8', INK, 1, 1.3) + T(230, 12, '벽', 11.5, INK, weight=700)
    b += rect(14, 54, 38, 22, '#e6e9f0', INK, 4, 1.3) + rect(20, 59, 16, 10, '#fff', INK, 1, 1) + line(26, 76, 20, 96, INK, 2) + line(40, 76, 46, 96, INK, 2)
    b += arrow(54, 60, 220, 60, INK, 1.8, 8) + arrow(220, 70, 54, 70, INK, 1.8, 8)
    b += T(137, 52, '레이저 빛', 11.5) + T(137, 86, '반사된 빛', 11.5) + dim(54, 222, 122, I('L'), INK, False, 12)
    b += T(33, 46, '거리 측정기', 11, INK)
    return svg(250, 130, b)
