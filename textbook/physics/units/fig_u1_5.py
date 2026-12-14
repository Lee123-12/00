"""Ⅰ-5 역학적 에너지와 열: 그림

색 약속: 속도 = 파랑, 힘 = 빨강, 변위·회전 = 보라
열의 이동 = 굵은 주황색 화살표, 열이 생기는 곳 = 주황색 물결
에너지 막대: 위치 에너지 = 초록, 운동 에너지 = 주황, 열 = 빨강
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_4 import ghost, smooth, vdim

EP = ('#bfe0cc', GREEN, '#1d5e3a')       # 위치 에너지 막대 (채움, 테두리, 글자)
EK = ('#f9cf9f', ORANGE, '#8a4a0b')      # 운동 에너지 막대
HT = ('#f4b4ac', RED, '#8f2222')         # 열 막대
FLOW, FLOW_LINE, FLOW_TEXT = '#f6a47a', '#c4512e', '#a8401f'   # 열의 이동 화살표
WAVE = '#e0603a'
HOT, COLD, WATER = '#fde0d6', '#dbe8fa', '#d7e6fa'
PART = '#9aa7c2'                         # 분자
STEAM = '#5b8bd6'
DARK = '#2b3350'


# ── 공용 도구 ─────────────────────────────────────────────
def heat_arrow(x1, y1, x2, y2, w=16, label='열', size=11.5):
    """열의 이동을 나타내는 굵은 화살표. label은 화살표 몸통 안에 쓴다."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    px, py = -uy, ux
    head = w * 1.05
    bw, hw = w / 2, w * 0.95
    bx, by = x2 - ux * head, y2 - uy * head
    pts = [(x1 + px * bw, y1 + py * bw), (bx + px * bw, by + py * bw), (bx + px * hw, by + py * hw), (x2, y2),
           (bx - px * hw, by - py * hw), (bx - px * bw, by - py * bw), (x1 - px * bw, y1 - py * bw)]
    b = poly(pts, FLOW, FLOW_LINE, 1.2)
    if label:
        b += T((x1 + bx) / 2, (y1 + by) / 2 + size * 0.36, label, size, '#6b2410', weight=700)
    return b


def waves(cx, y, n=3, gap=9, color=WAVE, s=1.0):
    """위로 피어오르는 물결 (열이 생기거나 빠져나가는 곳)"""
    b = ''
    for k in range(n):
        x = cx + (k - (n - 1) / 2) * gap
        b += (f'<path d="M{x:.1f},{y:.1f} c {4 * s:.1f},{-3 * s:.1f} {4 * s:.1f},{-5 * s:.1f} 0,{-8 * s:.1f} '
              f's {-4 * s:.1f},{-5 * s:.1f} 0,{-8 * s:.1f}" fill="none" stroke="{color}" stroke-width="1.7" '
              f'stroke-linecap="round"/>')
    return b


def molecule(x, y, ang, length, r=6.5):
    b = circle(x, y, r, PART, INK, 1)
    if length:
        a = math.radians(ang)
        c, s = math.cos(a), math.sin(a)
        b += arrow(x + (r + 1) * c, y + (r + 1) * s, x + (r + 1 + length) * c, y + (r + 1 + length) * s, BLUE, 1.6, 6)
    return b


def column(x, base, parts, scale, w=36, labels=True):
    """세로로 쌓은 에너지 막대. parts: [(값, 색 묶음)]을 아래에서부터 쌓는다."""
    b, y = '', base
    for val, (fill, ln, tc) in parts:
        if not val:
            continue
        h = val * scale
        b += rect(x - w / 2, y - h, w, h, fill, ln, 0, 1.1)
        if labels and h >= 16:
            b += T(x, y - h / 2 + 4, f'{val} J', 10.5, tc, weight=700)
        y -= h
    return b


def legend(x, y, items):
    b = ''
    for name, (fill, ln, _) in items:
        b += rect(x, y - 8, 16, 11, fill, ln, 0, 1) + T(x + 22, y + 2, name, 10.5, INK, 'start')
        x += 22 + len(name) * 10.5 + 16
    return b


def thermo(x, top, bottom):
    """온도계: 위 끝 top, 구부 중심 bottom"""
    return (rect(x - 3, top, 6, bottom - top, '#fff', INK, 3, 1)
            + line(x, bottom - 3, x, top + (bottom - top) * 0.4, RED, 2.2)
            + circle(x, bottom + 2, 5.5, RED, INK, 1))


