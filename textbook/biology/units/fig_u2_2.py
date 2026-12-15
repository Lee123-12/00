"""Ⅱ-2 시냅스 전달과 약물: 그림

색 약속(Ⅱ-1에 이어서): 뉴런 NEU 연보라(테두리 보라), Na+ = 주홍 동그라미, 신경 자극의 방향 = 보라 화살표.
신경 전달 물질 NT = 초록 점, 시냅스 소포 = 흰 바탕에 보라 테, 수용체 REC = 청록 단백질(위쪽에 오목한 결합 자리),
재흡수 단백질 TR = 회청, 분해 효소 ENZ = 갈색 '팩맨' 모양, 약물 DRUG = 자홍 마름모.
물질의 이동(재흡수, 용액의 흐름) = 파랑 화살표, 촉진 = 초록 글자, 억제 = 빨강 글자·×(책 전체 약속).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_2 import _lw
from units.fig_u1_6 import _bolt
from units.fig_u2_1 import NEU, NEU_NUC, NA, _ion, _tube, _neuron_body

NT = ('#7fd09b', '#23804a')                # 신경 전달 물질
REC = ('#cdeef0', '#1f7f8c')               # 수용체
TR = ('#dde6f4', '#4a6fa5')                # 재흡수 단백질
ENZ = ('#f6d9bd', '#a65a1f')               # 분해 효소
DRUG = ('#f9cfe1', '#c2185b')              # 약물
VES = ('#fdfbff', PURPLE)                  # 시냅스 소포
CLEFT = '#f3f7fb'                          # 시냅스 틈(세포 밖)
HEART = ('#f4bfb5', '#b5544a')             # 심장
WATER = '#dcecf7'                          # 생리 식염수
NAt = chs('Na+')


# ── 공용 도구 ─────────────────────────────────────────────
def _nt(x, y, r=2.6):
    """신경 전달 물질 한 알갱이"""
    return circle(x, y, r, NT[1], '#fff', 0.5)


def _drug(x, y, s=3.8):
    """약물 한 알갱이 (자홍 마름모)"""
    return poly([(x, y - s), (x + s, y), (x, y + s), (x - s, y)], DRUG[1], '#fff', 0.6)


def _vesicle(x, y, r=10, k=4):
    """신경 전달 물질이 든 시냅스 소포"""
    b = circle(x, y, r, VES[0], VES[1], 1.1)
    for dx, dy in ((-0.36, -0.3), (0.34, -0.34), (-0.3, 0.36), (0.35, 0.3), (0.0, 0.0))[:k]:
        b += _nt(x + dx * r, y + dy * r, max(1.7, r * 0.22))
    return b


def _terminal(xl, xr, y0, yb, rr=34, fill=NEU[0]):
    """위에서 내려와 아래가 둥근 축삭 돌기 말단 (위쪽은 열린 채로 축삭 돌기에 이어진다)"""
    u = (f'M{xl},{y0} L{xl},{yb - rr} Q{xl},{yb} {xl + rr},{yb} L{xr - rr},{yb} '
         f'Q{xr},{yb} {xr},{yb - rr} L{xr},{y0}')
    return path(u + ' Z', fill, 'none', 0) + path(u, 'none', PURPLE, 2.0)


def _fusing(x, yb, r=10, k=3):
    """세포막(yb)과 융합하여 아래로 열린 시냅스 소포. 안의 신경 전달 물질이 시냅스 틈으로 나간다."""
    b = rect(f'{x - r + 0.8:.1f}', yb - 1.8, f'{2 * r - 1.6:.1f}', 3.6, CLEFT, 'none', 0, 0)
    b += path(f'M{x - r - 5:.1f},{yb} Q{x - r:.1f},{yb} {x - r:.1f},{yb - r * 0.7:.1f} '
              f'A{r},{r} 0 1 1 {x + r:.1f},{yb - r * 0.7:.1f} Q{x + r:.1f},{yb} {x + r + 5:.1f},{yb}',
              CLEFT, PURPLE, 1.6)
    for dx, dy in ((-0.3, -0.9), (0.32, -1.0), (0.0, -0.45))[:k]:
        b += _nt(x + dx * r, yb + dy * r, 2.3)
    return b


def _post(x0, x1, y, y1):
    """시냅스 후 뉴런의 한 부분 (위 가장자리 = 세포막)"""
    return rect(x0, y, x1 - x0, y1 - y, NEU[0], 'none', 0, 0) + line(x0, y, x1, y, PURPLE, 2.0)


def _receptor(cx, y, state='closed', h=15, bg=CLEFT):
    """수용체(이온 통로가 붙은 단백질). y = 시냅스 후 뉴런의 세포막.
    state: closed(닫힘), open(신경 전달 물질이 결합하여 열림), drug(약물이 결합하여 열림), blocked(약물이 막음)"""
    g = 6 if state in ('open', 'drug') else 0
    b = ''
    for sgn in (-1, 1):
        x = cx + sgn * (g / 2 + 5.5)
        b += rect(f'{x - 5.5:.1f}', y - 7, 11, h + 9, REC[0], REC[1], 4, 1.1)
    bx = cx - g / 2 - 5.5
    b += path(f'M{bx - 3.4:.1f},{y - 7} A3.4,3.4 0 0 0 {bx + 3.4:.1f},{y - 7}', bg, REC[1], 1.0)
    if state == 'open':
        b += _nt(bx, y - 7.6, 2.6)
    elif state in ('drug', 'blocked'):
        b += _drug(bx, y - 8.2, 3.6)
    return b


def _na_in(cx, y, h=15, L=22):
    """열린 통로로 들어오는 Na+ (주홍 동그라미와 화살표)"""
    return _ion(cx, y - 2, 'na', 3.0) + arrow(cx, y + 4, cx, y + h + L, NA[1], 1.4, 6)


def _enzyme(cx, cy, r=7.5, rot=0):
    """분해 효소 (입을 벌린 모양). rot = 입이 향하는 방향(도, 0 = 오른쪽)"""
    a = math.radians(34)
    d = (f'M0,0 L{r * math.cos(a):.2f},{-r * math.sin(a):.2f} '
         f'A{r},{r} 0 1 0 {r * math.cos(a):.2f},{r * math.sin(a):.2f} Z')
    return group(path(d, ENZ[0], ENZ[1], 1.1), cx, cy, 1, rot)


def _transporter(cx, y, h=15):
    """재흡수 단백질 (시냅스 전 뉴런의 세포막에 박힘)"""
    return rect(f'{cx - 7:.1f}', y - h / 2, 14, h, TR[0], TR[1], 5, 1.1)


def _num(x, y, n, r=7.5, color=PURPLE):
    """그림 속 단계 번호 ①②…"""
    return circle(x, y, r, '#fff', color, 1.2) + T(x, y + 3.6, str(n), 9.5, color, weight=700)


def _body(cx, cy, angles, L=40, r=22):
    """신경 세포체에서 여러 방향으로 뻗은 가지 돌기 (바깥선, 칠)"""
    outer, inner = '', ''
    for ang in angles:
        a = math.radians(ang)
        x1, y1 = cx + (r - 4) * math.cos(a), cy + (r - 4) * math.sin(a)
        x2, y2 = cx + L * math.cos(a), cy + L * math.sin(a)
        o, i = _tube(f'M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}', 4.2)
        outer, inner = outer + o, inner + i
        for da in (-30, 28):
            a2 = a + math.radians(da)
            x3, y3 = x2 + 14 * math.cos(a2), y2 + 14 * math.sin(a2)
            o, i = _tube(f'M{x2:.1f},{y2:.1f} L{x3:.1f},{y3:.1f}', 2.2, sw=1.0)
            outer, inner = outer + o, inner + i
    return outer, inner


def _pair():
    """시냅스로 이어진 두 뉴런의 전체 모습 (원래 크기 약 430×120, 시냅스 중심 = (292, 90))"""
    outer, inner = _neuron_body(60, 90)
    o, i = _tube('M78,90 L230,90', 7.0)
    outer, inner = outer + o, inner + i
    bx, by, br = 322, 90, 24
    knobs = []
    for ang in (146, 180, 214):
        a = math.radians(ang)
        kx, ky = bx + (br + 7.2) * math.cos(a), by + (br + 7.2) * math.sin(a)
        o, i = _tube(f'M230,90 Q{(230 + kx) / 2:.1f},{ky:.1f} {kx:.1f},{ky:.1f}', 3.0, sw=1.0)
        outer, inner = outer + o, inner + i
        knobs.append((kx, ky))
    o2, i2 = _body(bx, by, (290, 325, 35, 70), 40)
    o3, i3 = _tube(f'M{bx + 18},{by} L432,{by}', 6.0)
    b = outer + o2 + o3
    b += blob(60, 90, 23, 5, 0.08, 3, NEU[0], NEU[1], 1.3) + blob(bx, by, br, 5, 0.08, 5, NEU[0], NEU[1], 1.3)
    b += inner + i2 + i3
    for kx, ky in knobs:
        b += circle(kx, ky, 6.5, NEU[0], NEU[1], 1.2)
    b += ellipse(58, 89, 9.5, 8.5, NEU_NUC, PURPLE, 1.0) + ellipse(bx + 2, by, 9, 8, NEU_NUC, PURPLE, 1.0)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('시냅스의 구조', [['시냅스 전 뉴런', '시냅스 틈'], ['시냅스 후 뉴런', '수용체']]),
    ('시냅스 전달 과정', [['분비', '→', '수용체 결합', '→', '제거'], ['한 방향으로만 전달']]),
    ('약물과 시냅스 전달', [['분비', '수용체', '재흡수', '분해'], ['각성제', '진정제', '환각제']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', PURPLE, 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', NEU[0], PURPLE, 1.4)
        b += T(x + w / 2, 18, title, 12, PURPLE, weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [(_lw(s, 9.5) + (0 if s.startswith(('→', '=')) else 12)) for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                if s.startswith(('→', '=')):
                    b += T(cx + cw / 2, y + 15, s, 9.5, MUTED, weight=700)
                else:
                    b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, NEU[0], PURPLE, 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, PURPLE, 2, 8)
    b += T(650, 113, '다음 단원에서는 뉴런이 모여 이루는 사람의 신경계를 배운다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 시냅스의 구조 ─────────────────────────────────────────
def fig_synapse():
    """왼쪽: 두 뉴런의 전체 모습, 오른쪽: 시냅스를 크게 확대한 모습"""
    s, ox, oy = 0.55, 2, 50
    b = T(4, 14, '(가) 시냅스로 연결된 두 뉴런', 10.5, INK, 'start', 700)
    b += group(_pair(), ox, oy, s)
    zx, zy, zr = ox + 292 * s, oy + 90 * s, 17
    b += circle(zx, zy, zr, 'none', GRAY, 1.1, '3 2.5') + T(zx - 4, zy - zr - 6, '시냅스', 9.5, GRAY, weight=700)
    b += T(ox + 60 * s, oy + 160 * s, '시냅스 전 뉴런', 9.5, INK, weight=700) + T(ox + 340 * s, oy + 160 * s, '시냅스 후 뉴런', 9.5, INK, weight=700)
    b += arrow(ox + 110 * s, oy + 188 * s, ox + 420 * s, oy + 188 * s, PURPLE, 2.0, 8)
    b += T(ox + 265 * s, oy + 214 * s, '신호가 전달되는 방향', 9, PURPLE, weight=700)
    # 확대한 시냅스
    X0, X1, Y0, Y1 = 262, 522, 24, 198
    b += T(X0, 14, '(나) 시냅스를 확대한 모습', 10.5, INK, 'start', 700)
    b += rect(X0, Y0, X1 - X0, Y1 - Y0, CLEFT, '#c9d1dc', 6, 1.0)
    yb, yp = 112, 132
    b += _terminal(300, 484, Y0 + 1, yb, 38)
    b += _post(X0 + 1, X1 - 1, yp, Y1 - 1)
    for x, y in ((330, 48), (362, 40), (396, 50), (430, 42), (460, 54), (344, 76), (378, 82), (446, 82)):
        b += _vesicle(x, y, 10.5)
    b += _fusing(412, yb, 10.5)
    for x, y in ((398, 121), (412, 124), (426, 119), (440, 125), (386, 126)):
        b += _nt(x, y, 2.4)
    for x, st in ((300, 'closed'), (352, 'closed'), (404, 'open'), (456, 'open')):
        b += _receptor(x, yp, st)
        if st == 'open':
            b += _na_in(x, yp + 12, 0, 18)
    b += T(474, yp + 34, NAt, 9, NA[1], 'start', 700)
    # 이름표 (오른쪽)
    lx = 532
    b += callout(470, 56, lx, 42, '시냅스 전 뉴런', 10, INK, 'start', weight=700) + T(lx + 3, 55, '(축삭 돌기 말단)', 8.5, MUTED, 'start')
    b += callout(460 + 7, 54 + 7, lx, 74, '시냅스 소포', 10, INK, 'start')
    b += callout(442, 82, lx, 94, '신경 전달 물질', 10, INK, 'start')
    b += callout(478, 122, lx, 120, '시냅스 틈', 10, INK, 'start')
    b += callout(462, yp - 4, lx, 142, '수용체', 10, INK, 'start')
    b += callout(500, 176, lx, 172, '시냅스 후 뉴런', 10, INK, 'start', weight=700) + T(lx + 3, 185, '(가지 돌기, 신경 세포체)', 8.5, MUTED, 'start')
    return svg(650, 200, b)



# ── 뢰비의 실험 ───────────────────────────────────────────
def _heart(cx, cy, s=1.0):
    """심장 (모식도)"""
    d = ('M0,13 C-5,8 -17,1 -17,-6 C-17,-13 -11,-17 -6,-17 C-2.5,-17 0,-14 0,-11.5 '
         'C0,-14 2.5,-17 6,-17 C11,-17 17,-13 17,-6 C17,1 5,8 0,13 Z')
    b = path(d, HEART[0], HEART[1], 1.3)
    b += path('M-7,-15 L-8,-23 M6,-15 L7,-22', 'none', HEART[1], 2.4)
    b += path('M-6,-6 Q-2,2 4,4', 'none', mix(HEART[1], '#ffffff', 0.4), 1.0)
    return group(b, cx, cy, s)


def _beaker(x, y, w, h, level=0.74):
    """비커와 생리 식염수"""
    b = rect(x + 1.5, y + h * (1 - level), w - 3, h * level - 1.5, WATER, 'none', 5, 0)
    b += path(f'M{x - 5},{y} L{x},{y + 4} L{x},{y + h - 7} Q{x},{y + h} {x + 7},{y + h} L{x + w - 7},{y + h} '
              f'Q{x + w},{y + h} {x + w},{y + h - 7} L{x + w},{y + 4} L{x + w + 5},{y}', 'none', '#7a8aa0', 1.6)
    return b


def _loewi_setup(x0=0, y0=0, labels=True):
    """신경이 붙은 심장 A와 신경을 떼어 낸 심장 B. 비커 ㉠의 용액이 비커 ㉡으로 흐른다."""
    b = _beaker(x0 + 22, y0 + 54, 100, 86) + _beaker(x0 + 186, y0 + 54, 100, 86)
    b += rect(x0 + 121, y0 + 117, 66, 14, WATER, 'none', 0, 0)
    b += line(x0 + 122, y0 + 117, x0 + 186, y0 + 117, '#7a8aa0', 1.3) + line(x0 + 122, y0 + 131, x0 + 186, y0 + 131, '#7a8aa0', 1.3)
    b += arrow(x0 + 130, y0 + 124, x0 + 178, y0 + 124, BLUE, 1.8, 7)
    b += _heart(x0 + 72, y0 + 106, 1.3) + _heart(x0 + 236, y0 + 106, 1.3)
    b += path(f'M{x0 + 78},{y0 + 80} C{x0 + 84},{y0 + 56} {x0 + 96},{y0 + 36} {x0 + 112},{y0 + 22}', 'none', PURPLE, 2.0)
    b += _bolt(x0 + 116, y0 + 2, 0.55) + T(x0 + 128, y0 + 16, '자극', 9.5, ORANGE, 'start', 700)
    b += T(x0 + 70, y0 + 40, '신경', 9.5, PURPLE, 'end', 700)
    b += T(x0 + 18, y0 + 68, '㉠', 10, INK, 'end') + T(x0 + 296, y0 + 68, '㉡', 10, INK, 'start')
    if labels:
        b += T(x0 + 154, y0 + 147, '용액의 흐름', 8.5, BLUE, weight=700)
        b += T(x0 + 72, y0 + 157, '심장 A', 10, INK, weight=700) + T(x0 + 72, y0 + 170, '(신경이 붙어 있음)', 8.5, MUTED)
        b += T(x0 + 236, y0 + 157, '심장 B', 10, INK, weight=700) + T(x0 + 236, y0 + 170, '(신경을 떼어 냄)', 8.5, MUTED)
    else:
        b += T(x0 + 154, y0 + 110, '용액의 흐름', 8.5, BLUE, weight=700)
        b += T(x0 + 36, y0 + 132, 'A', 11, INK, weight=700) + T(x0 + 272, y0 + 132, 'B', 11, INK, weight=700)
    return b


def _beats(x0, x1, base, change, p0=17, a0=20, p1=31, a1=11, start=6):
    """심장 수축 기록: change 앞은 빠르고 강하게, 뒤는 느리고 약하게 뛴다."""
    xs, x = [], x0 + start
    while x < x1 - 4:
        slow = x >= change
        xs.append((x, a1 if slow else a0))
        x += p1 if slow else p0
    pts, x = [], x0
    while x <= x1:
        y = base - sum(a * math.exp(-((x - c) / 3.0) ** 2) for c, a in xs)
        pts.append(f'{x:.1f},{y:.1f}')
        x += 0.6
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{HEART[1]}" stroke-width="1.6" stroke-linejoin="round"/>'


def fig_loewi():
    b = T(4, 14, '(가) 실험 장치', 10.5, INK, 'start', 700)
    b += _loewi_setup(0, 24)
    X0, X1, ya, yb, xs, xd = 380, 640, 84, 148, 452, 512
    b += T(332, 14, '(나) 두 심장의 수축 기록', 10.5, INK, 'start', 700)
    b += rect(xd - 9, yb - 34, X1 - xd + 9, 42, '#fdebd5', 'none', 3, 0) + T((xd + X1) / 2, yb - 38, '구간<tspan dx="-1">Ⅰ</tspan>', 9.5, ORANGE, weight=700)
    b += line(xs, ya - 26, xs, 176, GRAY, 0.9, '3 3')
    b += _beats(X0, X1, ya, xs) + _beats(X0, X1, yb, xd)
    b += T(X0 - 8, ya + 4, '심장 A', 10, INK, 'end', 700) + T(X0 - 8, yb + 4, '심장 B', 10, INK, 'end', 700)
    b += arrow(xs, ya - 50, xs, ya - 28, ORANGE, 1.8, 7) + T(xs, ya - 54, 'A의 신경 자극', 9, ORANGE, weight=700)
    b += arrow(X0, 176, X1 + 4, 176, INK, 1.2, 7) + T(X1 + 4, 190, '시간', 9, MUTED, 'end')
    b += T(X0, 190, '봉우리 하나 = 심장 박동 1번, 봉우리 높이 = 수축력', 8.5, MUTED, 'start')
    return svg(650, 196, b)


# ── 시냅스 전달 과정 ──────────────────────────────────────
def _steps_text(x, y, n, lines, size=9.5, color=INK):
    """그림 옆의 단계 설명: 번호 동그라미 + 여러 줄"""
    b = _num(x + 7.5, y - 3.5, n)
    for k, s in enumerate(lines):
        b += T(x + 20, y + k * 13, s, size, color, 'start')
    return b


def fig_transmit():
    xl, xr, yb, yp, Y1 = 214, 436, 118, 142, 246
    b = rect(190, 0, 270, yp, CLEFT, 'none', 0, 0)
    b += _terminal(xl, xr, 0, yb, 36)
    b += _post(190, 460, yp, Y1)
    for x, y in ((250, 40), (286, 28), (366, 28), (402, 42), (262, 72), (300, 66), (372, 66), (408, 80)):
        b += _vesicle(x, y, 10.5)
    b += arrow(325, 2, 325, 44, PURPLE, 2.6, 10)
    b += _vesicle(280, 101, 10.5)
    b += _fusing(341, yb, 10.5)
    for x, y in ((330, 126), (344, 131), (356, 125), (368, 133), (318, 132)):
        b += _nt(x, y, 2.4)
    b += _receptor(282, yp, 'closed') + _receptor(322, yp, 'open') + _receptor(362, yp, 'open')
    b += _na_in(322, yp + 12, 0, 18) + _na_in(362, yp + 12, 0, 18)
    b += T(380, yp + 32, NAt, 9, NA[1], 'start', 700)
    # 제거: 분해(왼쪽), 재흡수(오른쪽)
    b += _enzyme(234, 132, 7.5, 0) + circle(246, 129, 1.6, NT[1], 'none', 0) + circle(248.5, 134, 1.6, NT[1], 'none', 0)
    b += _transporter(392, yb) + arrow(392, yp - 3, 392, yb - 18, BLUE, 1.6, 6) + _nt(392, yp - 8, 2.4)
    b += T(222, yp + 22, '분해 효소', 8.5, ENZ[1], 'middle', 700)
    # 시냅스 후 뉴런의 반응
    b += arrow(300, 222, 444, 222, PURPLE, 2.2, 8) + T(372, 212, '탈분극 → 활동 전위', 9.5, PURPLE, weight=700)
    b += T(198, Y1 - 6, '시냅스 후 뉴런', 9, MUTED, 'start', 700) + T(xl + 8, 14, '시냅스 전 뉴런', 9, MUTED, 'start', 700)
    # 그림 속 번호
    b += _num(343, 16, 1) + _num(258, 100, 2) + _num(341, 86, 3) + _num(342, 174, 4) + _num(202, 124, 5) + _num(414, 100, 5)
    # 옆 설명
    b += _steps_text(2, 26, 1, ['신경 자극이 축삭 돌기', '말단에 도착한다.'])
    b += _steps_text(2, 92, 2, ['시냅스 소포가 축삭 돌기', '말단의 세포막과 융합한다.'])
    b += _steps_text(2, 170, 5, ['분해: 분해 효소가 신경', '전달 물질을 분해한다.'])
    b += _steps_text(470, 26, 3, ['신경 전달 물질이 시냅스', '틈으로 분비되어 확산한다.'])
    b += _steps_text(470, 92, 4, ['수용체에 결합하면 이온', f'통로가 열려 {NAt}이 들어온다.', '→ 탈분극(역치 이상이면', '활동 전위가 생긴다)'])
    b += _steps_text(470, 170, 5, ['재흡수: 시냅스 전 뉴런으로', '다시 흡수된다.'])
    return svg(650, 248, b)


# ── 시냅스 전달의 방향 ────────────────────────────────────
def _chain(y, names=('A', 'B', 'C'), x0=44, gap=214, end=640, points=('P', 'Q', 'R'), soma=12):
    """시냅스로 차례로 이어진 뉴런들 (가로로 놓임). 돌려주는 값: (그림, 신경 세포체 x 목록, 지점 x 목록)"""
    outer, inner, knobs = '', '', []
    xs = [x0 + k * gap for k in range(len(names))]
    for k, sx in enumerate(xs):
        for ang in (156, 180, 204):
            a = math.radians(ang)
            o, i = _tube(f'M{sx + (soma - 3) * math.cos(a):.1f},{y + (soma - 3) * math.sin(a):.1f} '
                         f'L{sx + (soma + 13) * math.cos(a):.1f},{y + (soma + 13) * math.sin(a):.1f}', 2.4, sw=1.0)
            outer, inner = outer + o, inner + i
        last = k == len(xs) - 1
        ax = end if last else sx + gap - soma - 22
        o, i = _tube(f'M{sx + soma - 2},{y} L{ax},{y}', 4.6)
        outer, inner = outer + o, inner + i
        if not last:
            knobs.append(sx + gap - soma - 6.5)
    b = outer
    for sx in xs:
        b += circle(sx, y, soma, NEU[0], NEU[1], 1.3)
    b += inner
    for sx in xs:
        b += circle(sx, y, soma - 1.3, NEU[0], 'none', 0) + circle(sx, y, 4.2, NEU_NUC, 'none', 0)
    for kx in knobs:
        b += circle(kx, y, 5.6, NEU[0], NEU[1], 1.2)
    pts = [sx + 92 for sx in xs]
    for px, nm in zip(pts, points):
        b += line(px, y - 7, px, y + 7, INK, 1.3) + T(px, y + 19, nm, 10, INK, weight=700)
    for sx, nm in zip(xs, names):
        b += T(sx, y + 27, nm, 10.5, INK, weight=700)
    return b, xs, pts


def _blocked(x, y, s=5):
    """신호가 전달되지 않음 (빨간 ×)"""
    return line(x - s, y - s, x + s, y + s, RED, 2.2) + line(x - s, y + s, x + s, y - s, RED, 2.2)


def fig_direction():
    b = ''
    for row, (title, k) in enumerate((('(가) 뉴런 A의 지점 P를 자극할 때', 0), ('(나) 뉴런 B의 지점 Q를 자극할 때', 1))):
        y = 60 + row * 90
        b += T(4, y - 44, title, 10.5, INK, 'start', 700)
        g, xs, pts = _chain(y)
        b += g
        px = pts[k]
        b += _bolt(px - 2, y - 41, 0.4) + T(px + 8, y - 29, '자극', 9, ORANGE, 'start', 700)
        ay = y - 17
        b += arrow(px - 7, ay, xs[k] + 2, ay, PURPLE, 1.8, 7) + arrow(px + 7, ay, 636, ay, PURPLE, 1.8, 7)
        if k == 1:
            b += _blocked(xs[1] - 25, ay, 4.5) + T(xs[1] - 25, ay - 10, '전달 안 됨', 8.5, RED, weight=700)
        for j, sx in enumerate(xs):
            ok = j >= k
            b += T(sx + 18, y + 27, f'활동 전위 {"생김" if ok else "안 생김"}', 8.5, INK if ok else RED, 'start', 400 if ok else 700)
    return svg(650, 184, b)


# ── 약물이 작용하는 곳 ────────────────────────────────────
DRUG_ITEMS = [
    (1, '분비를 막는다', ['신경 전달 물질이 분비되지 못한다.'], '보툴리눔 독소', '억제'),
    (2, '수용체에 결합한다', ['신경 전달 물질처럼 수용체를 자극한다.'], '니코틴, 모르핀', '촉진'),
    (2, '수용체를 막는다', ['신경 전달 물질이 결합하지 못한다.'], '쿠라레', '억제'),
    (3, '재흡수를 막는다', ['신경 전달 물질이 시냅스 틈에 오래 남는다.'], '플루옥세틴, 코카인', '촉진'),
    (4, '분해를 막는다', ['신경 전달 물질이 오래 남아 작용한다.'], '일부 치매 치료제', '촉진'),
]


def fig_drugs():
    xl, xr, yb, yp, X0, X1, Y1 = 58, 292, 116, 140, 8, 332, 226
    b = rect(X0, 0, X1 - X0, yp, CLEFT, 'none', 0, 0)
    b += _terminal(xl, xr, 0, yb, 36)
    b += _post(X0, X1, yp, Y1)
    for x, y in ((92, 34), (128, 26), (166, 36), (204, 26), (242, 36), (270, 60), (112, 66), (218, 68)):
        b += _vesicle(x, y, 10)
    # ① 분비 억제: 세포막 가까이 온 소포에 약물이 붙어 융합하지 못한다
    b += _vesicle(150, 101, 10) + _drug(163, 95, 3.6) + _blocked(150, yb + 8, 3.6)
    # ② 수용체: 약물이 결합하여 열림(왼쪽), 약물이 막음(오른쪽)
    b += _receptor(126, yp, 'drug') + _na_in(126, yp + 12, 0, 16) + _receptor(176, yp, 'blocked')
    b += _receptor(220, yp, 'open') + _na_in(220, yp + 12, 0, 16)
    for x, y in ((206, 124), (232, 128), (190, 130)):
        b += _nt(x, y, 2.3)
    # ③ 재흡수 억제
    b += _transporter(250, yb) + _drug(250, yb + 12, 3.6)
    # ④ 분해 억제
    b += _enzyme(88, 132, 7.5, 0) + _drug(97, 132, 3.4)
    b += T(80, 160, '분해 효소', 8.5, ENZ[1], 'middle', 700)
    b += T(X0 + 6, Y1 - 6, '시냅스 후 뉴런', 9, MUTED, 'start', 700) + T(xl + 8, 14, '시냅스 전 뉴런', 9, MUTED, 'start', 700)
    b += _num(136, 106, 1) + _num(151, 178, 2) + _num(272, 104, 3) + _num(36, 128, 4)
    # 범례와 설명
    x = 346
    b += _drug(x + 5, 10, 4) + T(x + 14, 14, '약물', 9.5, INK, 'start') + _nt(x + 58, 10, 3) + T(x + 66, 14, '신경 전달 물질', 9.5, INK, 'start')
    y = 44
    for n, head, lines, ex, eff in DRUG_ITEMS:
        c = GREEN if eff == '촉진' else RED
        b += _num(x + 7.5, y - 3.5, n)
        b += T(x + 20, y, head, 10, INK, 'start', 700)
        tx = x + 20 + _lw(head, 10) + 6
        b += rect(f'{tx:.1f}', y - 11, 34, 15, '#fff', c, 7, 1.1) + T(tx + 17, y, eff, 9, c, weight=700)
        b += T(x + 20, y + 15, f'{lines[0]} <tspan fill="{MUTED}">예: {ex}</tspan>', 9, INK, 'start')
        y += 41
    return svg(650, 230, b)


# ── 약물과 활동 전위의 빈도 ───────────────────────────────
def _spike_train(x0, x1, y, xs, h=18):
    pts = [f'{x0},{y}']
    for x in xs:
        pts += [f'{x - 2.5:.1f},{y}', f'{x - 0.6:.1f},{y - h}', f'{x + 1.6:.1f},{y + 3}', f'{x + 4:.1f},{y}']
    pts.append(f'{x1},{y}')
    return f'<polyline points="{" ".join(pts)}" fill="none" stroke="{INK}" stroke-width="1.4" stroke-linejoin="round"/>'


def fig_spikes():
    x0, x1 = 132, 560
    b = T(x0, 11, '같은 시간 동안 시냅스 후 뉴런에서 생긴 활동 전위 (예시)', 9, MUTED, 'start')
    rows = (('약물 처리 전', 8, INK), ('각성제 처리 후', 14, GREEN), ('진정제 처리 후', 4, RED))
    for k, (name, n, c) in enumerate(rows):
        y = 44 + k * 32
        step = (x1 - x0 - 30) / n
        xs = [x0 + 18 + step * (j + 0.5) for j in range(n)]
        b += T(x0 - 10, y, name, 10, INK, 'end', 700) + _spike_train(x0, x1, y, xs)
        b += T(x1 + 12, y, f'{n}번', 10, c, 'start', 700)
    return svg(650, 112, b)


# ── 문제용 그림 ───────────────────────────────────────────
def fig_q_syn():
    """시냅스로 연결된 두 뉴런 A, B (㉠ = 시냅스 소포, ㉡ = 시냅스 틈)"""
    xl, xr, yb, yp = 72, 258, 70, 88
    b = rect(34, 0, 262, yp, CLEFT, 'none', 0, 0)
    b += _terminal(xl, xr, 0, yb, 28)
    b += _post(34, 296, yp, 126)
    for x, y in ((100, 22), (134, 16), (204, 16), (236, 26), (118, 48), (222, 48)):
        b += _vesicle(x, y, 9.5)
    b += _fusing(166, yb, 9.5)
    for x, y in ((156, 77), (170, 82), (182, 76), (146, 82)):
        b += _nt(x, y, 2.2)
    for x, st in ((112, 'closed'), (150, 'open'), (190, 'open'), (230, 'closed')):
        b += _receptor(x, yp, st, 13)
    b += callout(80, 30, 18, 30, 'A', 11, INK, 'end', weight=700)
    b += callout(42, 110, 18, 110, 'B', 11, INK, 'end', weight=700)
    b += callout(236 + 6, 26 - 6, 312, 14, '㉠', 11, INK, 'start')
    b += callout(276, 79, 312, 79, '㉡', 11, INK, 'start')
    return svg(330, 128, b)


def fig_q_dir():
    """뉴런 A → B와 지점 ㉠, ㉡"""
    g, xs, pts = _chain(24, ('A', 'B'), 26, 170, 322, ('㉠', '㉡'), 11)
    return svg(330, 58, g)


def fig_q_loewi():
    return svg(312, 146, _loewi_setup(-6, 2, labels=False))
