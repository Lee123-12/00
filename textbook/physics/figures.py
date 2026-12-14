"""물리학 자습서 그림(SVG) 모음. 모든 그림은 코드로 그려서 수정하기 쉽게 했다.

화살표 색 약속: 파랑 = 속도, 초록 = 가속도, 빨강 = 힘, 보라 = 변위
"""
import math

BLUE, RED, GREEN, INK, GRAY, ORANGE, PURPLE = (
    '#3d63b8', '#c63d3d', '#2f8a57', '#1f2430', '#8a94a6', '#d9822b', '#7b4fb3')
LBLUE, LGREEN, LORANGE, WOOD, MUTED = '#dbe6fb', '#d6efe0', '#fde3c8', '#efe2cf', '#5b6578'
SERIF = "Liberation Serif, DejaVu Serif, serif"


# ── 기본 도구 ─────────────────────────────────────────────
def svg(w, h, body):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def I(s):
    """기울임꼴 변수 (v, a, F ...)"""
    return f'<tspan font-family="{SERIF}" font-style="italic">{s}</tspan>'


def sb(base, sub):
    """아래 첨자가 붙은 변수 (m_A 등). 뒤에 글자가 이어져도 기준선이 돌아오도록 한다."""
    return (f'{I(base)}<tspan dy="4" font-size="0.72em">{sub}</tspan>'
            f'<tspan dy="-4">​</tspan>')


def T(x, y, s, size=12, color=INK, anchor='middle', weight=400, halo=False):
    h = ' stroke="#fff" stroke-width="4" paint-order="stroke"' if halo else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}"{h}>{s}</text>')


def line(x1, y1, x2, y2, color=INK, w=1.4, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'


def arrow(x1, y1, x2, y2, color=RED, w=2.6, head=None, opacity=1):
    head = head or (6 + 2.2 * w)
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    bx, by = x2 - ux * head, y2 - uy * head
    px, py = -uy, ux
    hw = head * 0.45
    return (f'<g opacity="{opacity}">{line(x1, y1, bx + ux, by + uy, color, w)}'
            f'<polygon points="{x2:.1f},{y2:.1f} {bx + px * hw:.1f},{by + py * hw:.1f} '
            f'{bx - px * hw:.1f},{by - py * hw:.1f}" fill="{color}"/></g>')


def rect(x, y, w, h, fill=WOOD, stroke=INK, rx=3, sw=1.3, extra=''):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{extra}/>')


def poly(pts, fill, stroke='none', sw=0):
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def floor(x1, x2, y):
    hatch = ''.join(line(x, y, x - 8, y + 9, GRAY, 1) for x in range(int(x1) + 10, int(x2), 13))
    return line(x1, y, x2, y, INK, 1.6) + hatch


def car(x, y, fill=LBLUE, op=1):
    """x, y: 차체 왼쪽 위 모서리. 폭 82, 높이 24 (+바퀴)"""
    return (f'<g opacity="{op}">'
            + poly([(x + 16, y), (x + 26, y - 13), (x + 54, y - 13), (x + 66, y)], '#c9d8f5', INK, 1.2)
            + rect(x, y, 82, 24, fill, INK, 6, 1.2)
            + f'<circle cx="{x + 18}" cy="{y + 24}" r="7.5" fill="{INK}"/><circle cx="{x + 64}" cy="{y + 24}" r="7.5" fill="{INK}"/>'
            + f'<circle cx="{x + 18}" cy="{y + 24}" r="3" fill="#fff"/><circle cx="{x + 64}" cy="{y + 24}" r="3" fill="#fff"/></g>')


class Graph:
    """좌표 그래프. 데이터 좌표를 넣으면 픽셀로 바꿔 그린다."""

    def __init__(self, w, h, xr, yr, xlabel, ylabel, ox=0, oy=0, L=40, R=36, Tm=22, B=26):
        self.w, self.h, self.ox, self.oy = w, h, ox, oy
        (self.x0, self.x1), (self.y0, self.y1) = xr, yr
        self.L, self.R, self.Tm, self.B = L, R, Tm, B
        self.xlabel, self.ylabel = xlabel, ylabel
        self.back, self.front = [], []

    def X(self, x):
        return self.ox + self.L + (x - self.x0) / (self.x1 - self.x0) * (self.w - self.L - self.R)

    def Y(self, y):
        return self.oy + self.Tm + (self.y1 - y) / (self.y1 - self.y0) * (self.h - self.Tm - self.B)

    def P(self, pts):
        return [(self.X(x), self.Y(y)) for x, y in pts]

    def fill(self, pts, color):
        self.back.append(poly(self.P(pts), color))
        return self

    def plot(self, pts, color=BLUE, w=2.6, dash=None):
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in self.P(pts))
        d = f' stroke-dasharray="{dash}"' if dash else ''
        self.front.append(f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="{w}" '
                          f'stroke-linejoin="round" stroke-linecap="round"{d}/>')
        return self

    def guide(self, x, y, to_x=True, to_y=True):
        ax = self.Y(0) if self.y0 <= 0 <= self.y1 else self.Y(self.y0)
        if to_x:
            self.back.append(line(self.X(x), self.Y(y), self.X(x), ax, GRAY, 1, '4 3'))
        if to_y:
            self.back.append(line(self.X(x), self.Y(y), self.X(0), self.Y(y), GRAY, 1, '4 3'))
        return self

    def xtick(self, x, label=None, above=False):
        ax = self.Y(0) if self.y0 <= 0 <= self.y1 else self.Y(self.y0)
        self.front.append(line(self.X(x), ax - 3, self.X(x), ax + 3, INK, 1.2))
        lab = str(x) if label is None else label
        self.front.append(T(self.X(x), ax - 6 if above else ax + 15, lab, 11, INK))
        return self

    def ytick(self, y, label=None):
        self.front.append(line(self.X(0) - 3, self.Y(y), self.X(0) + 3, self.Y(y), INK, 1.2))
        lab = str(y) if label is None else label
        self.front.append(T(self.X(0) - 7, self.Y(y) + 4, lab, 11, INK, 'end'))
        return self

    def note(self, x, y, s, size=11, color=INK, anchor='middle', weight=400):
        self.front.append(T(self.X(x), self.Y(y), s, size, color, anchor, weight))
        return self

    def render(self):
        ax = self.Y(0) if self.y0 <= 0 <= self.y1 else self.Y(self.y0)
        right = self.ox + self.w - 6
        axes = (arrow(self.X(0) - 4, ax, right, ax, INK, 1.2, 8)
                + arrow(self.X(0), self.Y(self.y0) + (4 if self.y0 == 0 else 0), self.X(0), self.oy + 6, INK, 1.2, 8)
                + T(right, ax + 18, self.xlabel, 11.5, INK, 'end')
                + T(self.X(0) + 8, self.oy + 14, self.ylabel, 11.5, INK, 'start')
                + T(self.X(0) - 5, ax + 14, '0', 11, INK, 'end'))
        return ''.join(self.back) + axes + ''.join(self.front)