def flame(cx, base, h=28, w=14):
    def drop(hh, ww, fill, stroke):
        return (f'<path d="M{cx:.1f},{base - hh:.1f} C{cx + ww * 0.9:.1f},{base - hh * 0.45:.1f} '
                f'{cx + ww * 0.7:.1f},{base:.1f} {cx:.1f},{base:.1f} C{cx - ww * 0.7:.1f},{base:.1f} '
                f'{cx - ww * 0.9:.1f},{base - hh * 0.45:.1f} {cx:.1f},{base - hh:.1f} Z" fill="{fill}" '
                f'stroke="{stroke}" stroke-width="1"/>')
    return drop(h, w, '#f7b267', '#d9822b') + drop(h * 0.55, w * 0.5, '#fde68a', 'none')


def sun(cx, cy, r=20):
    b = ''
    for k in range(8):
        a = math.radians(k * 45 + 22.5)
        b += line(cx + (r + 4) * math.cos(a), cy + (r + 4) * math.sin(a),
                  cx + (r + 12) * math.cos(a), cy + (r + 12) * math.sin(a), '#e0a800', 2.2)
    return b + circle(cx, cy, r, '#fbd34d', '#d9a400', 1.2)


def wavy_arrow(x1, y1, x2, y2, color=FLOW_LINE, amp=4, lam=14):
    """복사(빛)로 전달되는 열: 물결 모양 화살표"""
    L = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    pts, d = [], 0.0
    while d < L - 10:
        w = amp * math.sin(d / lam * 2 * math.pi)
        pts.append((x1 + ux * d - uy * w, y1 + uy * d + ux * w))
        d += 1.5
    p = ' '.join(f'{a:.1f},{b:.1f}' for a, b in pts)
    lx, ly = pts[-1]
    return (f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="1.8"/>'
            + arrow(lx, ly, x2, y2, color, 1.8, 8))


def cloud(cx, cy):
    cs = [(-34, 6, 18), (-14, -8, 22), (12, -10, 24), (34, 2, 18), (0, 10, 20)]
    b = rect(cx - 52, cy + 2, 104, 24, '#fff', '#8a94a6', 12, 1.3)
    b += ''.join(circle(cx + dx, cy + dy, r, '#fff', '#8a94a6', 1.3) for dx, dy, r in cs)
    b += rect(cx - 50.5, cy + 3.5, 101, 21, '#fff', 'none', 11, 0)
    b += ''.join(circle(cx + dx, cy + dy, r - 1.3, '#fff', 'none', 0) for dx, dy, r in cs)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node(x, y, title, sub, color):
        return (rect(x, y, 152, 58, '#fff', color, 9, 2)
                + T(x + 76, y + 25, title, 12.5, color, weight=700) + T(x + 76, y + 45, sub, 10.5, MUTED))
    b = node(16, 67, '① 온도와 열', '열: 고온 → 저온으로 이동', FLOW_LINE)
    b += node(244, 18, '② 열의 이동과 상태 변화', '전도·대류·복사, 융해·기화', BLUE)
    b += node(244, 116, '③ 마찰과 열', '줄어든 역학적 에너지 = 열', ORANGE)
    b += node(472, 67, '④ 에너지 보존 법칙', '열까지 합하면 총량 일정', INK)
    b += arrow(170, 86, 242, 52, MUTED, 1.8, 9) + arrow(170, 106, 242, 140, MUTED, 1.8, 9)
    b += arrow(398, 47, 470, 86, MUTED, 1.8, 9) + arrow(398, 145, 470, 106, MUTED, 1.8, 9)
    return svg(640, 192, b)


