"""생명과학 자습서 그림 도구 (SVG). 단원별 그림은 units/ 안의 각 단원 파일에 있다.

앞부분은 물리학·화학 자습서와 같은 공용 도구(글자, 선, 화살표, 그래프, 화학식 글자)이고,
뒷부분은 생명과학 그림 도구(세포와 세포 소기관, 상자 흐름도, 끌어낸 이름표, DNA 나선)이다.
"""
import math
import re

BLUE, RED, GREEN, INK, GRAY, ORANGE, PURPLE = (
    '#3d63b8', '#c63d3d', '#2f8a57', '#1f2430', '#8a94a6', '#d9822b', '#7b4fb3')
LBLUE, LGREEN, LORANGE, WOOD, MUTED = '#dbe6fb', '#d6efe0', '#fde3c8', '#efe2cf', '#5b6578'
TEAL = '#14837d'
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


def legend_arrow(color):
    return svg(44, 14, arrow(2, 7, 42, 7, color, 2.6, 10))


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


def dim(x1, x2, y, label, color=MUTED, below=False, size=11):
    """가로 치수선: 양 끝 화살표 + 가운데 글자"""
    ty = y + 15 if below else y - 5
    return (arrow((x1 + x2) / 2, y, x1, y, color, 1.1, 7) + arrow((x1 + x2) / 2, y, x2, y, color, 1.1, 7)
            + line(x1, y - 5, x1, y + 5, color, 1) + line(x2, y - 5, x2, y + 5, color, 1)
            + T((x1 + x2) / 2, ty, label, size, color, weight=700))


_GN = [0]


def _gid(prefix='cg'):
    """그러데이션·clipPath 이름. 책 한 권(body.html) 안에서 겹치지 않게 번호를 붙인다."""
    _GN[0] += 1
    return f'{prefix}{_GN[0]}'