# ── 표지 · 안내 ───────────────────────────────────────────
def cover_art():
    xs, lens, ops = [10, 100, 205, 330, 480], [22, 34, 46, 60, 76], [0.22, 0.38, 0.55, 0.75, 1]
    b = ''.join(car(x, 112, LBLUE, o) for x, o in zip(xs, ops))
    b += ''.join(arrow(x + 10, 88, x + 10 + n, 88, BLUE, 2.6, opacity=o) for x, n, o in zip(xs, lens, ops))
    b += arrow(424, 124, 476, 124, RED, 3.2) + T(446, 114, I('F'), 15, RED)
    b += T(568, 92, I('v'), 15, BLUE)
    b += line(0, 144, 580, 144, INK, 1.6)
    b += T(290, 168, '같은 시간 간격으로 찍은 모습: 간격이 점점 넓어진다 → 속도가 커진다', 11, MUTED)
    return svg(580, 178, b)


def concept_map():
    def node(x, y, title, sub, color):
        return (rect(x, y, 150, 58, '#fff', color, 9, 2)
                + T(x + 75, y + 25, title, 12.5, color, weight=700) + T(x + 75, y + 45, sub, 10.5, MUTED))
    b = T(50, 46, '어떻게', 11.5, MUTED, weight=700) + T(50, 63, '움직이나?', 11.5, MUTED, weight=700)
    b += T(50, 152, '왜 그렇게', 11.5, MUTED, weight=700) + T(50, 169, '움직이나?', 11.5, MUTED, weight=700)
    row1 = [('① 운동의 표현', '변위 · 속도 · 가속도'), ('② 운동 그래프', '기울기와 넓이'), ('③ 등가속도 운동', '세 가지 식')]
    row2 = [('④ 힘과 알짜힘', '힘의 합성 · 평형'), ('④ 뉴턴 운동 법칙', '관성 · F = ma'), ('⑤ 운동 법칙의 적용', '여러 물체 · 교통안전')]
    for i, (t, s) in enumerate(row1):
        b += node(105 + 180 * i, 22, t, s, BLUE)
    for i, (t, s) in enumerate(row2):
        b += node(105 + 180 * i, 128, t, s, RED)
    for i in range(2):
        b += arrow(257 + 180 * i, 51, 283 + 180 * i, 51, MUTED, 1.8, 9)
        b += arrow(257 + 180 * i, 157, 283 + 180 * i, 157, MUTED, 1.8, 9)
    b += arrow(540, 82, 540, 126, MUTED, 1.8, 9) + T(548, 108, '계산 도구', 10.5, MUTED, 'start')
    return svg(640, 192, b)