# ── 1. 온도, 열, 내부 에너지 ──────────────────────────────
def fig_particles():
    x0, y0, W, H = 40, 34, 260, 130
    hot = [(30, 25, 20), (95, 30, 160), (160, 22, 200), (222, 28, 120), (55, 72, 300), (128, 68, 45),
           (40, 108, 200), (105, 105, 330), (172, 108, 280), (228, 106, 210)]
    cold = [(36, 25, 300), (100, 28, 30), (165, 24, 140), (226, 30, 230), (140, 70, 190), (208, 72, 320),
            (36, 108, 60), (100, 104, 250), (165, 110, 10), (228, 106, 110)]
    b = rect(x0, y0, W, H, HOT, INK, 4, 1.4) + rect(x0 + W, y0, W, H, COLD, INK, 4, 1.4)
    b += ''.join(molecule(x0 + x, y0 + y, a, 24) for x, y, a in hot)
    b += ''.join(molecule(x0 + W + x, y0 + y, a, 9) for x, y, a in cold)
    b += heat_arrow(x0 + W - 40, y0 + H / 2, x0 + W + 46, y0 + H / 2, 22, '열', 12.5)
    b += T(x0 + W / 2, 22, '온도가 높은 물체', 12.5, FLOW_LINE, weight=700)
    b += T(x0 + 1.5 * W, 22, '온도가 낮은 물체', 12.5, BLUE, weight=700)
    b += T(x0 + W / 2, y0 + H + 22, '분자 운동이 활발하다', 11, MUTED)
    b += T(x0 + 1.5 * W, y0 + H + 22, '분자 운동이 둔하다', 11, MUTED)
    return svg(600, 196, b)


def fig_equilibrium():
    # (가) 뜨거운 물이 든 컵을 차가운 물에 넣는다
    b = rect(20, 50, 250, 140, '#efe8dc', INK, 4, 1.3)
    b += rect(34, 64, 222, 114, '#fff', INK, 2, 1.2)
    b += rect(35, 86, 220, 91, WATER, 'none', 0, 0) + line(35, 86, 255, 86, '#7aa6d8', 1.2)
    b += rect(104, 72, 84, 92, '#e9edf3', INK, 2, 1.4) + rect(107, 84, 78, 77, '#f8c6b4', 'none', 0, 0)
    b += T(140, 142, 'A', 15, INK, weight=700) + T(62, 162, 'B', 15, INK, weight=700)
    b += thermo(168, 22, 128) + thermo(234, 22, 150)
    b += heat_arrow(102, 124, 64, 124, 13, '') + heat_arrow(190, 116, 220, 116, 13, '')
    b += T(84, 112, '열', 11.5, FLOW_TEXT, weight=700) + T(204, 104, '열', 11.5, FLOW_TEXT, weight=700)
    b += T(145, 210, '(가)', 12, INK, weight=700)
    # (나) 온도–시간 그래프
    g = Graph(330, 200, (0, 10), (0, 100), '시간', '온도', ox=306, oy=0, L=30, R=18, Tm=24, B=26)
    A = [(k / 5, 40 + 40 * math.exp(-k / 5 / 1.2)) for k in range(51)]
    B = [(k / 5, 40 - 20 * math.exp(-k / 5 / 1.2)) for k in range(51)]
    g.plot(A, RED, 2.4).plot(B, BLUE, 2.4)
    g.note(0.75, 86, 'A', 12.5, RED, weight=700).note(0.75, 14, 'B', 12.5, BLUE, weight=700)
    g.note(7.3, 49, '열평형 (온도가 같다)', 11, INK, weight=700)
    g.back.append(line(g.X(5.5), g.Y(40), g.X(5.5), g.Y(0), GRAY, 1, '4 3'))
    b += g.render() + T(471, 210, '(나)', 12, INK, weight=700)
    return svg(640, 218, b)


def fig_ex1_graph():
    g = Graph(300, 176, (0, 8), (0, 80), '시간(분)', '온도(°C)', L=40, R=64, Tm=22, B=26)
    A = [(k / 10, 40 + 30 * (1 - k / 40) ** 2) for k in range(41)] + [(8, 40)]
    B = [(k / 10, 40 - 30 * (1 - k / 40) ** 2) for k in range(41)] + [(8, 40)]
    g.plot(A, RED, 2.4).plot(B, BLUE, 2.4)
    for v in (10, 40, 70):
        g.ytick(v)
    for t in (2, 4, 6, 8):
        g.xtick(t)
    g.guide(4, 40, to_y=False)
    g.back.append(line(g.X(0), g.Y(40), g.X(4), g.Y(40), GRAY, 1, '4 3'))
    g.note(1.3, 62, 'A', 12.5, RED, weight=700).note(1.3, 13, 'B', 12.5, BLUE, weight=700)
    return svg(300, 176, g.render())