def mix(c1, c2, t):
    """두 색을 t(0~1)만큼 섞는다."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{round(x + (y - x) * t):02x}' for x, y in zip(a, b))


# ── 화학식 글자 (SVG) ─────────────────────────────────────
_SUBNUM = re.compile(r'(?<=[A-Za-z\)\]])(\d+)')


def chs(f, size=12):
    """SVG 글자 속 화학식. 'H2O' → H₂O, 'SO4^2-' → 황산 이온, 'Na+' → 나트륨 이온.
    2가 이상의 전하는 ^ 뒤에 쓴다('Ca^2+'). 끝에 붙은 + 나 - 하나는 1가 전하로 본다."""
    base, charge = f, ''
    if '^' in f:
        base, charge = f.split('^', 1)
    elif len(f) > 1 and f[-1] in '+-':
        base, charge = f[:-1], f[-1]
    charge = charge.replace('-', '−')
    d, up = size * 0.3, size * 0.4
    parts = _SUBNUM.split(base)
    out, shift = '', 0.0
    for k, p in enumerate(parts):
        if not p:
            continue
        if k % 2:
            out += f'<tspan dy="{d - shift:.1f}" font-size="0.72em">{p}</tspan>'
            shift = d
        elif shift:
            out += f'<tspan dy="{-shift:.1f}">{p}</tspan>'
            shift = 0.0
        else:
            out += p
    if charge:
        out += f'<tspan dy="{-up - shift:.1f}" font-size="0.7em">{charge}</tspan>'
        shift = -up
    if shift:
        out += f'<tspan dy="{-shift:.1f}">​</tspan>'
    return out


def sci_t(m, e, size=11):
    """그림 글자 속 m×10^e (size = 그 글자의 크기)"""
    e = str(e).replace('-', '−')
    return f'{m}×10<tspan dy="-{size * 0.4:.1f}" font-size="{size * 0.72:.1f}">{e}</tspan><tspan dy="{size * 0.4:.1f}">​</tspan>'




# ── 생명과학 그림 도구 ────────────────────────────────────
# 세포 그림의 색 약속 (채움, 테두리)
CYTO = '#fbf5e6'                      # 세포질
MEMB = '#6b5b45'                      # 세포막
NUC = ('#e7def5', PURPLE)             # 핵 (연보라)
MITO = ('#fde3c8', '#c46a1c')         # 미토콘드리아 (연주황)
CHLO = ('#cfeccd', GREEN)             # 엽록체 (연초록)
WALL = ('#e2edc9', '#6f8f3a')         # 세포벽
VAC = ('#e6f0fb', '#7f9cc4')          # 액포
ER = ('#f6dce8', '#b9709a')           # 소포체 (연분홍)
GOLGI = ('#fbecb0', '#b8901c')        # 골지체 (연노랑)
RIBO = '#6d5a8c'                      # 리보솜 (진한 점)
LPURPLE, LRED, LGRAY, LYELLOW = '#ece4f7', '#f9dede', '#eef0f4', '#fff4cc'


def ellipse(cx, cy, rx, ry, fill='#fff', stroke=INK, sw=1.3, rot=0, dash=None, extra=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    t = f' transform="rotate({rot} {cx:.1f} {cy:.1f})"' if rot else ''
    return (f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d}{t}{extra}/>')


def path(d, fill='none', stroke=INK, sw=1.4, dash=None, extra=''):
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    return (f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round" stroke-linecap="round"{ds}{extra}/>')


def group(body, x=0, y=0, s=1, rot=0):
    """묶음을 옮기고(x, y) 키우고(s) 돌린다(rot, 도)."""
    t = f'translate({x:.1f} {y:.1f})'
    if rot:
        t += f' rotate({rot})'
    if s != 1:
        t += f' scale({s})'
    return f'<g transform="{t}">{body}</g>'


def blob(cx, cy, r, k=7, amp=0.12, seed=1, fill=CYTO, stroke=MEMB, sw=1.6):
    """울퉁불퉁한 닫힌 곡선 (아메바, 대식세포, 세포 덩어리). k = 물결 수, amp = 굴곡 비율"""
    pts = []
    n = 48
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + amp * math.sin(k * a + seed) + amp * 0.5 * math.sin((k + 3) * a + 2 * seed))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return smooth(pts, fill, stroke, sw)


def smooth(pts, fill='none', stroke=INK, sw=1.4, closed=True, dash=None):
    """점들을 부드러운 곡선(Catmull-Rom → 베지어)으로 잇는다."""
    n = len(pts)
    if n < 3:
        return ''
    P = pts + pts[:3] if closed else [pts[0]] + pts + [pts[-1]]
    d = f'M{P[1][0]:.1f},{P[1][1]:.1f}' if closed else f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    rng = range(n) if closed else range(len(P) - 3)
    for i in rng:
        p0, p1, p2, p3 = P[i], P[i + 1], P[i + 2], P[i + 3]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    if closed:
        d += 'Z'
    return path(d, fill, stroke, sw, dash)


def nucleus(cx, cy, rx, ry=None, chromatin=True):
    """핵: 연보라 타원 + 진한 인 + 염색질 점"""
    ry = ry or rx
    out = ellipse(cx, cy, rx, ry, NUC[0], NUC[1], 1.4)
    out += ellipse(cx + rx * 0.22, cy - ry * 0.12, rx * 0.3, ry * 0.3, '#b9a3de', 'none', 0)
    if chromatin:
        for dx, dy in ((-0.5, 0.25), (-0.15, 0.5), (0.35, 0.42), (-0.45, -0.35), (0.05, -0.55)):
            out += circle(cx + dx * rx, cy + dy * ry, max(0.9, rx * 0.06), '#9b85c8', 'none', 0)
    return out


def mito(cx, cy, l=34, w=16, rot=0):
    """미토콘드리아: 바깥 막 + 안쪽 주름(크리스타)"""
    s = MITO[1]
    body = ellipse(0, 0, l / 2, w / 2, MITO[0], s, 1.3)
    n = 5
    d = f'M{-l / 2 + 4:.1f},0'
    for i in range(n):
        x = -l / 2 + 4 + (l - 8) * (i + 0.5) / n
        yy = (w / 2 - 2.5) * (1 if i % 2 == 0 else -1)
        d += f' L{x:.1f},{yy:.1f}'
    d += f' L{l / 2 - 4:.1f},0'
    body += path(d, 'none', s, 1.0)
    return group(body, cx, cy, 1, rot)


def chloro(cx, cy, l=36, w=18, rot=0):
    """엽록체: 초록 타원 + 그라나(겹친 원반)"""
    body = ellipse(0, 0, l / 2, w / 2, CHLO[0], CHLO[1], 1.3)
    for k in (-0.28, 0.02, 0.32):
        x = k * l
        for j in range(3):
            body += rect(f'{x - 3.6:.1f}', f'{-4.5 + j * 3:.1f}', 7.2, 2.2, '#5fae6a', 'none', 0.6, 0)
    body += line(-l * 0.3, 0, l * 0.32, 0, '#5fae6a', 0.8)
    return group(body, cx, cy, 1, rot)


def membrane_path(d, fill, stroke, w=5.0):
    """납작한 주머니(소포체, 골지체): 굵은 진한 선 위에 가는 밝은 선을 겹친다."""
    return path(d, 'none', stroke, w) + path(d, 'none', fill, w - 2.2)


def golgi(cx, cy, w=36, rot=0, n=4):
    """골지체: 휘어진 납작한 주머니 여러 겹 + 작은 주머니(소낭)"""
    b = ''
    for i in range(n):
        y = (i - (n - 1) / 2) * 5.4
        ww = w * (1 - 0.1 * abs(i - (n - 1) / 2))
        b += membrane_path(f'M{-ww / 2:.1f},{y + 3:.1f} Q0,{y - 5:.1f} {ww / 2:.1f},{y + 3:.1f}', GOLGI[0], GOLGI[1], 4.4)
    for dx, dy in ((-w / 2 - 5, 6), (w / 2 + 5, 7), (w / 2 + 3, -6)):
        b += circle(dx, dy, 2.6, GOLGI[0], GOLGI[1], 1)
    return group(b, cx, cy, 1, rot)


def er(cx, cy, radii, a0, a1, ribo=True):
    """소포체: 핵을 둘러싼 겹겹의 막(반지름 radii, 각도 a0~a1). ribo=True면 리보솜이 붙은 거친면 소포체"""
    b = ''
    for k, r in enumerate(radii):
        pts = []
        for i in range(13):
            a = math.radians(a0 + (a1 - a0) * i / 12)
            rr = r + 2.2 * math.sin(i * 1.7 + k)
            pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
        d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}' + ''.join(f' L{x:.1f},{y:.1f}' for x, y in pts[1:])
        b += membrane_path(d, ER[0], ER[1], 4.6)
        if ribo:
            for x, y in pts[1::2]:
                b += circle(x + 2.4 * math.cos(math.atan2(y - cy, x - cx)), y + 2.4 * math.sin(math.atan2(y - cy, x - cx)),
                            1.1, RIBO, 'none', 0)
    return b


def ribosomes(pts, r=1.3):
    return ''.join(circle(x, y, r, RIBO, 'none', 0) for x, y in pts)


def animal_cell(cx, cy, rx=70, ry=52, seed=2, organelles=True):
    """동물 세포 모식도: 세포막, 세포질, 핵, 미토콘드리아"""
    out = smooth([(cx + rx * (1 + 0.05 * math.sin(3 * a + seed)) * math.cos(a),
                   cy + ry * (1 + 0.05 * math.sin(3 * a + seed)) * math.sin(a))
                  for a in [2 * math.pi * i / 40 for i in range(40)]], CYTO, MEMB, 1.8)
    out += nucleus(cx - rx * 0.12, cy + ry * 0.02, rx * 0.3, ry * 0.36)
    if organelles:
        out += mito(cx + rx * 0.5, cy - ry * 0.38, rx * 0.36, ry * 0.22, 20)
        out += mito(cx + rx * 0.42, cy + ry * 0.48, rx * 0.32, ry * 0.2, -15)
        out += mito(cx - rx * 0.62, cy - ry * 0.46, rx * 0.3, ry * 0.19, -30)
    return out


def plant_cell(x, y, w=150, h=104, organelles=True):
    """식물 세포 모식도: 세포벽, 세포막, 큰 액포, 핵, 엽록체, 미토콘드리아"""
    out = rect(x, y, w, h, WALL[0], WALL[1], 6, 1.6)
    out += rect(x + 5, y + 5, w - 10, h - 10, CYTO, MEMB, 4, 1.4)
    out += rect(x + w * 0.3, y + h * 0.18, w * 0.6, h * 0.62, VAC[0], VAC[1], 14, 1.1)
    out += nucleus(x + w * 0.16, y + h * 0.3, w * 0.09, h * 0.12)
    if organelles:
        out += chloro(x + w * 0.15, y + h * 0.72, w * 0.17, h * 0.15, -10)
        out += chloro(x + w * 0.52, y + h * 0.9, w * 0.17, h * 0.1, 0)
        out += chloro(x + w * 0.84, y + h * 0.1, w * 0.15, h * 0.09, 0)
        out += mito(x + w * 0.92, y + h * 0.55, w * 0.11, h * 0.09, 80)
    return out


def callout(px, py, tx, ty, text, size=11, color=INK, anchor=None, dot=True, lc=GRAY, weight=400):
    """그림 속 한 점(px, py)에서 이름표(tx, ty)까지 가는 선과 이름. anchor를 비우면 선 방향으로 정한다."""
    if anchor is None:
        anchor = 'start' if tx >= px else 'end'
    gap = 3 if anchor == 'start' else -3 if anchor == 'end' else 0
    d = circle(px, py, 1.8, lc, 'none', 0) if dot else ''
    return line(px, py, tx, ty, lc, 0.9) + d + T(tx + gap, ty + size * 0.35, text, size, color, anchor, weight)


def node(x, y, w, h, text, fill='#fff', stroke=MUTED, color=INK, size=11.5, weight=700, rx=6, sw=1.3, sub=None,
         subsize=9.5, subcolor=MUTED):
    """흐름도의 상자 하나. text에 '|'를 넣으면 줄을 바꾼다. sub = 아래 작은 글자."""
    out = rect(f'{x:.1f}', f'{y:.1f}', w, h, fill, stroke, rx, sw)
    lines = text.split('|')
    extra = 1 if sub else 0
    n = len(lines) + extra
    lh = size * 1.3
    y0 = y + h / 2 - (n - 1) * lh / 2 + size * 0.36
    for i, s in enumerate(lines):
        out += T(x + w / 2, y0 + i * lh, s, size, color, 'middle', weight)
    if sub:
        out += T(x + w / 2, y0 + len(lines) * lh, sub, subsize, subcolor)
    return out


def helix(x0, y0, length, amp=14, turns=2.0, colors=(BLUE, RED), rungs=True, vertical=False, w=2.6):
    """DNA 이중 나선 (단순 모형). 두 가닥 = colors, 사이의 가로대 = 염기쌍"""
    n = 80
    a_pts, b_pts = [], []
    for i in range(n + 1):
        t = i / n
        ph = 2 * math.pi * turns * t
        u = x0 + length * t if not vertical else x0 + amp * math.sin(ph)
        v = y0 + amp * math.sin(ph) if not vertical else y0 + length * t
        u2 = x0 + length * t if not vertical else x0 - amp * math.sin(ph)
        v2 = y0 - amp * math.sin(ph) if not vertical else y0 + length * t
        a_pts.append((u, v))
        b_pts.append((u2, v2))
    out = ''
    if rungs:
        m = int(turns * 10)
        for k in range(1, m):
            t = k / m
            ph = 2 * math.pi * turns * t
            if vertical:
                yy = y0 + length * t
                out += line(x0 + amp * math.sin(ph), yy, x0 - amp * math.sin(ph), yy, '#b8c0cf', 1.6)
            else:
                xx = x0 + length * t
                out += line(xx, y0 + amp * math.sin(ph), xx, y0 - amp * math.sin(ph), '#b8c0cf', 1.6)

    def pl(pts, c):
        p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
        return f'<polyline points="{p}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    return out + pl(a_pts, colors[0]) + pl(b_pts, colors[1])


def neuron_icon(x, y, s=1.0, color=PURPLE):
    """표지·범례용 작은 뉴런 (가지 돌기, 신경 세포체, 축삭 돌기, 말이집)"""
    b = ''
    for a in (150, 185, 215, 250, 120):
        r = math.radians(a)
        x1, y1 = 16 * math.cos(r), 16 * math.sin(r)
        x2, y2 = 34 * math.cos(r), 34 * math.sin(r)
        b += line(x1, y1, x2, y2, color, 2.2)
        b += line(x2, y2, x2 + 8 * math.cos(r + 0.6), y2 + 8 * math.sin(r + 0.6), color, 1.6)
        b += line(x2, y2, x2 + 8 * math.cos(r - 0.6), y2 + 8 * math.sin(r - 0.6), color, 1.6)
    b += circle(0, 0, 15, '#e9e0f6', color, 2)
    b += circle(1, -1, 5.5, '#b9a3de', 'none', 0)
    b += line(15, 0, 150, 0, color, 2.4)
    for k in range(4):
        b += rect(f'{30 + k * 28:.1f}', -5, 22, 10, '#fff', color, 5, 1.4)
    for a in (-35, 0, 35):
        r = math.radians(a)
        b += line(150, 0, 150 + 18 * math.cos(r), 18 * math.sin(r), color, 1.8)
        b += circle(150 + 21 * math.cos(r), 21 * math.sin(r), 3.4, color, 'none', 0)
    return group(b, x, y, s)


def leaf_icon(x, y, s=1.0):
    """표지용 잎"""
    b = path('M0,0 C18,-30 60,-34 84,-6 C60,22 20,22 0,0Z', '#bfe3c2', GREEN, 1.8)
    b += path('M0,0 C28,-6 56,-8 82,-6', 'none', GREEN, 1.4)
    for k in (18, 38, 58):
        b += path(f'M{k},{-4 - k * 0.04:.1f} L{k + 12},{-18 + k * 0.05:.1f}', 'none', GREEN, 1)
        b += path(f'M{k},{-4 - k * 0.04:.1f} L{k + 12},{8 - k * 0.04:.1f}', 'none', GREEN, 1)
    b += path('M0,0 L-14,10', 'none', GREEN, 2)
    return group(b, x, y, s)


def cover_art():
    """표지: 세포, DNA, 뉴런, 잎"""
    b = animal_cell(84, 78, 72, 54)
    b += helix(184, 78, 140, 22, 2.0, (BLUE, RED))
    b += neuron_icon(392, 74, 0.9)
    b += leaf_icon(584, 96, 1.0)
    b += T(84, 160, '세포', 12, MUTED) + T(254, 160, 'DNA', 12, MUTED)
    b += T(462, 160, '신경 세포', 12, MUTED) + T(626, 160, '생태계', 12, MUTED)
    return svg(680, 170, b)


def legend_icon(kind):
    """'이 책의 구성' 쪽 범례 아이콘"""
    if kind == 'nucleus':
        return svg(26, 22, nucleus(13, 11, 10, 8))
    if kind == 'mito':
        return svg(36, 20, mito(18, 10, 32, 15))
    if kind == 'chloro':
        return svg(38, 22, chloro(19, 11, 34, 17))
    if kind == 'cell':
        return svg(30, 22, ellipse(15, 11, 13, 9, CYTO, MEMB, 1.6))
    raise KeyError(kind)


def legend_arrow2(color, sign=''):
    """범례: 색 화살표 (+/− 표시를 붙일 수 있다)"""
    s = T(22, 6, sign, 10, color, weight=700) if sign else ''
    return svg(44, 16, arrow(2, 10, 42, 10, color, 2.4, 9) + s)