def legend_arrow(color):
    return svg(44, 14, arrow(2, 7, 42, 7, color, 2.6, 10))


# ── 1. 운동의 표현 ─────────────────────────────────────────
def fig_path():
    b = poly([(24, 124), (42, 108), (60, 124)], '#f3c7a0', INK, 1.2) + rect(28, 124, 28, 22, '#fff4e5', INK, 1, 1.2)
    b += T(42, 164, '집', 12, INK, weight=700)
    b += rect(262, 36, 34, 26, '#eef3ff', INK, 1, 1.2) + line(279, 36, 279, 16, INK, 1.4)
    b += poly([(279, 16), (293, 20), (279, 24)], RED)
    b += T(279, 78, '학교', 12, INK, weight=700)
    b += ('<path d="M50,120 C 70,40 125,165 160,105 S 225,40 262,52" fill="none" '
          f'stroke="{ORANGE}" stroke-width="2.6" stroke-dasharray="6 4"/>')
    b += arrow(58, 121, 258, 59, PURPLE, 2.8)
    b += T(12, 18, '이동 거리 = 주황 점선(실제 경로)의 길이', 11, ORANGE, 'start', 700)
    b += T(225, 150, '변위 = 보라 화살표', 11, PURPLE, 'middle', 700)
    return svg(320, 172, b)


def fig_track():
    b = f'<ellipse cx="150" cy="78" rx="118" ry="50" fill="none" stroke="#efc394" stroke-width="16"/>'
    b += f'<ellipse cx="150" cy="78" rx="118" ry="50" fill="none" stroke="#fff" stroke-width="1" stroke-dasharray="4 4"/>'
    b += line(150, 118, 150, 138, INK, 3)
    b += arrow(178, 28, 122, 28, INK, 2.2, 10)
    b += T(150, 74, '400 m 트랙 한 바퀴', 12, INK, weight=700) + T(150, 93, '출발점 = 도착점', 10.5, MUTED)
    b += T(150, 162, '이동 거리 400 m,  변위 0', 12, PURPLE, weight=700)
    return svg(300, 172, b)


def fig_accel_dir():
    b = ''
    panels = [('(가) 빨라지는 운동', 1, '속도와 가속도가 같은 방향'), ('(나) 느려지는 운동', -1, '속도와 가속도가 반대 방향')]
    for i, (title, d, desc) in enumerate(panels):
        ox = i * 330
        b += T(ox + 155, 16, title, 12.5, INK, weight=700)
        b += car(ox + 112, 60) + line(ox + 30, 92, ox + 290, 92, GRAY, 1.2)
        b += arrow(ox + 112, 36, ox + 202, 36, BLUE) + T(ox + 104, 41, '속도 ' + I('v'), 11.5, BLUE, 'end')
        if d > 0:
            b += arrow(ox + 112, 108, ox + 182, 108, GREEN)
        else:
            b += arrow(ox + 192, 108, ox + 122, 108, GREEN)
        b += T(ox + 104, 113, '가속도 ' + I('a'), 11.5, GREEN, 'end')
        b += T(ox + 155, 134, desc, 11, MUTED)
    return svg(640, 140, b)


def fig_ex1():
    b = line(40, 84, 520, 84, INK, 1.4)
    for i, m in enumerate(range(0, 50, 10)):
        x = 90 + 9 * m
        b += line(x, 80, x, 88, INK, 1.2) + T(x, 103, f'{m} m', 10.5)
    b += T(24, 88, '서', 12, MUTED, weight=700) + T(536, 88, '동', 12, MUTED, weight=700)
    b += f'<circle cx="90" cy="84" r="5" fill="{INK}"/>' + T(90, 68, '출발', 10.5, MUTED)
    b += arrow(90, 36, 450, 36, ORANGE, 2.6) + T(270, 27, '① 동쪽으로 40 m', 11.5, ORANGE, weight=700)
    b += arrow(450, 58, 360, 58, ORANGE, 2.6) + T(352, 62, '② 서쪽으로 10 m', 11.5, ORANGE, 'end', 700)
    b += f'<circle cx="360" cy="84" r="5" fill="{ORANGE}"/>'
    return svg(560, 110, b)