# ── 2. 열의 이동과 상태 변화 ──────────────────────────────
def fig_transfer():
    b = '<defs><linearGradient id="u15rod" x1="0" x2="1" y1="0" y2="0">' \
        '<stop offset="0" stop-color="#ef7b4d"/><stop offset="0.45" stop-color="#ebb39b"/>' \
        '<stop offset="1" stop-color="#cfd4dd"/></linearGradient></defs>'
    # (가) 전도
    b += rect(20, 104, 176, 13, 'url(#u15rod)', INK, 2, 1.2)
    b += flame(46, 148, 30, 14)
    b += heat_arrow(64, 82, 186, 82, 16, '열')
    b += T(106, 184, '(가) 전도', 12.5, INK, weight=700)
    # (나) 대류
    ox = 218
    b += rect(ox + 51, 58, 118, 81, WATER, 'none', 0, 0)
    b += f'<path d="M{ox + 50},42 L{ox + 50},140 L{ox + 170},140 L{ox + 170},42" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b += flame(ox + 110, 166, 24, 12)
    cl, cr, cy, r = ox + 83, ox + 137, 99, 25
    b += arc_arrow(cl, cy, r, 80, -70, FLOW_LINE, 2.2, 9) + arc_arrow(cl, cy, r, 250, 100, STEAM, 2.2, 9)
    b += arc_arrow(cr, cy, r, 100, 250, FLOW_LINE, 2.2, 9) + arc_arrow(cr, cy, r, 290, 440, STEAM, 2.2, 9)
    b += T(ox + 110, 184, '(나) 대류', 12.5, INK, weight=700)
    # (다) 복사
    ox = 436
    b += sun(ox + 38, 82, 20)
    for y in (60, 82, 104):
        b += wavy_arrow(ox + 74, y, ox + 164, y)
    b += rect(ox + 170, 52, 28, 62, '#e9edf3', INK, 3, 1.2) + waves(ox + 184, 46, 2, 10)
    b += T(ox + 119, 134, '빈 공간도 지나간다', 10.5, MUTED)
    b += T(ox + 106, 184, '(다) 복사', 12.5, INK, weight=700)
    return svg(650, 192, b)


def fig_states():
    b = ''
    for x, name in ((20, '고체'), (235, '액체'), (450, '기체')):
        b += rect(x, 36, 130, 96, '#f7f8fb', INK, 6, 1.3) + T(x + 65, 152, name, 12.5, INK, weight=700)
    for i in range(5):
        for j in range(3):
            b += circle(37 + i * 24, 62 + j * 22, 9, PART, INK, 1)
    liq = [(18, 64), (41, 60), (63, 66), (86, 61), (109, 65), (28, 86), (51, 84), (74, 88), (97, 85), (116, 87)]
    b += ''.join(circle(235 + x, 36 + y, 9, PART, INK, 1) for x, y in liq)
    gas = [(24, 26, 20), (88, 22, 150), (108, 66, 250), (36, 74, 330), (70, 52, 80)]
    b += ''.join(molecule(450 + x, 36 + y, a, 13, 9) for x, y, a in gas)
    for xa, xb, top, bottom in ((156, 229, '융해', '응고'), (371, 444, '기화', '액화')):
        b += arrow(xa, 68, xb, 68, INK, 1.8, 9) + arrow(xb, 102, xa, 102, INK, 1.8, 9)
        mid = (xa + xb) / 2
        b += T(mid, 58, f'{top} <tspan fill="{FLOW_TEXT}">(열 흡수)</tspan>', 10.5, INK, weight=700)
        b += T(mid, 120, f'{bottom} <tspan fill="{BLUE}">(열 방출)</tspan>', 10.5, INK, weight=700)
    return svg(600, 162, b)


