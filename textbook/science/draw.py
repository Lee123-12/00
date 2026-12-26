"""통합과학 자습서 그림 도구 (SVG). 단원별 그림은 units/ 안의 각 단원 파일에 있다.

물리학·화학·생명과학 자습서의 draw.py를 한 파일로 모으고, 전자 껍질 모형 도구를 더했다.
순서: 공용 도구(글자, 선, 화살표, 그래프) → 화학(원자 공, 분자 모형, 이온, 화학식, 주기율표) → 전자 껍질 모형
→ 생명과학(세포, 흐름도 상자, 이름표) → 물리학(수레, 받침점) → 표지와 범례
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
        self.xdrop = None          # 가로축 이름을 축에서 얼마나 아래에 쓸지 (None이면 눈금 숫자와 같은 줄)
        self.back, self.front = [], []

    def X(self, x):
        return self.ox + self.L + (x - self.x0) / (self.x1 - self.x0) * (self.w - self.L - self.R)

    def Y(self, y):
        return self.oy + self.Tm + (self.y1 - y) / (self.y1 - self.y0) * (self.h - self.Tm - self.B)

    def P(self, pts):
        return [(self.X(x), self.Y(y)) for x, y in pts]

    def left(self):
        """세로축의 화면 x 좌표 (가로축 범위에 0이 없으면 왼쪽 끝)"""
        return self.X(0) if self.x0 <= 0 <= self.x1 else self.X(self.x0)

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
            self.back.append(line(self.X(x), self.Y(y), self.left(), self.Y(y), GRAY, 1, '4 3'))
        return self

    def xtick(self, x, label=None, above=False):
        ax = self.Y(0) if self.y0 <= 0 <= self.y1 else self.Y(self.y0)
        self.front.append(line(self.X(x), ax - 3, self.X(x), ax + 3, INK, 1.2))
        lab = str(x) if label is None else label
        self.front.append(T(self.X(x), ax - 6 if above else ax + 15, lab, 11, INK))
        return self

    def ytick(self, y, label=None):
        self.front.append(line(self.left() - 3, self.Y(y), self.left() + 3, self.Y(y), INK, 1.2))
        lab = str(y) if label is None else label
        self.front.append(T(self.left() - 7, self.Y(y) + 4, lab, 11, INK, 'end'))
        return self

    def note(self, x, y, s, size=11, color=INK, anchor='middle', weight=400):
        self.front.append(T(self.X(x), self.Y(y), s, size, color, anchor, weight))
        return self

    def render(self):
        ax = self.Y(0) if self.y0 <= 0 <= self.y1 else self.Y(self.y0)
        right, x = self.ox + self.w - 6, self.left()
        origin = self.x0 <= 0 <= self.x1 and self.y0 <= 0 <= self.y1      # 두 축이 모두 0에서 만날 때만 '0'을 쓴다
        axes = (arrow(x - 4, ax, right, ax, INK, 1.2, 8)
                + arrow(x, self.Y(self.y0) + (4 if self.y0 == 0 else 0), x, self.oy + 6, INK, 1.2, 8)
                + T(right, ax + (18 if self.xdrop is None else self.xdrop), self.xlabel, 11.5, INK, 'end')
                + T(x + 8, self.oy + 14, self.ylabel, 11.5, INK, 'start')
                + (T(x - 5, ax + 14, '0', 11, INK, 'end') if origin else ''))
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
    'He': ('#8fd3de', '#4d929e', INK),
    'Ne': ('#7cc9d8', '#418a99', INK),
    'Ar': ('#68bccf', '#357c8d', INK),
    'Al': ('#b9a9a6', '#7f6f6c', INK),
    'Si': ('#c8b28a', '#8c7750', INK),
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


# ── 전자 껍질 모형 (1~20번 원소) ──────────────────────────
# 색 약속: 원자가 전자 = 파랑 점, 안쪽 껍질의 전자 = 회색 점, 다른 원자에서 옮겨 온 전자 = 주황 점,
#          공유 결합에서 상대 원자가 내놓은 전자 = 초록 점, 공유 전자쌍 = 노란 바탕의 점 두 개
E_COL, E2_COL, INNER_E, MOVED_E = '#2c4f9c', '#1f8a4c', '#a7b0c0', '#e07b1f'
PLAIN_E = '#3b4560'     # 마무리 문제: 시험지처럼 모든 전자를 같은 색으로 그린다
SHELL_C, SHELL_ON = '#b4bece', '#d5e2fb'
PAIR_BG, PAIR_LN = '#fff0a8', '#dcb63a'
Z_OF = {}          # 원소 기호 → 원자 번호 (주기율표 자료 ELEMENTS로 아래에서 채운다)


def config(e):
    """전자 e개(1~20)를 전자 껍질에 채운 수. 11 → [2, 8, 1], 20 → [2, 8, 8, 2]"""
    out = []
    for cap in (2, 8, 8, 2):
        if e <= 0:
            break
        out.append(min(cap, e))
        e -= cap
    return out


def _spec(n, start=-90, first=False):
    """바깥 껍질 전자 n개를 놓는 자리 [(각도, 1 또는 2개)]. 네 방향에 하나씩 놓은 뒤 짝을 짓는다."""
    if first:
        return [(start, 1), (start + 180, 1)][:n]
    return [(start + 90 * i, 2 if i < n - 4 else 1) for i in range(min(n, 4))]


def _e_dots(cx, cy, R, spec, color, e_r, gap):
    """전자를 껍질 위에 놓는다. spec = [(각도, 1 또는 2개)], gap = 짝을 이룬 두 전자 사이의 거리(px)"""
    b = ''
    for a, n in spec:
        da = math.degrees(gap / 2 / R)
        for s in ((0,) if n == 1 else (-da, da)):
            t = math.radians(a + s)
            b += circle(cx + R * math.cos(t), cy + R * math.sin(t), e_r, color, 'none', 0)
    return b


def nucleus_dot(cx, cy, el, r=9, show=True, z=None):
    """원자핵: 원소 색을 옅게 칠한 원 안에 양전하(+11처럼)를 적는다.
    show=False면 전하를 숨기고 회색으로 칠한다(원소를 알아맞히는 문제 그림)."""
    fill, stroke, _ = ATOM.get(el, ATOM['X']) if show else ATOM['X']
    z = z or Z_OF.get(el)
    fs = r * (0.95 if z and z < 10 else 0.86)
    t = T(cx, cy + fs * 0.37, f'+{z}', round(fs, 1), INK, weight=700) if show and z else ''
    return circle(cx, cy, r, mix(fill, '#ffffff', 0.62), stroke, 1.2) + t


def shell_atom(cx, cy, el, e=None, r0=9, dr=12, e_r=3, start=-90, spec=None, moved=None, ring=False,
               color=E_COL, show=True, plain=False):
    """원자나 이온의 전자 껍질 모형. e = 전자 수(비우면 원자 번호와 같다).
    spec = 가장 바깥 껍질의 전자 자리 [(각도, 1 또는 2개)], moved = 옮겨 온 전자(주황)의 각도 목록,
    ring = 가장 바깥 껍질을 옅은 파랑 띠로 강조, plain = 모든 전자를 같은 색으로(마무리 문제).
    돌려주는 값은 SVG 글자열이다(반지름은 shell_R로 구한다)."""
    sh = config(e if e is not None else Z_OF[el])
    color, inner = (PLAIN_E, PLAIN_E) if plain else (color, INNER_E)
    last = len(sh) - 1
    b = ''
    if ring:
        b += circle(cx, cy, r0 + dr * (last + 1), 'none', SHELL_ON, 8)
    for k, n in enumerate(sh):
        R = r0 + dr * (k + 1)
        b += circle(cx, cy, R, 'none', SHELL_C, 1.1)
        if k < last:
            b += _e_dots(cx, cy, R, _spec(n, -90, k == 0), inner, e_r * (1 if plain else 0.86), e_r * 3)
        else:
            sp = spec if spec is not None else _spec(n, start, k == 0)
            b += _e_dots(cx, cy, R, sp, color, e_r, e_r * 3)
            if moved:
                b += _e_dots(cx, cy, R, [(a, 1) for a in moved], MOVED_E, e_r, 0)
    return b + nucleus_dot(cx, cy, el, r0, show)


def shell_R(e, r0=9, dr=12):
    """전자 e개인 원자(이온)의 가장 바깥 전자 껍질 반지름"""
    return r0 + dr * len(config(e))


def ion_bracket(cx, cy, R, charge, color, size=15):
    """이온을 나타내는 대괄호와 전하('+', '2+', '−', '2−')"""
    h = R + 7
    b = (f'<path d="M{cx - R - 3:.1f},{cy - h:.1f} h-6 v{2 * h:.1f} h6 M{cx + R + 3:.1f},{cy - h:.1f} h6 v{2 * h:.1f} h-6" '
         f'fill="none" stroke="{color}" stroke-width="1.7"/>')
    return b + T(cx + R + 13, cy - h + size * 0.55, charge, size, color, 'start', 700)


def shared_pairs(x, y, ang, n, c1=E_COL, c2=E2_COL, e_r=3, plain=False):
    """공유 전자쌍 n개. (x, y) = 두 껍질이 겹친 곳의 가운데, ang = 결합 방향(도).
    전자쌍 하나 = 노란 바탕 위에 두 원자가 하나씩 내놓은 전자(c1, c2).
    단일 결합의 전자쌍은 결합 방향과 수직으로 세우고, 2중·3중 결합은 전자쌍을 나란히 쌓는다.
    plain이면 바탕 없이 같은 색 점만 그린다."""
    if plain:
        c1 = c2 = PLAIN_E
    w, h, pitch = e_r * 6.0, e_r * 3.1, e_r * 3.7
    b = ''
    for i in range(n):
        dy = (i - (n - 1) / 2) * pitch
        if not plain:
            b += (f'<rect x="{-w / 2:.1f}" y="{dy - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" '
                  f'fill="{PAIR_BG}" stroke="{PAIR_LN}" stroke-width="0.9"/>')
        b += circle(-e_r * 1.35, dy, e_r, c1, 'none', 0) + circle(e_r * 1.35, dy, e_r, c2, 'none', 0)
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang + (90 if n == 1 else 0):.1f})">{b}</g>'


def _overlap(n, e_r):
    """공유 전자쌍 n개가 들어갈 만큼 두 전자 껍질이 겹치는 폭"""
    return e_r * (3.7 if n == 1 else 7.3)


def shell_mol(cx, cy, atoms, bonds, r0=9, dr=12, e_r=3, show=True, plain=False):
    """공유 결합 분자의 전자 껍질 모형.
    atoms = [(원소, 부모 원자 번호 또는 None, 부모에서 본 방향(도), [비공유 전자쌍 각도], 전자 색)]
    bonds = {자식 원자 번호: 공유 전자쌍 수}. 원자 사이 거리는 전자쌍이 들어갈 만큼 두 껍질이 겹치게 정한다."""
    P, R = [], []
    for j, (el, par, ang, _, _) in enumerate(atoms):
        r = shell_R(Z_OF[el], r0, dr)
        if par is None:
            P.append((cx, cy))
        else:
            d = R[par] + r - _overlap(bonds[j], e_r)
            t = math.radians(ang)
            P.append((P[par][0] + d * math.cos(t), P[par][1] + d * math.sin(t)))
        R.append(r)
    b = ''
    for (el, *_), (x, y), r in zip(atoms, P, R):
        sh = config(Z_OF[el])
        for k in range(len(sh)):
            b += circle(x, y, r0 + dr * (k + 1), 'none', SHELL_C, 1.1)
            if k < len(sh) - 1:
                b += _e_dots(x, y, r0 + dr * (k + 1), _spec(sh[k], -90, k == 0), PLAIN_E if plain else INNER_E,
                             e_r * (1 if plain else 0.86), e_r * 3)
    for (el, _, _, lone, col), (x, y), r in zip(atoms, P, R):
        b += _e_dots(x, y, r, [(a, 2) for a in lone], PLAIN_E if plain else col, e_r, e_r * 3) + nucleus_dot(x, y, el, r0, show)
    for j, n in bonds.items():
        i = atoms[j][1]
        ang = atoms[j][2]
        d = R[i] + R[j] - _overlap(n, e_r)
        m = (d - R[j] + R[i]) / 2
        t = math.radians(ang)
        b += shared_pairs(P[i][0] + m * math.cos(t), P[i][1] + m * math.sin(t), ang, n, atoms[i][4], atoms[j][4], e_r, plain)
    return b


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


# ── 물리학 그림 도구 ──────────────────────────────────────
def car(x, y, fill=LBLUE, op=1):
    """x, y: 차체 왼쪽 위 모서리. 폭 82, 높이 24 (+바퀴)"""
    return (f'<g opacity="{op}">'
            + poly([(x + 16, y), (x + 26, y - 13), (x + 54, y - 13), (x + 66, y)], '#c9d8f5', INK, 1.2)
            + rect(x, y, 82, 24, fill, INK, 6, 1.2)
            + f'<circle cx="{x + 18}" cy="{y + 24}" r="7.5" fill="{INK}"/><circle cx="{x + 64}" cy="{y + 24}" r="7.5" fill="{INK}"/>'
            + f'<circle cx="{x + 18}" cy="{y + 24}" r="3" fill="#fff"/><circle cx="{x + 64}" cy="{y + 24}" r="3" fill="#fff"/></g>')


def stick(cx, feet, lean, color=INK):
    """기울어진 사람. lean = -1(뒤로) / +1(앞으로)"""
    hipx, hipy = cx + lean * 5, feet - 20
    nx, ny = cx + lean * 16, feet - 44
    hx, hy = cx + lean * 20, feet - 53
    return (line(cx - 5, feet, hipx, hipy, color, 3.2) + line(cx + 5, feet, hipx, hipy, color, 3.2)
            + line(hipx, hipy, nx, ny, color, 3.4)
            + line(cx + lean * 13, feet - 38, cx + lean * 26, feet - 28, color, 2.6)
            + f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="7.5" fill="{color}"/>')


def pivot(x, y, size=16, fill='#9aa7c2'):
    """받침점(삼각형). (x, y)가 꼭짓점."""
    return poly([(x, y), (x - size * 0.7, y + size), (x + size * 0.7, y + size)], fill, INK, 1.2)


def ceiling(x1, x2, y):
    hatch = ''.join(line(x, y, x + 8, y - 9, GRAY, 1) for x in range(int(x1), int(x2) - 6, 13))
    return line(x1, y, x2, y, INK, 1.6) + hatch


def plank(x1, x2, y, h=12, fill=WOOD):
    """수평 막대(판). y는 윗면."""
    return rect(x1, y, x2 - x1, h, fill, INK, 2, 1.2)


# ── 표지 ──────────────────────────────────────────────────
def _emblem(cx, cy, r, bg, body, ring):
    """동그란 틀 안에 그림을 오려 넣는다."""
    cid = _gid('ec')
    return (f'<defs><clipPath id="{cid}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
            f'<g clip-path="url(#{cid})">{circle(cx, cy, r, bg, "none", 0)}{body}</g>'
            + circle(cx, cy, r, 'none', ring, 2.2))


def _sky_spectrum(cx, cy):
    """별과 흡수 스펙트럼"""
    import random
    rnd = random.Random(4)
    b = ''.join(circle(cx - 54 + rnd.random() * 108, cy - 54 + rnd.random() * 62, 0.7 + rnd.random() * 0.9, '#ffffff', 'none', 0)
                for _ in range(34))
    b += circle(cx - 14, cy - 22, 17, '#ffd97a', 'none', 0) + circle(cx - 14, cy - 22, 11.5, '#fff4cf', 'none', 0)
    gid = _gid()
    stops = ['#7a3fc0', '#3d56d8', '#2f9fd8', '#36b56a', '#e8d63a', '#ef8f2c', '#d83a34']
    b += (f'<defs><linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0">'
          + ''.join(f'<stop offset="{i / (len(stops) - 1):.2f}" stop-color="{c}"/>' for i, c in enumerate(stops)) + '</linearGradient></defs>')
    b += f'<rect x="{cx - 56}" y="{cy + 12}" width="112" height="24" fill="url(#{gid})"/>'
    for x in (-41, -33, -8, 13, 19, 36):
        b += line(cx + x, cy + 12, cx + x, cy + 36, '#101830', 1.5)
    return b


def _earth_cut(cx, cy, r=43):
    """지구 단면: 지각·맨틀·외핵·내핵을 부채꼴로 잘라 보인다."""
    b = circle(cx, cy, r, '#6fa9e6', '#3d6fb0', 1.4)
    b += path(f'M{cx - 34},{cy - 22} q12,-14 26,-9 q2,11 -8,15 q-4,12 -13,8 q-9,-3 -5,-14Z', '#8fc98a', 'none', 0)
    b += path(f'M{cx - 30},{cy + 12} q11,-4 15,5 q-1,11 -9,13 q-9,-6 -6,-18Z', '#8fc98a', 'none', 0)
    b += path(f'M{cx + 6},{cy - 39} q10,-1 15,6 q-7,5 -14,2Z', '#8fc98a', 'none', 0)
    for rr, c in ((r, '#8a6a4a'), (r - 3, '#f0a35e'), (r * 0.56, '#f6c545'), (r * 0.26, '#fff0b0')):
        a0, a1 = math.radians(-32), math.radians(62)
        b += path(f'M{cx},{cy} L{cx + rr * math.cos(a0):.1f},{cy + rr * math.sin(a0):.1f} '
                  f'A{rr:.1f},{rr:.1f} 0 0 1 {cx + rr * math.cos(a1):.1f},{cy + rr * math.sin(a1):.1f}Z', c, 'none', 0)
    return b


def _throw(cx, cy):
    """수평으로 던진 공의 운동: 같은 시간 간격의 위치와 중력"""
    b = rect(cx - 60, cy + 38, 120, 30, '#cfe3c4', 'none', 0, 0) + line(cx - 60, cy + 38, cx + 60, cy + 38, '#7da46a', 1.6)
    b += rect(cx - 62, cy - 24, 36, 62, '#d9c3a3', '#a88f6b', 0, 1)
    pts = [(-32 + 16 * t, -31 + 3.9 * t * t) for t in range(5)]
    d = 'M' + ' L'.join(f'{cx - 32 + 16 * t / 4:.1f},{cy - 31 + 3.9 * (t / 4) ** 2:.1f}' for t in range(17))
    b += path(d, 'none', '#7f9ad6', 1.4, '4 3')
    for i, (x, y) in enumerate(pts):
        b += circle(cx + x, cy + y, 6.5, mix('#3d63b8', '#ffffff', 0.62 - 0.155 * i), 'none', 0)
    x, y = pts[2]
    return b + arrow(cx + x, cy + y + 8, cx + x, cy + y + 34, RED, 2.4)


def _old_life(cx, cy):
    """땅 위의 공룡과 지층 속의 화석"""
    from fossil import ammonite, sauropod, tree_fern, trilobite
    b = rect(cx - 60, cy + 12, 120, 20, '#d9c7a4', '#a88f6b', 0, 1) + rect(cx - 60, cy + 32, 120, 30, '#c2a981', '#a88f6b', 0, 1)
    b += tree_fern(cx + 39, cy + 12, 46) + sauropod(cx - 8, cy + 12, 0.72)
    return b + ammonite(cx - 17, cy + 22, 0.42, fossil=True) + trilobite(cx + 17, cy + 43, 0.4, rot=70, fossil=True) + ammonite(cx + 30, cy + 23, 0.3, fossil=True, left=True)


def _metal_in_acid(cx, cy):
    """묽은 산에 넣은 금속: 금속이 전자를 잃고, 수소 기체가 생긴다."""
    from lab import beaker, bubbles
    b, y = beaker(cx, cy - 30, 82, 70, 0.72, '#cfe6fa')
    b += rect(cx - 7, cy - 42, 14, 72, '#aeb8c6', '#5b6578', 1.5, 1.4) + bubbles(cx - 21, y + 8, 11, 36, 8, 3) + bubbles(cx + 10, y + 6, 11, 38, 8, 5)
    return b + ion(cx - 29, cy + 27, 7.5, '+') + ion(cx + 29, cy + 14, 7.5, '+')


def _food_web(cx, cy):
    """풀, 토끼, 새가 함께 사는 풀밭"""
    from geo import bird, broadleaf, conifer, grass, rabbit
    from icons import sun
    b = sun(cx + 28, cy - 32, 8) + path(f'M{cx - 60},{cy + 14} Q{cx - 10},{cy + 2} {cx + 60},{cy + 16} V{cy + 60} H{cx - 60}Z', '#cfe8c0', '#7da46a', 1.2)
    b += conifer(cx - 36, cy + 15, 42) + broadleaf(cx + 37, cy + 16, 38) + bird(cx - 8, cy - 32, 1.1) + bird(cx - 26, cy - 40, 0.7)
    b += rabbit(cx - 1, cy + 35, 0.72)
    return b + ''.join(grass(cx + dx, cy + dy, 1.2) for dx, dy in ((-34, 32), (24, 36), (33, 27), (-19, 43), (12, 46)))


def _warm_earth(cx, cy):
    """더워지는 지구와 온도계"""
    from icons import earth, thermometer
    b = ''.join(circle(cx - 10, cy + 3, r, c, 'none', 0) for r, c in ((49, '#fbe3cf'), (42, '#f8cfae')))
    return b + earth(cx - 10, cy + 3, 34) + thermometer(cx + 36, cy + 26, 58, 0.72, RED, 9)


def _wind_and_sun(cx, cy):
    """풍력 발전기와 태양 전지판"""
    from icons import sun
    b = sun(cx - 30, cy - 28, 8.5) + rect(cx - 60, cy + 32, 120, 30, '#cfe3c4', 'none', 0, 0) + line(cx - 60, cy + 32, cx + 60, cy + 32, '#7da46a', 1.6)
    x, y = cx + 20, cy - 14
    b += poly([(x - 2.6, cy + 38), (x + 2.6, cy + 38), (x + 1.4, y), (x - 1.4, y)], '#ffffff', '#6b7488', 1.1)
    for a in (-90, 30, 150):
        r = math.radians(a + 12)
        c, d = math.cos(r), math.sin(r)
        q = [(0, -1.6), (9, -3.6), (31, -0.5), (31, 0.5), (6, 1.6)]
        b += poly([(round(x + u * c - v * d, 1), round(y + u * d + v * c, 1)) for u, v in q], '#ffffff', '#6b7488', 1.1)
    b += circle(x, y, 3, '#ffffff', '#6b7488', 1.2)
    p = [(cx - 44, cy + 34), (cx - 10, cy + 34), (cx - 1, cy + 14), (cx - 35, cy + 14)]
    b += line(cx - 23, cy + 26, cx - 23, cy + 42, '#6b7488', 2.4) + poly(p, '#3d63b8', '#24386b', 1.2)
    for k in (1, 2, 3):
        b += line(cx - 44 + 8.5 * k, cy + 34, cx - 35 + 8.5 * k, cy + 14, '#c6d5f5', 0.9)
    return b + line(cx - 39.5, cy + 24, cx - 5.5, cy + 24, '#c6d5f5', 0.9)


def cover_art(title):
    """표지 그림. 대단원의 주제를 동그란 그림 다섯 개로 보여 준다."""
    r, y = 56, 60
    xs = [60, 200, 340, 480, 620]
    b = ''
    if title == '통합과학1':
        b += _emblem(xs[0], y, r, '#1b2550', _sky_spectrum(xs[0], y), '#1b2550')
        water = model('H2O', xs[1], y - 26, 32) + ''.join(
            ion(xs[1] - 30 + 20 * i, y + 21 + 20 * j, 10, '+' if (i + j) % 2 == 0 else '-') for j in range(2) for i in range(4))
        b += _emblem(xs[1], y, r, '#f3f6fd', water, BLUE)
        b += _emblem(xs[2], y, r, '#e4ecfb', _earth_cut(xs[2], y), '#3d6fb0')
        b += _emblem(xs[3], y, r, '#eef5fd', _throw(xs[3], y), '#7da46a')
        b += _emblem(xs[4], y, r, '#fdf6ea', animal_cell(xs[4], y, 49, 42), PURPLE)
        names = ['원소의 형성', '화학 결합', '지구시스템', '역학 시스템', '생명 시스템']
    else:
        b += _emblem(xs[0], y, r, '#eaf4fb', _old_life(xs[0], y), '#8a6b45')
        b += _emblem(xs[1], y, r, '#f3f6fd', _metal_in_acid(xs[1], y), BLUE)
        b += _emblem(xs[2], y, r, '#e6f2fc', _food_web(xs[2], y), GREEN)
        b += _emblem(xs[3], y, r, '#fdf3ea', _warm_earth(xs[3], y), RED)
        b += _emblem(xs[4], y, r, '#e6f2fc', _wind_and_sun(xs[4], y), ORANGE)
        names = ['생물의 진화', '화학 변화', '생태계', '지구 온난화', '신재생 에너지']
    for x, s in zip(xs, names):
        b += T(x, 138, s, 13, INK, weight=700)
    return svg(680, 146, b)


# ── 범례와 주기율표 ───────────────────────────────────────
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
Z_OF.update({sym: z for z, sym, *_ in ELEMENTS})


def _pt_cell(x, y, w, h, z, sym, name, kind):
    return (rect(x, y, w, h, KIND_FILL[kind], '#9aa7c2', 2, 1)
            + T(x + 4, y + 10, str(z), 8, MUTED, 'start')
            + T(x + w / 2, y + 26, sym, 14, INK, weight=700)
            + T(x + w / 2, y + 38, name, 7.8, MUTED))


VALENCE = {1: 1, 2: 2, 13: 3, 14: 4, 15: 5, 16: 6, 17: 7, 18: 0}


def periodic_table():
    """1~20번 원소의 주기율표. 3~12족은 이 범위에 원소가 없어 빼고 그렸다. 족 번호 아래에 원자가 전자 수를 적는다.
    1주기의 빈칸에 '읽는 법'을, 4주기의 빈칸에 금속·비금속 색 구분을 넣는다."""
    w, h, g, x0, y0 = 56, 43, 3, 74, 36
    col = {1: 0, 2: 1, 13: 2, 14: 3, 15: 4, 16: 5, 17: 6, 18: 7}
    gap = 14

    def X(grp):
        c = col[grp]
        return x0 + c * (w + g) + (gap if c >= 2 else 0)

    def Y(per):
        return y0 + (per - 1) * (h + g)

    b = T(x0 - 8, 12, '족', 9.5, MUTED, 'end') + T(x0 - 8, 28, '원자가 전자 수', 9.5, BLUE, 'end', 700)
    for grp in col:
        b += T(X(grp) + w / 2, 12, f'{grp}족', 9.5, MUTED)
        b += T(X(grp) + w / 2, 28, str(VALENCE[grp]), 11, BLUE, weight=700)
    for per in range(1, 5):
        b += T(x0 - 8, Y(per) + h / 2 + 4, f'{per}주기', 9.5, MUTED, 'end')
    for z, sym, name, _, grp, per, kind in ELEMENTS:
        b += _pt_cell(X(grp), Y(per), w, h, z, sym, name, kind)
    # 읽는 법: 1주기의 빈칸 가운데에 흰 바탕·점선 테두리로 그려 원소 칸과 구별한다
    kw = 60
    kx, ky = (X(2) + w + X(18)) / 2 - kw / 2, Y(1)
    b += rect(kx, ky, kw, h, '#ffffff', '#5b6578', 2, 1, ' stroke-dasharray="3 2"')
    b += (T(kx + 4, ky + 10, '6', 8, MUTED, 'start') + T(kx + kw / 2, ky + 26, 'C', 14, INK, weight=700)
          + T(kx + kw / 2, ky + 38, '탄소', 7.8, MUTED))
    b += line(kx + 2, ky + 7, kx - 12, ky + 7, GRAY, 0.8) + T(kx - 15, ky + 11, '원자 번호', 9.5, INK, 'end')
    b += line(kx + kw / 2 + 8, ky + 20, kx + kw + 12, ky + 14, GRAY, 0.8) + T(kx + kw + 15, ky + 17, '원소 기호', 9.5, INK, 'start')
    b += line(kx + kw / 2 + 12, ky + 35, kx + kw + 12, ky + 35, GRAY, 0.8) + T(kx + kw + 15, ky + 38, '원소 이름', 9.5, INK, 'start')
    # 색 구분
    lx, ly = X(13), Y(4) + h / 2 + 4
    for i, (kind, s) in enumerate([('m', '금속'), ('s', '준금속'), ('n', '비금속')]):
        x = lx + i * 92
        b += rect(x, ly - 10, 16, 13, KIND_FILL[kind], '#9aa7c2', 2, 1) + T(x + 22, ly + 1, s, 10, INK, 'start')
    return svg(X(18) + w + 4, Y(4) + h + 2, b)


def legend_dot(color, r=4):
    """범례: 전자처럼 점 하나로 나타내는 입자"""
    return svg(2 * r + 6, 2 * r + 6, circle(r + 3, r + 3, r, color, 'none', 0))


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