# ── 2. 운동 그래프 ─────────────────────────────────────────
def fig_graph_grid():
    cols = [100, 285, 470]
    heads = ['위치–시간 그래프', '속도–시간 그래프', '가속도–시간 그래프']
    foots = ['기울기 → 속도', '기울기 → 가속도,  넓이 → 변위', '넓이 → 속도 변화량']
    ylabs = [I('x'), I('v'), I('a')]
    b = ''
    for cx, hd, ft in zip(cols, heads, foots):
        b += T(cx + 85, 16, hd, 12, INK, weight=700) + T(cx + 85, 296, ft, 11, '#24386b', weight=700)
    b += T(48, 94, '등속', 12, INK, weight=700) + T(48, 111, '직선 운동', 12, INK, weight=700)
    b += T(48, 224, '등가속도', 12, INK, weight=700) + T(48, 241, '직선 운동', 12, INK, weight=700)
    for r, oy in enumerate([30, 160]):
        for c, ox in enumerate(cols):
            g = Graph(170, 115, (0, 1.15), (0, 1.1), I('t'), ylabs[c], ox, oy, L=22, R=16, Tm=18, B=18)
            if r == 0:
                if c == 0:
                    g.plot([(0, 0), (1, 0.9)]).note(0.62, 0.78, '기울기 일정', 10, MUTED, 'end')
                elif c == 1:
                    g.fill([(0, 0), (0, 0.55), (1, 0.55), (1, 0)], LBLUE).plot([(0, 0.55), (1, 0.55)])
                    g.note(0.5, 0.22, '넓이 = 변위', 10, BLUE)
                else:
                    g.plot([(0, 0.02), (1, 0.02)], BLUE, 3.4).note(0.5, 0.3, I('a') + ' = 0', 11, BLUE)
            else:
                if c == 0:
                    g.plot([(t / 20, 0.9 * (t / 20) ** 2) for t in range(21)]).note(0.25, 0.62, '점점 가팔라짐', 10, MUTED, 'start')
                elif c == 1:
                    g.fill([(0, 0), (1, 0.9), (1, 0)], LBLUE).plot([(0, 0), (1, 0.9)])
                    g.note(0.7, 0.18, '넓이 = 변위', 10, BLUE)
                else:
                    g.fill([(0, 0), (0, 0.55), (1, 0.55), (1, 0)], LGREEN).plot([(0, 0.55), (1, 0.55)])
                    g.note(0.5, 0.22, '넓이 = 속도 변화량', 9.5, GREEN)
            b += g.render()
    return svg(650, 304, b)


def fig_vt_area():
    g = Graph(340, 200, (0, 6.6), (-3, 5), I('t'), I('v'))
    g.fill([(0, 0), (0, 4), (4, 0)], LBLUE).fill([(4, 0), (6, -2), (6, 0)], LORANGE)
    g.plot([(0, 4), (6, -2)])
    g.note(1.2, 1.1, 'A', 15, BLUE, weight=700).note(5.35, -0.75, 'B', 13, ORANGE, weight=700)
    g.note(4.05, 0.4, '4', 11, INK, 'start')
    b = g.render()
    b += T(362, 48, 'A: 시간축 위쪽 → (+)방향으로 이동', 11.5, BLUE, 'start', 700)
    b += T(362, 74, 'B: 시간축 아래쪽 → (−)방향으로 이동', 11.5, ORANGE, 'start', 700)
    b += T(362, 112, '변위 = A의 넓이 − B의 넓이', 12, INK, 'start', 700)
    b += T(362, 137, '이동 거리 = A의 넓이 + B의 넓이', 12, INK, 'start', 700)
    b += T(362, 172, '4초일 때 ' + I('v') + ' = 0 → 운동 방향이 바뀐다', 11, MUTED, 'start')
    return svg(620, 200, b)


def fig_ex3():
    g = Graph(340, 190, (0, 8.9), (0, 7.3), I('t') + '(s)', I('v') + '(m/s)')
    g.plot([(0, 0), (2, 6), (6, 6), (8, 0)]).guide(2, 6).guide(6, 6, to_y=False)
    for t in (2, 4, 6, 8):
        g.xtick(t)
    g.ytick(6)
    return svg(340, 190, g.render())


def fig_ex4():
    g = Graph(340, 190, (0, 6.9), (0, 10), I('t') + '(s)', I('x') + '(m)')
    g.plot([(0, 0), (2, 8), (4, 8), (6, 0)]).guide(2, 8).guide(4, 8, to_y=False)
    for t in (2, 4, 6):
        g.xtick(t)
    g.ytick(8)
    return svg(340, 190, g.render())


