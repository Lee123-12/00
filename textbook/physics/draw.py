"""물리학 자습서 그림 도구 (SVG). 단원별 그림은 units/ 안의 각 단원 파일에 있다.

화살표 색 약속: 파랑 = 속도, 초록 = 가속도, 빨강 = 힘, 보라 = 변위, 주황 = 운동량, 청록 = 전기장
"""
import math

BLUE, RED, GREEN, INK, GRAY, ORANGE, PURPLE = (
    '#3d63b8', '#c63d3d', '#2f8a57', '#1f2430', '#8a94a6', '#d9822b', '#7b4fb3')
LBLUE, LGREEN, LORANGE, WOOD, MUTED = '#dbe6fb', '#d6efe0', '#fde3c8', '#efe2cf', '#5b6578'
TEAL = '#14837d'  # 전기장 (Ⅱ 단원)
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



# ── 여러 단원에서 함께 쓰는 그림 ──────────────────────────
def cover_art():
    xs, lens, ops = [10, 100, 205, 330, 480], [22, 34, 46, 60, 76], [0.22, 0.38, 0.55, 0.75, 1]
    b = ''.join(car(x, 112, LBLUE, o) for x, o in zip(xs, ops))
    b += ''.join(arrow(x + 10, 88, x + 10 + n, 88, BLUE, 2.6, opacity=o) for x, n, o in zip(xs, lens, ops))
    b += arrow(424, 124, 476, 124, RED, 3.2) + T(446, 114, I('F'), 15, RED)
    b += T(568, 92, I('v'), 15, BLUE)
    b += line(0, 144, 580, 144, INK, 1.6)
    b += T(290, 168, '같은 시간 간격으로 찍은 모습: 간격이 점점 넓어진다 → 속도가 커진다', 11, MUTED)
    return svg(580, 178, b)



def legend_arrow(color):
    return svg(44, 14, arrow(2, 7, 42, 7, color, 2.6, 10))



def stick(cx, feet, lean, color=INK):
    """기울어진 사람. lean = -1(뒤로) / +1(앞으로)"""
    hipx, hipy = cx + lean * 5, feet - 20
    nx, ny = cx + lean * 16, feet - 44
    hx, hy = cx + lean * 20, feet - 53
    return (line(cx - 5, feet, hipx, hipy, color, 3.2) + line(cx + 5, feet, hipx, hipy, color, 3.2)
            + line(hipx, hipy, nx, ny, color, 3.4)
            + line(cx + lean * 13, feet - 38, cx + lean * 26, feet - 28, color, 2.6)
            + f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="7.5" fill="{color}"/>')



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




# ── 회전·평형 그림용 도구 ─────────────────────────────────
def circle(cx, cy, r, fill='#fff', stroke=INK, sw=1.3, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def arc_arrow(cx, cy, r, a0, a1, color=PURPLE, w=2.4, head=10):
    """원호 화살표. 각도는 도 단위, 0° = 오른쪽, 각이 커지면 시계 방향(화면 좌표)."""
    rad = math.radians
    x0, y0 = cx + r * math.cos(rad(a0)), cy + r * math.sin(rad(a0))
    # 화살촉이 들어갈 만큼 호를 짧게 그린다
    sweep = 1 if a1 > a0 else 0
    back = math.degrees(head * 0.8 / r) * (1 if a1 > a0 else -1)
    xb, yb = cx + r * math.cos(rad(a1 - back)), cy + r * math.sin(rad(a1 - back))
    x1, y1 = cx + r * math.cos(rad(a1)), cy + r * math.sin(rad(a1))
    large = 1 if abs(a1 - a0) > 180 else 0
    path = (f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 {large} {sweep} {xb:.1f},{yb:.1f}" fill="none" '
            f'stroke="{color}" stroke-width="{w}"/>')
    return path + arrow(xb, yb, x1, y1, color, w, head)


def pivot(x, y, size=16, fill='#9aa7c2'):
    """받침점(삼각형). (x, y)가 꼭짓점."""
    return poly([(x, y), (x - size * 0.7, y + size), (x + size * 0.7, y + size)], fill, INK, 1.2)


def dim(x1, x2, y, label, color=MUTED, below=False, size=11):
    """가로 치수선: 양 끝 화살표 + 가운데 글자"""
    ty = y + 15 if below else y - 5
    return (arrow((x1 + x2) / 2, y, x1, y, color, 1.1, 7) + arrow((x1 + x2) / 2, y, x2, y, color, 1.1, 7)
            + line(x1, y - 5, x1, y + 5, color, 1) + line(x2, y - 5, x2, y + 5, color, 1)
            + T((x1 + x2) / 2, ty, label, size, color, weight=700))


def ceiling(x1, x2, y):
    hatch = ''.join(line(x, y, x + 8, y - 9, GRAY, 1) for x in range(int(x1), int(x2) - 6, 13))
    return line(x1, y, x2, y, INK, 1.6) + hatch


def plank(x1, x2, y, h=12, fill=WOOD):
    """수평 막대(판). y는 윗면."""
    return rect(x1, y, x2 - x1, h, fill, INK, 2, 1.2)