def heating_curve(w, h, L, R, Tm, B, letters=False):
    t1 = 16.5

    def X(t):
        return L + t / t1 * (w - L - R)

    def Y(T_):
        return Tm + (130 - T_) / 160 * (h - Tm - B)

    pts = [(0, -20), (1, 0), (4, 0), (8, 100), (14.5, 100), (15.5, 120)]
    ax = h - B
    b = line(X(1), Y(0), L, Y(0), GRAY, 1, '4 3') + line(X(8), Y(100), L, Y(100), GRAY, 1, '4 3')
    b += arrow(L - 4, ax, w - 6, ax, INK, 1.2, 8) + arrow(L, ax + 4, L, 6, INK, 1.2, 8)
    p = ' '.join(f'{X(t):.1f},{Y(T_):.1f}' for t, T_ in pts)
    b += f'<polyline points="{p}" fill="none" stroke="{BLUE}" stroke-width="2.6" stroke-linejoin="round"/>'
    if letters:
        b += T(L + 8, 14, '온도', 11.5, INK, 'start') + T(w - 6, ax + 18, '시간', 11.5, INK, 'end')
        b += T(L - 6, Y(0) + 4, '녹는점', 10.5, INK, 'end') + T(L - 6, Y(100) + 4, '끓는점', 10.5, INK, 'end')
        for name, x, y in (('A', X(0.5) + 12, Y(-10) + 8), ('B', X(2.5), Y(0) - 8), ('C', X(6) + 12, Y(50) + 12),
                           ('D', X(11.25), Y(100) - 8), ('E', X(15) + 12, Y(110) + 10)):
            b += T(x, y, name, 12, INK, weight=700)
    else:
        b += T(L + 8, 14, '온도(°C)', 11.5, INK, 'start') + T(w - 6, ax + 18, '가열 시간', 11.5, INK, 'end')
        for v in (-20, 0, 100):
            b += line(L - 3, Y(v), L + 3, Y(v), INK, 1.2) + T(L - 7, Y(v) + 4, str(v).replace('-', '−'), 11, INK, 'end')
        b += T(X(1) + 6, Y(-20) + 4, '고체', 11, INK, 'start', 700)
        b += T(X(2.5), Y(0) - 22, '고체 + 액체', 11, INK, weight=700) + T(X(2.5), Y(0) - 8, '(녹는 중)', 10.5, MUTED)
        b += T(X(6) + 8, Y(50) + 16, '액체', 11, INK, 'start', 700)
        b += T(X(11.25), Y(100) - 9, '액체 + 기체 (끓는 중)', 11, INK, weight=700)
        b += T(X(15.5) + 6, Y(120) + 6, '기체', 11, INK, 'start', 700)
    return b


def fig_heating_curve():
    return svg(560, 230, heating_curve(560, 230, 56, 36, 22, 28))


def fig_ex2_curve():
    return svg(300, 170, heating_curve(300, 170, 50, 20, 20, 24, letters=True))


def fig_weather():
    b = rect(0, 190, 600, 40, '#a9cdf0', 'none', 0, 0)
    pts = ' '.join(f'{x},{190 + 3 * math.sin(x / 12):.1f}' for x in range(0, 601, 4))
    b += f'<polyline points="{pts}" fill="none" stroke="#5b8bd6" stroke-width="1.6"/>'
    b += T(560, 216, '바다', 12, '#2b4f86', weight=700)
    b += sun(50, 46, 20) + wavy_arrow(66, 72, 104, 174)
    b += T(74, 128, '복사', 10.5, FLOW_TEXT, 'end', 700)
    for x in (160, 184, 208):
        b += (f'<path d="M{x},184 c 5,-5 5,-9 0,-13 s -5,-9 0,-13 s 5,-9 0,-13" fill="none" stroke="{STEAM}" '
              f'stroke-width="1.8" stroke-dasharray="3 2"/>') + arrow(x, 148, x, 140, STEAM, 1.8, 7)
    b += T(184, 128, f'증발 <tspan fill="{FLOW_TEXT}">(열 흡수)</tspan>', 11.5, INK, weight=700)
    b += f'<path d="M232,160 Q 300,150 352,96" fill="none" stroke="{MUTED}" stroke-width="2.2" stroke-dasharray="6 4"/>'
    b += arrow(346, 103, 356, 92, MUTED, 2.2, 10)
    b += T(300, 158, '따뜻하고 습한 공기가 올라간다', 10.5, MUTED, 'start')
    b += cloud(450, 70)
    b += waves(450, 42, 3, 12)
    b += T(388, 52, f'응결 <tspan fill="{FLOW_TEXT}">(열 방출)</tspan>', 11.5, INK, 'end', 700)
    for x in (466, 482, 498):
        b += line(x, 104, x - 8, 176, STEAM, 1.4, '6 5')
    b += T(512, 150, '비', 11.5, '#2b4f86', 'start', 700)
    return svg(600, 230, b)