# ── 3. 등가속도 운동 ───────────────────────────────────────
def fig_trapezoid():
    g = Graph(330, 215, (0, 1.3), (0, 1.1), I('t'), I('v'))
    g.fill([(0, 0), (0, 0.35), (1, 0.35), (1, 0)], LBLUE).fill([(0, 0.35), (1, 0.9), (1, 0.35)], LGREEN)
    g.plot([(0, 0.35), (1, 0.9)]).guide(1, 0.9)
    g.ytick(0.35, I('v') + '₀').ytick(0.9, I('v')).xtick(1, I('t'))
    g.note(0.5, 0.15, I('v') + '₀' + I('t'), 14, BLUE, weight=700)
    g.note(0.72, 0.46, '½' + I('at') + '²', 14, GREEN, weight=700)
    b = g.render()
    x = g.X(1.09)
    b += arrow(x, g.Y(0.62), x, g.Y(0.9) + 1, GREEN, 1.6, 8) + arrow(x, g.Y(0.62), x, g.Y(0.35) - 1, GREEN, 1.6, 8)
    b += T(x + 6, g.Y(0.62) + 4, I('at'), 13, GREEN, 'start', 700)
    b += T(360, 52, '기울기 = 가속도 ' + I('a'), 12, INK, 'start', 700)
    b += T(372, 76, '→ ' + I('v') + ' = ' + I('v') + '₀ + ' + I('at') + '   …… 식 ①', 12.5, '#24386b', 'start')
    b += T(360, 122, '넓이 = 변위 ' + I('s') + ' (직사각형 + 삼각형)', 12, INK, 'start', 700)
    b += T(372, 146, '→ ' + I('s') + ' = ' + I('v') + '₀' + I('t') + ' + ½' + I('at') + '²   …… 식 ②', 12.5, '#24386b', 'start')
    return svg(640, 215, b)


def fig_throw():
    g0, k, vs = 228, 7, 2.5
    pts = [(0, 120, 0, 20), (1, 120, 15, 10), (2, 190, 20, 0), (3, 260, 15, -10), (4, 260, 0, -20)]
    b = line(70, g0, 300, g0, GRAY, 1, '5 4') + T(306, g0 + 4, '던진 높이', 10.5, MUTED, 'start')
    b += arrow(150, 108, 168, 96, GRAY, 1.2, 7) + arrow(212, 96, 230, 108, GRAY, 1.2, 7)
    for t, x, h, v in pts:
        y = g0 - k * h
        if v > 0:
            b += arrow(x, y - 9, x, y - 9 - vs * v, BLUE, 2.6)
        elif v < 0:
            b += arrow(x, y + 9, x, y + 9 - vs * v, BLUE, 2.6)
        b += arrow(x + 17, y - 4, x + 17, y + 24, GREEN, 2.2, 9) + T(x + 24, y + 22, I('g'), 12, GREEN, 'start')
        b += f'<circle cx="{x}" cy="{y}" r="9" fill="{ORANGE}" stroke="{INK}" stroke-width="1.2"/>'
        if t == 2:
            b += T(x, y - 18, '2초 (최고점, ' + I('v') + ' = 0)', 11.5, INK, weight=700)
        else:
            b += T(x - 15, y + 4, f'{t}초', 11, INK, 'end', halo=True)
    b += arrow(330, 60, 330, 30, BLUE, 2.6) + T(344, 44, '속도: 1초마다 10 m/s씩 변한다', 11, BLUE, 'start', 700)
    b += arrow(330, 84, 330, 112, GREEN, 2.2, 9) + T(344, 102, '가속도 ' + I('g') + ': 항상 아래, 크기 일정', 11, GREEN, 'start', 700)
    b += T(344, 140, '처음 속도 20 m/s', 11, MUTED, 'start') + T(344, 158, I('g') + ' = 10 m/s²', 11, MUTED, 'start')
    b += T(240, 300, '※ 실제로는 한 연직선 위를 오르내린다. 보기 쉽게 옆으로 나누어 그렸다.', 10, MUTED)
    return svg(560, 306, b)


