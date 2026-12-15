"""화학 자습서 그림 도구 (SVG). 단원별 그림은 units/ 안의 각 단원 파일에 있다.

앞부분은 물리학 자습서와 같은 공용 도구(글자, 선, 화살표, 그래프)이고,
뒷부분은 화학 그림 도구(원자 공 모형, 결합 막대, 이온, 화학식 글자, 주기율표)이다.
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


# ── 화학 그림 도구 ────────────────────────────────────────

# 분자 모형의 원자 색: 과학 교재에서 흔히 쓰는 관례(CPK 색)를 따른다. (채움, 테두리, 글자)
ATOM = {
    'H': ('#f4f5f8', '#9aa3b5', INK),
    'C': ('#555b69', '#2f333d', '#fff'),
    'N': ('#4a78d8', '#2c4f9c', '#fff'),
    'O': ('#e2463f', '#a02a25', '#fff'),
    'F': ('#9bd36b', '#5d9136', INK),
    'Cl': ('#3fae5a', '#287a3c', '#fff'),
    'S': ('#efc63a', '#a8861a', INK),
    'P': ('#f08a33', '#a85b17', '#fff'),
    'B': ('#f3a6a0', '#b06a64', INK),
    'Be': ('#b9d46a', '#7c9437', INK),
    'Li': ('#b88ae0', '#7a52a6', '#fff'),
    'Na': ('#9b6ad0', '#64418f', '#fff'),
    'K': ('#8a55c4', '#5b3488', '#fff'),
    'Mg': ('#2f9a6e', '#1f6a4b', '#fff'),
    'Ca': ('#7f8b99', '#545e6b', '#fff'),
    'I': ('#8e5bb5', '#5e3780', '#fff'),
    'X': ('#c9ced8', '#8a94a6', INK),
}
CATION, ANION = ('#f7d4d4', '#c63d3d'), ('#d6e2fa', '#3d63b8')   # 양이온 = 연한 빨강, 음이온 = 연한 파랑
METAL, METALLOID, NONMETAL = LORANGE, LGREEN, LBLUE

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


def ball(cx, cy, r, el, label=True, op=1, size=None):
    """원자 공 모형. 왼쪽 위에서 빛이 비치는 것처럼 명암을 넣는다."""
    fill, stroke, tc = ATOM.get(el, ATOM['X'])
    gid = _gid()
    g = (f'<defs><radialGradient id="{gid}" cx="0.4" cy="0.36" r="0.68" fx="0.32" fy="0.27">'
         f'<stop offset="0" stop-color="{mix(fill, "#ffffff", 0.62)}"/>'
         f'<stop offset="0.6" stop-color="{fill}"/>'
         f'<stop offset="1" stop-color="{mix(fill, "#000000", 0.14)}"/></radialGradient></defs>')
    c = f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="url(#{gid})" stroke="{stroke}" stroke-width="1"/>'
    fs = size or round(r * 0.92, 1)
    t = T(cx, cy + fs * 0.36, el, fs, tc, weight=700) if label else ''
    return f'<g opacity="{op}">{g}{c}{t}</g>'


def bond(x1, y1, x2, y2, order=1, w=4.0, color='#c3c9d4', edge='#6b7385'):
    """공 막대 모형의 결합 막대. order = 2, 3이면 2중·3중 결합"""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    px, py = -dy / L, dx / L
    offs = {1: [0], 2: [-0.85 * w, 0.85 * w], 3: [-1.3 * w, 0, 1.3 * w]}[order]
    out = ''
    for o in offs:
        a, b, c, d = x1 + px * o, y1 + py * o, x2 + px * o, y2 + py * o
        out += (f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{edge}" '
                f'stroke-width="{w + 1.6}" stroke-linecap="round"/>'
                f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{c:.1f}" y2="{d:.1f}" stroke="{color}" '
                f'stroke-width="{w}" stroke-linecap="round"/>')
    return out


def ion(cx, cy, r, sign='+', label=None, size=None):
    """이온: 양이온 = 연한 빨강 원, 음이온 = 연한 파랑 원. label이 없으면 부호만 적는다."""
    fill, stroke = CATION if sign == '+' else ANION
    fs = size or round(r * 0.85, 1)
    s = label if label is not None else ('+' if sign == '+' else '−')
    return circle(cx, cy, r, fill, stroke, 1.3) + T(cx, cy + fs * 0.36, s, fs, stroke, weight=700)


def proj(p, yaw=20, pitch=15):
    """3차원 좌표 (x, 위쪽 y, 보는 사람 쪽 z)를 돌려서 (화면 x, 화면 y 방향 위쪽 +, 깊이)로 바꾼다."""
    x, y, z = p
    a, b = math.radians(yaw), math.radians(pitch)
    x1, z1 = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
    y2, z2 = y * math.cos(b) - z1 * math.sin(b), y * math.sin(b) + z1 * math.cos(b)
    return x1, y2, z2


def mol(atoms, bonds, cx, cy, s, yaw=0, pitch=20, w=4.0, label=True):
    """공 막대 모형 분자. atoms = [(원소, (x, y, z), 반지름)], bonds = [(i, j, 결합 차수)]
    s = 결합 길이 1의 화면 크기. 결합 막대를 먼저 모두 그리고, 원자는 먼 것부터 그린다
    (막대는 공 사이에서만 보인다). 다른 원자 뒤에 숨은 원자와 아주 작은 원자는 기호를 적지 않는다."""
    P = []
    for el, p, r in atoms:
        x, y, z = proj(p, yaw, pitch)
        P.append((cx + s * x, cy - s * y, z))
    out = ''.join(bond(P[i][0], P[i][1], P[j][0], P[j][1], order, w) for i, j, order in bonds)
    items = [(z, ball(x, y, r, el, False)) for (el, _, r), (x, y, z) in zip(atoms, P)]
    out += ''.join(s for _, s in sorted(items, key=lambda t: t[0]))
    if label:
        for k, ((el, _, r), (x, y, z)) in enumerate(zip(atoms, P)):
            hidden = any(z2 > z and math.hypot(x2 - x, y2 - y) < r2 * 0.9
                         for m, ((_, _, r2), (x2, y2, z2)) in enumerate(zip(atoms, P)) if m != k)
            if not hidden and r >= 6.5:
                fs = round(r * 0.92, 1)
                out += T(x, y + fs * 0.36, el, fs, ATOM.get(el, ATOM['X'])[2], weight=700)
    return out


# 대표 분자 모양 (결합 길이 1 기준 좌표)
def _ring(n, y, rad, start=90):
    return [(rad * math.cos(math.radians(start + 360 * k / n)), y, rad * math.sin(math.radians(start + 360 * k / n)))
            for k in range(n)]


def shape_atoms(kind, start=300):
    """'linear'(CO₂), 'bent'(H₂O), 'pyramid'(NH₃), 'tetra'(CH₄), 'planar'(BF₃) 의 원자 좌표.
    start = 아래쪽 세 원자가 놓이는 방위각(90이면 하나가 보는 사람 쪽 가운데)"""
    if kind == 'linear':
        return [(0, 0, 0), (-1, 0, 0), (1, 0, 0)]
    if kind == 'bent':
        h = math.radians(104.5 / 2)
        return [(0, 0, 0), (-math.sin(h), -math.cos(h), 0), (math.sin(h), -math.cos(h), 0)]
    if kind == 'pyramid':
        return [(0, 0, 0)] + _ring(3, -0.38, math.sqrt(1 - 0.38 ** 2), start)
    if kind == 'tetra':
        return [(0, 0, 0), (0, 1, 0)] + _ring(3, -1 / 3, math.sqrt(8) / 3, start)
    if kind == 'planar':
        return [(0, 0, 0)] + [(math.cos(math.radians(a)), math.sin(math.radians(a)), 0) for a in (90, 210, 330)]
    raise KeyError(kind)


# 작은 분자 모형. 'fill' = 원자가 겹친 채움 모형(반응식 그림용), 'stick' = 공 막대 모형(분자 모양 그림용)
_RAD = {'fill': {'H': 0.44, 'C': 0.6, 'N': 0.58, 'O': 0.57, 'F': 0.55, 'Cl': 0.7, 'S': 0.7, 'Na': 0.72},
        'stick': {'H': 0.21, 'C': 0.32, 'N': 0.31, 'O': 0.3, 'F': 0.29, 'Cl': 0.38, 'S': 0.38, 'Na': 0.4}}


def _model_spec(name, start):
    lin2 = [(-0.5, 0, 0), (0.5, 0, 0)]
    a = math.radians(58.5)
    table = {
        'H2': (['H', 'H'], [(0, 1, 1)], lin2),
        'N2': (['N', 'N'], [(0, 1, 3)], lin2),
        'O2': (['O', 'O'], [(0, 1, 2)], lin2),
        'Cl2': (['Cl', 'Cl'], [(0, 1, 1)], lin2),
        'HCl': (['H', 'Cl'], [(0, 1, 1)], [(-0.55, 0, 0), (0.55, 0, 0)]),
        'CO': (['C', 'O'], [(0, 1, 3)], lin2),
        'ClO': (['Cl', 'O'], [(0, 1, 1)], [(-0.55, 0, 0), (0.55, 0, 0)]),
        'CO2': (['C', 'O', 'O'], [(0, 1, 2), (0, 2, 2)], shape_atoms('linear')),
        'H2O': (['O', 'H', 'H'], [(0, 1, 1), (0, 2, 1)], shape_atoms('bent')),
        'NH3': (['N', 'H', 'H', 'H'], [(0, k, 1) for k in (1, 2, 3)], shape_atoms('pyramid', start)),
        'CH4': (['C', 'H', 'H', 'H', 'H'], [(0, k, 1) for k in (1, 2, 3, 4)], shape_atoms('tetra', start)),
        'O3': (['O', 'O', 'O'], [(0, 1, 2), (0, 2, 1)],
               [(0, 0.3, 0), (-math.sin(a), 0.3 - math.cos(a), 0), (math.sin(a), 0.3 - math.cos(a), 0)]),
    }
    return table[name]


def model(name, cx, cy, s=24, style='fill', yaw=0, pitch=20, label=True, start=None):
    """작은 분자 모형. name = 'H2', 'N2', 'O2', 'Cl2', 'HCl', 'CO', 'CO2', 'H2O', 'NH3', 'CH4', 'O3', 'ClO'
    s = 결합 길이(화면 크기). 채움 모형은 결합 막대를 그리지 않는다."""
    if start is None:
        start = 90 if style == 'fill' else 300
    els, bonds_, pts = _model_spec(name, start)
    R = _RAD[style]
    atoms = [(el, p, round(R[el] * s, 1)) for el, p in zip(els, pts)]
    return mol(atoms, bonds_ if style == 'stick' else [], cx, cy, s, yaw, pitch, max(2.2, s * 0.09), label)


def atom_ball(cx, cy, el, s=24, style='fill', label=True):
    """원자 하나(Cl 원자, O 원자 등)를 model()과 같은 크기로 그린다."""
    return ball(cx, cy, round(_RAD[style][el] * s, 1), el, label)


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


def eq_t(f, state='', size=12, coef=''):
    """그림 글자 속 반응식의 한 항: 계수(초록 굵게) + 화학식 + 상태 기호(작고 흐리게)"""
    c = f'<tspan fill="{GREEN}" font-weight="700">{coef}</tspan>' if coef else ''
    s = f'<tspan font-size="{size * 0.66:.1f}" fill="{MUTED}">({state})</tspan>' if state else ''
    return c + chs(f, size) + s


# ── 여러 단원에서 함께 쓰는 그림 ──────────────────────────
def cover_art():
    """표지: 네 가지 분자 모양"""
    b = ''
    specs = [
        (78, 82, 'linear', ['C', 'O', 'O'], [(0, 1, 2), (0, 2, 2)], 'CO2', '직선형'),
        (226, 66, 'bent', ['O', 'H', 'H'], [(0, 1, 1), (0, 2, 1)], 'H2O', '굽은 형'),
        (370, 62, 'pyramid', ['N', 'H', 'H', 'H'], [(0, 1, 1), (0, 2, 1), (0, 3, 1)], 'NH3', '삼각뿔형'),
        (512, 74, 'tetra', ['C', 'H', 'H', 'H', 'H'], [(0, k, 1) for k in range(1, 5)], 'CH4', '정사면체형'),
    ]
    R = {'C': 18, 'O': 17, 'N': 17, 'H': 11}
    for x, y, kind, els, bonds_, f, name in specs:
        atoms = [(el, p, R[el]) for el, p in zip(els, shape_atoms(kind))]
        b += mol(atoms, bonds_, x, y, 56 if kind != 'linear' else 50, 0, 20, 5)
        b += T(x, 158, chs(f, 15), 15, INK, weight=700)
        b += T(x, 178, name, 11.5, MUTED)
    return svg(590, 186, b)


def legend_atom(el, r=9.5):
    return svg(2 * r + 4, 2 * r + 4, ball(r + 2, r + 2, r, el))


def legend_ion(sign, r=9.5):
    return svg(2 * r + 4, 2 * r + 4, ion(r + 2, r + 2, r, sign))


# 1~20번 원소: (원자 번호, 기호, 이름, 원자량, 족, 주기, 종류 m 금속 / s 준금속 / n 비금속)
ELEMENTS = [
    (1, 'H', '수소', '1', 1, 1, 'n'), (2, 'He', '헬륨', '4', 18, 1, 'n'),
    (3, 'Li', '리튬', '7', 1, 2, 'm'), (4, 'Be', '베릴륨', '9', 2, 2, 'm'), (5, 'B', '붕소', '11', 13, 2, 's'),
    (6, 'C', '탄소', '12', 14, 2, 'n'), (7, 'N', '질소', '14', 15, 2, 'n'), (8, 'O', '산소', '16', 16, 2, 'n'),
    (9, 'F', '플루오린', '19', 17, 2, 'n'), (10, 'Ne', '네온', '20', 18, 2, 'n'),
    (11, 'Na', '나트륨', '23', 1, 3, 'm'), (12, 'Mg', '마그네슘', '24', 2, 3, 'm'), (13, 'Al', '알루미늄', '27', 13, 3, 'm'),
    (14, 'Si', '규소', '28', 14, 3, 's'), (15, 'P', '인', '31', 15, 3, 'n'), (16, 'S', '황', '32', 16, 3, 'n'),
    (17, 'Cl', '염소', '35.5', 17, 3, 'n'), (18, 'Ar', '아르곤', '40', 18, 3, 'n'),
    (19, 'K', '칼륨', '39', 1, 4, 'm'), (20, 'Ca', '칼슘', '40', 2, 4, 'm'),
]
KIND_FILL = {'m': METAL, 's': METALLOID, 'n': NONMETAL}


def _pt_cell(x, y, w, h, z, sym, name, mass, kind, big=False):
    k = 1.5 if big else 1
    return (rect(x, y, w, h, KIND_FILL[kind], '#9aa7c2', 2, 1)
            + T(x + 4 * k, y + 10 * k, str(z), 8 * k, MUTED, 'start')
            + T(x + w / 2, y + 26 * k, sym, 14 * k, INK, weight=700)
            + T(x + w / 2, y + 37 * k, name, 7.8 * k, MUTED)
            + T(x + w / 2, y + 47 * k, mass, 8.5 * k, BLUE, weight=700))


def periodic_table():
    """1~20번 원소의 주기율표. 3~12족은 이 범위에 원소가 없어 빼고 그렸다.
    1주기의 빈칸에 '읽는 법'을, 4주기의 빈칸에 금속·비금속 색 구분을 넣는다."""
    w, h, g, x0, y0 = 56, 52, 3, 36, 18
    col = {1: 0, 2: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7}
    gap = 14

    def X(grp):
        c = col[grp]
        return x0 + c * (w + g) + (gap if c >= 2 else 0)

    def Y(per):
        return y0 + (per - 1) * (h + g)

    b = ''
    for grp in col:
        b += T(X(grp) + w / 2, y0 - 6, f'{grp}족', 9, MUTED)
    for per in range(1, 5):
        b += T(x0 - 6, Y(per) + h / 2 + 4, f'{per}주기', 9, MUTED, 'end')
    for z, sym, name, mass, grp, per, kind in ELEMENTS:
        b += _pt_cell(X(grp), Y(per), w, h, z, sym, name, mass, kind)
    # 읽는 법: 1주기의 빈칸 가운데에 흰 바탕·점선 테두리로 그려 원소 칸과 구별한다
    kw = 60
    kx, ky = (X(2) + w + X(18)) / 2 - kw / 2, Y(1)
    b += rect(kx, ky, kw, h, '#ffffff', '#5b6578', 2, 1, ' stroke-dasharray="3 2"')
    b += (T(kx + 4, ky + 10, '6', 8, MUTED, 'start') + T(kx + kw / 2, ky + 26, 'C', 14, INK, weight=700)
          + T(kx + kw / 2, ky + 37, '탄소', 7.8, MUTED) + T(kx + kw / 2, ky + 47, '12', 8.5, BLUE, weight=700))
    for (yy, ty, x_from, s, side) in [(ky + 6, ky + 9, kx + 11, '원자 번호', 'L'), (ky + 21, ky + 27, kx + kw / 2 - 8, '원소 기호', 'L'),
                                      (ky + 34, ky + 24, kx + kw / 2 + 12, '원소 이름', 'R'), (ky + 44, ky + 46, kx + kw / 2 + 10, '원자량', 'R')]:
        if side == 'L':
            x_from = kx + 2 if s == '원자 번호' else x_from
            b += line(x_from, yy, kx - 12, ty - 4, GRAY, 0.8) + T(kx - 15, ty, s, 9.5, INK, 'end')
        else:
            b += line(x_from, yy, kx + kw + 12, ty - 4, GRAY, 0.8) + T(kx + kw + 15, ty, s, 9.5, BLUE if s == '원자량' else INK, 'start')
    # 색 구분
    lx, ly = X(13), Y(4) + h / 2 + 4
    for i, (kind, s) in enumerate([('m', '금속'), ('s', '준금속'), ('n', '비금속')]):
        x = lx + i * 92
        b += rect(x, ly - 10, 16, 13, KIND_FILL[kind], '#9aa7c2', 2, 1) + T(x + 22, ly + 1, s, 10, INK, 'start')
    return svg(X(18) + w + 4, Y(4) + h + 2, b)