# ── 3. 마찰과 열 ──────────────────────────────────────────
def fig_friction_life():
    g = 118
    # (가) 미끄러지는 상자
    b = floor(10, 200, g) + rect(86, g - 34, 50, 34, WOOD)
    b += arrow(111, 70, 163, 70, BLUE, 2.4, 10) + waves(64, g - 2, 3, 9)
    b += T(105, 150, '운동 에너지 → 열', 11, FLOW_TEXT, weight=700) + T(105, 170, '(가) 미끄러지다 멈추는 상자', 11.5, INK, weight=700)
    # (나) 급제동하는 자동차
    ox = 218
    b += line(ox + 10, g, ox + 200, g, INK, 1.6)
    b += line(ox + 22, g - 1.5, ox + 84, g - 1.5, '#555', 3) + waves(ox + 42, g - 4, 3, 10)
    b += car(ox + 70, g - 32)
    b += arrow(ox + 116, 62, ox + 152, 62, BLUE, 2.4, 10)
    b += T(ox + 105, 150, '운동 에너지 → 열', 11, FLOW_TEXT, weight=700) + T(ox + 105, 170, '(나) 급제동하는 자동차', 11.5, INK, weight=700)
    # (다) 유성체
    ox = 436
    rx, ry = ox + 74, 96
    ux, uy, nx, ny = 0.843, -0.538, 0.538, 0.843
    b += poly([(rx + nx * 11, ry + ny * 11), (rx + ux * 140, ry + uy * 140), (rx - nx * 11, ry - ny * 11)], '#fbd38d', 'none')
    b += poly([(rx + nx * 6, ry + ny * 6), (rx + ux * 95, ry + uy * 95), (rx - nx * 6, ry - ny * 6)], '#f6a47a', 'none')
    b += circle(rx, ry, 10, '#8d6e63', INK, 1.2) + arrow(rx - 10, ry + 7, rx - 42, ry + 27, BLUE, 2.4, 10)
    b += T(ox + 105, 150, '운동 에너지 → 열, 빛', 11, FLOW_TEXT, weight=700) + T(ox + 105, 170, '(다) 대기권에 들어온 유성체', 11.5, INK, weight=700)
    return svg(650, 166, f'<g transform="translate(0,-12)">{b}</g>')


def fig_slide_bars():
    g = 86
    b = floor(20, 600, g) + T(598, g - 6, '거친 면', 10.5, MUTED, 'end')
    b += ghost(60, g - 32, 44, 32) + ghost(310, g - 32, 44, 32) + rect(510, g - 32, 44, 32, WOOD)
    b += arrow(82, 40, 142, 40, BLUE, 2.4, 10) + T(148, 44, '6 m/s', 11, BLUE, 'start', 700)
    b += arrow(332, 40, 372, 40, BLUE, 2.4, 10) + T(378, 44, '4 m/s', 11, BLUE, 'start', 700)
    b += T(532, 44, '정지', 11, MUTED, weight=700)
    b += arrow(332, 80, 290, 80, RED, 2.2, 9) + T(284, 76, '마찰력 4 N', 11, RED, 'end', 700)
    b += dim(82, 332, 106, '5 m', below=True) + dim(332, 532, 106, '4 m', below=True)
    base, sc = 272, 3
    b += line(40, base - 36 * sc, 580, base - 36 * sc, MUTED, 1, '5 4')
    b += T(40, base - 36 * sc - 8, '운동 에너지 + 발생한 열 = 36 J (일정)', 11, INK, 'start', 700)
    b += column(82, base, [(36, EK)], sc, 40)
    b += column(332, base, [(16, EK), (20, HT)], sc, 40)
    b += column(532, base, [(36, HT)], sc, 40)
    b += line(40, base, 580, base, INK, 1.2)
    b += T(82, base + 16, '처음', 11, INK) + T(332, base + 16, '5 m 이동', 11, INK) + T(532, base + 16, '멈춤', 11, INK)
    b += legend(380, 142, [('운동 에너지', EK), ('발생한 열', HT)])
    return svg(620, 296, b)


def parachute(cx, cy):
    b = f'<path d="M{cx - 26},{cy + 14} A26,20 0 0 1 {cx + 26},{cy + 14} Z" fill="#f3c4a0" stroke="{INK}" stroke-width="1.2"/>'
    b += line(cx - 26, cy + 14, cx, cy + 36, INK, 1) + line(cx + 26, cy + 14, cx, cy + 36, INK, 1)
    b += circle(cx, cy + 31, 4.5, DARK, INK, 1)
    b += line(cx, cy + 35, cx, cy + 50, INK, 2.6) + line(cx, cy + 50, cx - 5, cy + 60, INK, 2.4)
    b += line(cx, cy + 50, cx + 5, cy + 60, INK, 2.4)
    return b