# ── 4. 힘과 뉴턴 운동 법칙 ─────────────────────────────────
def fig_force_sum():
    rows = [('같은 방향', [3, 5], [], '알짜힘 = 3 N + 5 N = 8 N (오른쪽)'),
            ('반대 방향', [8], [3], '알짜힘 = 8 N − 3 N = 5 N (오른쪽)'),
            ('크기가 같고 반대 방향', [5], [5], '알짜힘 = 0 → 힘의 평형')]
    b = ''
    for (label, rights, lefts, result), y in zip(rows, [36, 98, 160]):
        b += T(12, y + 4, label, 11, MUTED, 'start', 700)
        b += rect(230, y - 16, 44, 32, WOOD)
        offs = [-7, 7] if len(rights) == 2 else [0]
        for n, o in zip(rights, offs):
            b += arrow(274, y + o, 274 + 8 * n, y + o, RED, 2.4) + T(278 + 8 * n, y + o + 4, f'{n} N', 10.5, RED, 'start', 700)
        for n in lefts:
            b += arrow(230, y, 230 - 8 * n, y, RED, 2.4) + T(226 - 8 * n, y + 4, f'{n} N', 10.5, RED, 'end', 700)
        b += T(410, y + 5, result, 12, INK, 'start', 700)
    return svg(640, 186, b)