def fig_slide_parachute():
    base = 200
    # (가) 마찰이 있는 미끄럼틀
    b = T(160, 16, '(가) 마찰이 있는 미끄럼틀', 12, INK, weight=700)
    b += poly([(24, 64), (24, base), (164, base)], '#efe2cf', INK, 1.3) + line(10, base, 320, base, INK, 1.6)
    b += circle(41.8, 68.7, 9, LBLUE, INK, 1.2) + circle(178, base - 9, 9, LBLUE, INK, 1.2)
    b += arrow(188, base - 9, 220, base - 9, BLUE, 2.2, 9)
    b += waves(84, 112, 2, 9) + waves(120, 143, 2, 9)
    sc = 1.2
    b += column(252, base, [(100, EP)], sc, 28, False) + column(292, base, [(64, EK), (36, HT)], sc, 28, False)
    b += line(236, base - 100 * sc, 308, base - 100 * sc, MUTED, 1, '4 3')
    b += T(252, base + 14, '처음', 10.5, INK) + T(292, base + 14, '나중', 10.5, INK)
    # (나) 일정한 속력으로 내려오는 낙하산
    ox = 330
    b += T(ox + 160, 16, '(나) 일정한 속력으로 내려오는 낙하산', 12, INK, weight=700)
    b += line(ox + 10, base, ox + 310, base, INK, 1.6)
    b += parachute(ox + 70, 34) + parachute(ox + 70, 134)
    b += waves(ox + 70, 126, 3, 11)
    for cy in (34, 134):
        b += arrow(ox + 110, cy + 22, ox + 110, cy + 48, BLUE, 2.2, 9)
    b += T(ox + 118, 64, '속력 일정', 10.5, BLUE, 'start', 700)
    b += column(ox + 210, base, [(100, EP), (12, EK)], sc, 28, False)
    b += column(ox + 250, base, [(12, EK), (100, HT)], sc, 28, False)
    b += line(ox + 194, base - 112 * sc, ox + 266, base - 112 * sc, MUTED, 1, '4 3')
    b += T(ox + 210, base + 14, '처음', 10.5, INK) + T(ox + 250, base + 14, '나중', 10.5, INK)
    b += legend(190, 238, [('위치 에너지', EP), ('운동 에너지', EK), ('열', HT)])
    return svg(650, 248, b)


def fig_ex5_incline():
    g = 130
    b = poly([(50, 30), (50, g), (230, g)], '#efe2cf', INK, 1.3) + line(30, g, 298, g, INK, 1.6)
    b += circle(68.4, 29.9, 9, LBLUE, INK, 1.2)
    b += vdim(36, 30, g, '5 m', side='left')
    b += T(150, 66, '마찰이 있는 빗면', 10.5, MUTED, 'start')
    b += circle(250, g - 9, 9, LBLUE, INK, 1.2) + arrow(261, g - 9, 296, g - 9, BLUE, 2.2, 9)
    b += T(276, g - 22, '8 m/s', 11, BLUE, weight=700)
    return svg(300, 140, b)


# ── 4. 에너지 보존 법칙 ───────────────────────────────────
def fig_joule():
    gnd = 266
    b = line(20, gnd, 540, gnd, INK, 1.6)
    # 단열 용기와 물
    b += rect(186, 134, 188, gnd - 134, '#efe8dc', INK, 4, 1.3)
    b += rect(198, 146, 164, 110, '#fff', INK, 2, 1.2)
    b += rect(199, 158, 162, 97, WATER, 'none', 0, 0) + line(199, 158, 361, 158, '#7aa6d8', 1.2)
    b += T(188, 128, '단열 용기', 10.5, MUTED, 'start') + T(218, 178, '물', 11, '#2b4f86', weight=700)
    # 축과 날개바퀴
    b += line(280, 60, 280, 244, INK, 3)
    for y in (182, 208, 234):
        b += rect(244, y - 5, 72, 10, '#b7c0cf', INK, 2, 1)
    b += line(244, 234, 176, 246, MUTED, 1) + T(172, 250, '날개바퀴', 10.5, INK, 'end', 700)
    # 줄을 감은 원통과 회전 방향
    b += rect(268, 62, 24, 26, WOOD, INK, 3, 1.2)
    b += f'<path d="M258,100 A22,7 0 0 0 302,100" fill="none" stroke="{PURPLE}" stroke-width="2"/>'
    b += arrow(298, 102.5, 303.5, 98, PURPLE, 2, 8)
    # 도르래, 받침대, 줄, 추
    for px, sx, wx, dx in ((96, 118, 82, 52), (464, 442, 478, 508)):
        b += line(px, 78, sx, 104, '#8a94a6', 4) + line(sx, 104, sx, gnd, '#8a94a6', 4)
        b += circle(px, 78, 14, '#e6e9f0', INK, 1.4) + circle(px, 78, 2.5, INK, INK, 1)
        b += line(wx, 78, wx, 178, INK, 1.3)
        b += rect(wx - 18, 178, 36, 44, '#9aa7c2', INK, 3, 1.2) + T(wx, 205, '추', 12, INK, weight=700)
        b += arrow(dx, 184, dx, 232, PURPLE, 2.2, 9)
    b += line(268, 66, 96, 64, INK, 1.3) + line(292, 66, 464, 64, INK, 1.3)
    b += T(46, 212, '내려간다', 10.5, PURPLE, 'end', 700) + T(514, 212, '내려간다', 10.5, PURPLE, 'start', 700)
    # 온도계
    b += thermo(344, 96, 222) + T(352, 92, '온도계', 10.5, INK, 'start', 700)
    return svg(560, 236, f'<g transform="translate(0,-44)">{b}</g>')


def fig_bounce():
    gnd, r = 226, 8
    cy = gnd - r
    b = floor(10, 330, gnd)
    b += line(40, 90 + r, 40, cy, GRAY, 1.2, '4 3')
    b += f'<path d="M40,{cy} Q115,26 190,{cy}" fill="none" stroke="{GRAY}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    b += f'<path d="M190,{cy} Q255,74 320,{cy}" fill="none" stroke="{GRAY}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    b += line(115, 122 + r, 115, gnd, GRAY, 1, '2 3') + line(255, 146 + r, 255, gnd, GRAY, 1, '2 3')
    for x, y, n in ((40, 90, '①'), (115, 122, '②'), (255, 146, '③')):
        b += circle(x, y, r, LBLUE, INK, 1.2) + T(x, y - 14, n, 12, INK, weight=700)
    b += T(32, 160, '3.2 m', 11, INK, 'end', 700) + T(121, 180, '2.4 m', 11, INK, 'start', 700)
    b += T(261, 196, '1.8 m', 11, INK, 'start', 700)
    sc = 8
    b += column(400, gnd, [(16, EP)], sc, 40) + column(470, gnd, [(12, EP), (4, HT)], sc, 40)
    b += column(540, gnd, [(9, EP), (7, HT)], sc, 40)
    b += line(374, gnd - 16 * sc, 566, gnd - 16 * sc, MUTED, 1, '5 4') + T(470, gnd - 16 * sc - 8, '합 16 J (일정)', 11, INK, weight=700)
    b += line(370, gnd, 570, gnd, INK, 1.2)
    b += T(400, gnd + 16, '①', 12, INK, weight=700) + T(470, gnd + 16, '②', 12, INK, weight=700) + T(540, gnd + 16, '③', 12, INK, weight=700)
    b += legend(352, gnd + 36, [('역학적 에너지', EP), ('발생한 열과 소리', HT)])
    return svg(620, 220, f'<g transform="translate(0,-50)">{b}</g>')


# ── 단원 마무리 문제 ──────────────────────────────────────
def fig_q3_rough():
    g = 150
    b = floor(120, 310, g)
    b += smooth([(20, 40), (40, 40), (122, g), (142, g)]) + smooth([(288, g), (308, g), (390, 40), (410, 40)])
    b += rect(180, g - 5, 80, 5, '#b08d5b', 'none', 0, 0)
    b += ''.join(circle(x, g - 2.5, 1, '#5a4326', 'none', 0) for x in range(184, 258, 6))
    b += circle(30, 31, 9, LBLUE, INK, 1.2)
    b += vdim(12, 40, g, '5 m')
    b += T(180, g + 18, 'P', 12, INK, weight=700) + T(260, g + 18, 'Q', 12, INK, weight=700)
    b += T(220, g - 12, '마찰 구간', 10.5, '#8a5a00', weight=700)
    return svg(420, 176, b)