def stick(cx, feet, lean, color=INK):
    """기울어진 사람. lean = -1(뒤로) / +1(앞으로)"""
    hipx, hipy = cx + lean * 5, feet - 20
    nx, ny = cx + lean * 16, feet - 44
    hx, hy = cx + lean * 20, feet - 53
    return (line(cx - 5, feet, hipx, hipy, color, 3.2) + line(cx + 5, feet, hipx, hipy, color, 3.2)
            + line(hipx, hipy, nx, ny, color, 3.4)
            + line(cx + lean * 13, feet - 38, cx + lean * 26, feet - 28, color, 2.6)
            + f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="7.5" fill="{color}"/>')


def fig_bus():
    b = ''
    panels = [('(가) 갑자기 출발할 때 → 승객은 뒤로 쏠린다', -1, 1, False),
              ('(나) 갑자기 멈출 때 → 승객은 앞으로 쏠린다', 1, -1, True)]
    for i, (title, lean, ad, moving) in enumerate(panels):
        ox = i * 325
        b += rect(ox + 40, 44, 230, 84, '#ffe7a3', INK, 12, 1.4)
        b += rect(ox + 238, 54, 24, 36, '#cfe0ff', INK, 4, 1)
        b += rect(ox + 52, 54, 40, 30, '#cfe0ff', INK, 3, 1) + rect(ox + 188, 54, 40, 30, '#cfe0ff', INK, 3, 1)
        for wx in (85, 225):
            b += f'<circle cx="{ox + wx}" cy="128" r="13" fill="{INK}"/><circle cx="{ox + wx}" cy="128" r="5" fill="#fff"/>'
        b += line(ox + 10, 141, ox + 305, 141, GRAY, 1.2)
        cx = ox + 140
        b += line(cx, 120, cx, 75, GRAY, 1.4, '3 3') + f'<circle cx="{cx}" cy="67" r="7.5" fill="none" stroke="{GRAY}" stroke-dasharray="3 3"/>'
        b += stick(cx, 120, lean)
        if ad > 0:
            b += arrow(ox + 120, 28, ox + 200, 28, GREEN) + T(ox + 112, 33, '버스의 가속도', 11, GREEN, 'end', 700)
        else:
            b += arrow(ox + 200, 28, ox + 130, 28, GREEN) + T(ox + 208, 33, '버스의 가속도', 11, GREEN, 'start', 700)
        if moving:
            b += arrow(ox + 120, 160, ox + 200, 160, BLUE) + T(ox + 112, 165, '버스의 속도', 11, BLUE, 'end', 700)
        b += T(ox + 155, 188, title, 11.5, INK, weight=700)
    return svg(640, 196, b)


def fig_newton2():
    g1 = Graph(300, 190, (0, 1.2), (0, 1.05), '힘 ' + I('F'), '가속도 ' + I('a'))
    g1.plot([(0, 0), (1, 0.9)]).plot([(0, 0), (1, 0.45)], ORANGE)
    g1.note(1.02, 0.86, '질량 ' + I('m'), 11, BLUE, 'start', 700).note(1.02, 0.41, '질량 2' + I('m'), 11, ORANGE, 'start', 700)
    g2 = Graph(300, 190, (0, 1.3), (0, 1.05), '질량 ' + I('m'), '가속도 ' + I('a'), ox=330)
    g2.plot([(m / 100, 0.18 / (m / 100)) for m in range(20, 121, 4)])
    g2.note(0.55, 0.62, '질량이 2배 → 가속도 ½배', 10.5, MUTED, 'start')
    b = g1.render() + g2.render()
    b += T(150, 212, '(가) 질량이 같을 때: 가속도는 힘에 비례', 11.5, INK, weight=700)
    b += T(480, 212, '(나) 힘이 같을 때: 가속도는 질량에 반비례', 11.5, INK, weight=700)
    return svg(640, 220, b)


def fig_fbd():
    b = floor(60, 390, 176) + rect(175, 116, 100, 60, WOOD) + T(198, 141, '3 kg', 13, INK, weight=700)
    b += arrow(275, 146, 372, 146, RED, 2.8) + T(323, 136, '당기는 힘 12 N', 11, RED, weight=700)
    b += arrow(176, 170, 126, 170, RED, 2.8) + T(150, 204, '마찰력 2 N', 11, RED, weight=700)
    b += arrow(225, 146, 225, 224, RED, 2.8) + T(233, 220, '무게 30 N', 11, RED, 'start', 700)
    b += arrow(225, 116, 225, 40, RED, 2.8) + T(233, 52, '바닥이 떠받치는 힘 30 N', 11, RED, 'start', 700)
    b += T(420, 84, '수직 방향', 12, INK, 'start', 700) + T(420, 104, '30 N − 30 N = 0 (평형)', 12, INK, 'start')
    b += T(420, 140, '수평 방향', 12, INK, 'start', 700) + T(420, 160, '12 N − 2 N = 10 N', 12, INK, 'start')
    b += T(420, 192, '→ 알짜힘: 오른쪽으로 10 N', 12.5, RED, 'start', 700)
    return svg(640, 232, b)


# ── 5. 운동 법칙의 적용 ────────────────────────────────────
def fig_together():
    b = floor(20, 300, 120)
    b += rect(110, 68, 60, 52, LBLUE) + T(140, 92, 'A', 13, INK, weight=700) + T(140, 110, sb('m', 'A'), 12)
    b += rect(170, 58, 84, 62, LORANGE) + T(212, 86, 'B', 13, INK, weight=700) + T(212, 106, sb('m', 'B'), 12)
    b += arrow(38, 94, 108, 94, RED) + T(72, 86, I('F'), 14, RED, weight=700)
    b += f'<rect x="100" y="48" width="164" height="80" rx="8" fill="none" stroke="{MUTED}" stroke-width="1.4" stroke-dasharray="5 4"/>'
    b += arrow(150, 36, 214, 36, GREEN) + T(222, 41, I('a'), 13, GREEN, 'start', 700)
    b += T(160, 16, '① 전체를 한 물체로 보기', 12, INK, weight=700)
    b += T(160, 150, I('F') + ' = (' + sb('m', 'A') + ' + ' + sb('m', 'B') + ') ' + I('a') + '  → 가속도', 12.5, '#24386b', weight=700)
    b += floor(355, 630, 120)
    b += rect(480, 58, 84, 62, LORANGE) + T(522, 86, 'B', 13, INK, weight=700) + T(522, 106, sb('m', 'B'), 12)
    b += arrow(400, 90, 478, 90, RED) + T(438, 81, I('f'), 14, RED, weight=700)
    b += arrow(490, 36, 554, 36, GREEN) + T(562, 41, I('a'), 13, GREEN, 'start', 700)
    b += T(495, 16, '② B만 떼어 보기 (A가 B를 미는 힘 ' + I('f') + ')', 12, INK, weight=700)
    b += T(495, 150, I('f') + ' = ' + sb('m', 'B') + ' ' + I('a') + '  → 물체 사이의 힘', 12.5, '#24386b', weight=700)
    return svg(640, 160, b)


def fig_pulley(la, lb, forces=False, mass_b_label=None):
    b = rect(20, 110, 300, 9, '#c8ad8a', INK, 1, 1) + rect(34, 119, 9, 105, '#c8ad8a', INK, 1, 1)
    b += rect(296, 119, 9, 105, '#c8ad8a', INK, 1, 1) + line(10, 224, 460, 224, GRAY, 1.2)
    b += line(316, 112, 330, 100, INK, 2)
    b += '<circle cx="332" cy="98" r="12" fill="#e6e9f0" stroke="#1f2430" stroke-width="1.4"/><circle cx="332" cy="98" r="2.5" fill="#1f2430"/>'
    b += line(224, 86, 332, 86, INK, 1.3) + line(344, 98, 344, 160, INK, 1.3)
    b += rect(140, 70, 84, 40, LBLUE) + T(182, 95, la, 12.5, INK, weight=700)
    b += rect(322, 160, 44, 40, LORANGE) + T(344, 185, 'B', 12.5, INK, weight=700)
    b += T(374, 185, lb, 12.5, INK, 'start', 700)
    b += T(82, 104, '마찰 없는 수평면', 10, MUTED)
    if forces:
        b += arrow(226, 86, 292, 86, RED, 2.4) + T(259, 78, I('T'), 13, RED, weight=700)
        b += arrow(344, 158, 344, 122, RED, 2.4) + T(334, 146, I('T'), 13, RED, 'end', 700)
        b += arrow(344, 202, 344, 246, RED, 2.4) + T(352, 240, sb('m', 'B') + I('g'), 13, RED, 'start', 700)
        b += arrow(150, 56, 212, 56, GREEN, 2.2) + T(220, 61, I('a'), 13, GREEN, 'start', 700)
        b += arrow(410, 160, 410, 204, GREEN, 2.2) + T(418, 192, I('a'), 13, GREEN, 'start', 700)
    return svg(470, 252 if forces else 232, b)


def fig_blocks(blocks, force):
    """blocks: [(이름, 질량 표기, 폭, 높이, 색)]"""
    b = floor(20, 440, 100)
    x = 150
    for name, m, w, h, c in blocks:
        b += rect(x, 100 - h, w, h, c) + T(x + w / 2, 100 - h / 2 - 2, name, 13, INK, weight=700)
        b += T(x + w / 2, 100 - h / 2 + 15, m, 11)
        x += w
    b += arrow(66, 74, 148, 74, RED) + T(106, 64, force, 12, RED, weight=700)
    b += T(400, 118, '마찰 없음', 10, MUTED)
    return svg(460, 124, b)


def fig_stopping():
    b = rect(100, 8, 14, 14, '#f6b36b', 'none', 2) + T(120, 20, '반응 거리 (속력에 비례)', 11, INK, 'start', 700)
    b += rect(320, 8, 14, 14, '#e57373', 'none', 2) + T(340, 20, '제동 거리 (속력의 제곱에 비례)', 11, INK, 'start', 700)
    rows = [('속력 ' + I('v'), 1, 1), ('속력 2' + I('v'), 2, 4), ('속력 3' + I('v'), 3, 9)]
    for (lab, r, k), y in zip(rows, [42, 86, 130]):
        rw, kw = 24 * r, 30 * k
        b += T(90, y + 18, lab, 12, INK, 'end', 700)
        b += rect(100, y, rw, 26, '#f6b36b', 'none', 2) + rect(100 + rw, y, kw, 26, '#e57373', 'none', 2)
        b += T(100 + rw / 2, y + 18, f'×{r}', 10.5, INK, weight=700) + T(100 + rw + kw / 2, y + 18, f'×{k}', 10.5, '#fff', weight=700)
    b += T(320, 182, '반응 시간과 브레이크의 감속 정도가 같을 때, 속력에 따른 정지 거리 비교', 10.5, MUTED)
    return svg(640, 190, b)


# ── 단원 마무리 · 풀이 ─────────────────────────────────────
def fig_q2():
    g = Graph(340, 215, (0, 6.9), (-5, 9.5), I('t') + '(s)', I('v') + '(m/s)')
    g.plot([(0, 8), (6, -4)]).guide(6, -4)
    for t in (2, 4, 6):
        g.xtick(t, above=(t == 6))
    g.ytick(8).ytick(-4, '−4')
    return svg(340, 215, g.render())


def fig_q4():
    g = Graph(340, 200, (0, 6.9), (-3, 5.5), I('t') + '(s)', I('F') + '(N)')
    g.back.append(line(g.X(2), g.Y(4), g.X(2), g.Y(0), GRAY, 1, '4 3'))
    g.back.append(line(g.X(4), g.Y(0), g.X(4), g.Y(-2), GRAY, 1, '4 3'))
    g.back.append(line(g.X(6), g.Y(-2), g.X(6), g.Y(0), GRAY, 1, '4 3'))
    g.plot([(0, 4), (2, 4)], RED).plot([(2, 0.03), (4, 0.03)], RED, 3.4).plot([(4, -2), (6, -2)], RED)
    for t in (2, 4, 6):
        g.xtick(t, above=True)
    g.ytick(4).ytick(-2, '−2')
    return svg(340, 200, g.render())


def fig_sol_q4():
    g = Graph(320, 180, (0, 6.9), (0, 5.2), I('t') + '(s)', I('v') + '(m/s)')
    g.plot([(0, 0), (2, 4), (4, 4), (6, 2)]).guide(2, 4).guide(4, 4, to_y=False).guide(6, 2)
    for t in (2, 4, 6):
        g.xtick(t)
    g.ytick(4).ytick(2)
    return svg(320, 180, g.render())
