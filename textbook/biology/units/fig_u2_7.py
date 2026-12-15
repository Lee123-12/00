"""Ⅱ-7 백신: 그림

색 약속(Ⅱ-5와 같음): 항원 AG 빨강(병원체 표면 돌기), 항체·항체 농도 곡선 AB 진초록, 기억 세포 MC 청록.
병원체 = 바이러스(단백질 껍질 VIR, 핵산 NUC_ACID 보라, 표면 돌기 = 항원).
백신의 종류: 약독화 생백신 LIVE 주황, 불활성화 백신 INACT 파랑, 재조합 백신 RECOMB 초록, 핵산 기반 백신 NUCL 보라.
그래프: 병원체의 수 PATH_C 빨강, 항체 농도 AB 진초록, 증상이 나타나는 수준·필요한 수준 = 회색 점선.
백신 접종 = 주사기(_syringe). 집단 면역: 감염된 사람 INF 빨강, 백신을 맞은 사람 VAXP 파랑, 맞지 않은 사람 SUS 회색.
"""
import math
import re

from draw import *  # noqa: F401,F403
from draw import _gid
from units.fig_u1_1 import NUC_ACID, VIR, VIR_D
from units.fig_u1_2 import _lw
from units.fig_u2_5 import AB, AG, MC, THEME

LIVE = ('#fde8d4', '#c0661c')              # 약독화 생백신
INACT = ('#e3e8fa', '#3a5ba8')             # 불활성화 백신
RECOMB = ('#dcf0dc', '#3f8f4f')            # 재조합 백신
NUCL = ('#ece1f7', NUC_ACID)               # 핵산 기반 백신
PATH_C = '#c63d3d'                         # 병원체의 수
KNOB = ('#e7756b', '#a8302a')              # 표면 돌기(항원)
INF = ('#f3b8b0', '#c0392b')               # 감염된 사람
VAXP = ('#cfdcf6', '#3a5ba8')              # 백신을 맞은 사람
SUS = ('#eef0f4', '#8a94a6')               # 백신을 맞지 않은 사람
YEAST = ('#f6efd9', '#9a7b3a')             # 효모
LIPID = ('#fbf7ee', '#b59a5a')             # 핵산을 감싼 지질 막
MOUSE = ('#eef0f4', '#6b7385')             # 생쥐


# ── 작은 그림 조각 ───────────────────────────────────────
def _syringe(x, y, s=1.0, rot=0, c=INACT):
    """주사기. (x, y) = 바늘 끝, rot = 0이면 바늘이 아래를 향한다."""
    g = '#6b7385'
    b = line(0, 0, 0, -7, g, 1.0)
    b += rect(-3.4, -22, 6.8, 15, '#ffffff', g, 1, 1.0)
    b += rect(-3.4, -14, 6.8, 7, c[0], 'none', 0, 0)
    b += rect(-3.4, -22, 6.8, 15, 'none', g, 1, 1.0)
    b += line(-6.5, -22, 6.5, -22, g, 1.5) + line(0, -22, 0, -29, g, 1.5) + line(-3.8, -29, 3.8, -29, g, 1.8)
    return group(b, x, y, s, rot)


def _knob(cx, cy, a, r, L=4.5, kr=2.5, c=KNOB, sw=1.0):
    """표면 돌기(항원): 중심 (cx, cy)인 입자의 반지름 r 자리에서 각 a 방향으로 난다."""
    ca, sa = math.cos(a), math.sin(a)
    x1, y1, x2, y2 = cx + r * ca, cy + r * sa, cx + (r + L) * ca, cy + (r + L) * sa
    return line(x1, y1, x2, y2, c[1], sw) + circle(x2 + kr * 0.7 * ca, y2 + kr * 0.7 * sa, kr, c[0], c[1], 0.9)


def _strand(cx, cy, w, amp=3.0, c=NUC_ACID, sw=1.6, waves=2.0, pieces=None):
    """핵산 가닥(물결선). pieces = [(t0, t1), ...]이면 그 부분만 그린다(끊어진 핵산)."""
    def pt(t):
        return cx - w / 2 + w * t, cy + amp * math.sin(2 * math.pi * waves * t)
    segs = pieces or [(0, 1)]
    out = ''
    for t0, t1 in segs:
        n = max(4, int(24 * (t1 - t0)))
        pts = [pt(t0 + (t1 - t0) * k / n) for k in range(n + 1)]
        out += path('M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts), 'none', c, sw)
    return out


def _virion(cx, cy, r=16, mode='live', n=10):
    """바이러스 병원체. mode = live(살아 있음), weak(독성을 약하게 함), dead(죽임: 껍질 점선, 핵산 끊김)"""
    if mode == 'weak':
        shell, knob, acid = (mix(VIR, '#ffffff', 0.35), mix(VIR_D, '#ffffff', 0.25)), KNOB, mix(NUC_ACID, '#ffffff', 0.3)
    elif mode == 'dead':
        shell, knob, acid = ('#f1f1f3', '#8a94a6'), KNOB, '#a9a3bd'
    else:
        shell, knob, acid = (VIR, VIR_D), KNOB, NUC_ACID
    b = ''
    for k in range(n):
        b += _knob(cx, cy, 2 * math.pi * k / n + 0.2, r, L=r * 0.28, kr=r * 0.16, c=knob)
    b += circle(cx, cy, r, shell[0], shell[1], 1.4, '3 2' if mode == 'dead' else None)
    if mode == 'dead':
        b += _strand(cx, cy, r * 1.15, r * 0.18, acid, 1.5, pieces=[(0, 0.3), (0.42, 0.62), (0.75, 1)])
    else:
        b += _strand(cx, cy, r * 1.15, r * 0.18, acid, 1.6)
    return b


def _free_knob(x, y, rot=0, s=1.0):
    """떨어져 나온 돌기(항원 조각)"""
    return group(line(0, 0, 0, -4.5, KNOB[1], 1.0) + circle(0, -6.2, 2.5, KNOB[0], KNOB[1], 0.9), x, y, s, rot)


def _yeast(cx, cy, s=1.0):
    """효모: 싹이 돋은 타원형 세포 + 핵 + 병원체의 항원 유전자를 넣은 고리 DNA"""
    b = ellipse(20, -15, 9, 7.5, YEAST[0], YEAST[1], 1.2, rot=-30)
    b += ellipse(0, 0, 25, 19, YEAST[0], YEAST[1], 1.4)
    b += circle(-9, -3, 6.5, NUC[0], NUC[1], 1.0)
    b += circle(8, 5, 7, 'none', '#7d6a3a', 1.1)
    b += path('M8,-2 A7,7 0 0 1 14.06,1.5', 'none', AG, 2.6)
    return group(b, cx, cy, s)


def _lnp(cx, cy, r=13):
    """핵산 기반 백신의 입자: 지질 막으로 싼 핵산"""
    b = circle(cx, cy, r, LIPID[0], LIPID[1], 1.3)
    b += circle(cx, cy, r - 3, 'none', LIPID[1], 0.7, '2 2')
    return b + _strand(cx, cy, r * 1.15, 2.4, NUC_ACID, 1.5)


def _body_cell(cx, cy, r=20, knobs=(-150, -90, -30, 30)):
    """우리 몸의 세포 (표면에 항원을 내놓음)"""
    b = ''
    for a in knobs:
        b += _knob(cx, cy, math.radians(a), r, L=4.0, kr=2.4)
    b += circle(cx, cy, r, CYTO, MEMB, 1.4)
    b += circle(cx - r * 0.18, cy + r * 0.1, r * 0.36, NUC[0], NUC[1], 1.0)
    return b


def _person(x, y, c, s=1.0):
    """사람 아이콘. (x, y) = 몸통 가운데"""
    b = circle(x, y - 7.5 * s, 4.3 * s, c[0], c[1], 1.0)
    b += path(f'M{x - 7.2 * s:.1f},{y + 8 * s:.1f} Q{x - 7.2 * s:.1f},{y - 1.6 * s:.1f} {x:.1f},{y - 1.6 * s:.1f} '
              f'Q{x + 7.2 * s:.1f},{y - 1.6 * s:.1f} {x + 7.2 * s:.1f},{y + 8 * s:.1f} Z', c[0], c[1], 1.0)
    return b


def _mouse(x, y, s=1.0, dead=False):
    """생쥐(옆모습, 오른쪽을 본다). dead = 죽은 생쥐(× 눈, 회색)"""
    fill = '#d9dce3' if dead else MOUSE[0]
    st = MOUSE[1]
    b = path('M-12,1 C-18,3 -22,-2 -26,-7', 'none', st, 1.1)
    b += line(-6, 7, -7, 10, st, 1.1) + line(5, 7, 6, 10, st, 1.1)
    b += ellipse(0, 0, 13, 8, fill, st, 1.2)
    b += ellipse(12, -3, 7.5, 5.6, fill, st, 1.2, rot=-12)
    b += circle(8.5, -8.5, 3.6, '#f6d9dc' if not dead else '#e6e2e6', st, 1.0)
    if dead:
        b += line(13.2, -5.6, 15.6, -3.2, st, 1.0) + line(13.2, -3.2, 15.6, -5.6, st, 1.0)
    else:
        b += circle(14.4, -4.4, 1.0, '#1f2430', 'none', 0)
    b += circle(19.4, -1.6, 1.2, '#d98a95', 'none', 0)
    return group(b, x, y, s)


def _sd(pts):
    """smooth 곡선의 경로 문자열(d)만 꺼낸다."""
    return re.search(r' d="([^"]+)"', smooth(pts, 'none', INK, 1, closed=False)).group(1)


def _axes(x0, y0, w, h, ylab, xlab='시간', size=9):
    b = arrow(x0, y0 + h, x0 + w + 12, y0 + h, INK, 1.1, 6) + arrow(x0, y0 + h, x0, y0 - 8, INK, 1.1, 6)
    b += T(x0 - 4, y0 - 13, ylab, size, MUTED, 'start')
    b += T(x0 + w + 12, y0 + h + 14, xlab, size, MUTED, 'end')
    return b


def _event(x, y0, h, lab, size=8.5, dx=3, anchor='start'):
    """그래프 속 사건 표시(세로 점선 + 이름)"""
    return line(x, y0 + h, x, y0 + 2, MUTED, 1, '3 3') + T(x + dx, y0 + 9, lab, size, INK, anchor, 700)


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('백신의 원리', [['1차 면역 반응', '기억 세포'], ['추가 접종']]),
    ('백신의 종류', [['약독화 생백신', '불활성화 백신'], ['재조합 백신', '핵산 기반 백신']]),
    ('백신의 필요성과 효과', [['감염병 감소', '집단 면역'], ['생쥐 실험으로 확인']]),
]


def concept_map():
    b = ''
    for k, (title, rows) in enumerate(CMAP):
        x, w = k * 224, 202
        b += rect(x, 0, w, 100, '#fff', THEME[1], 8, 1.4)
        b += path(f'M{x},26 L{x},8 Q{x},0 {x + 8},0 L{x + w - 8},0 Q{x + w},0 {x + w},8 L{x + w},26Z', THEME[0], THEME[1], 1.4)
        b += T(x + w / 2, 18, title, 12, THEME[1], weight=700)
        for j, items in enumerate(rows):
            y = 36 + j * 32
            widths = [_lw(s, 9.5) + 12 for s in items]
            cx = x + (w - sum(widths) - 4 * (len(items) - 1)) / 2
            for s, cw in zip(items, widths):
                b += rect(f'{cx:.1f}', y, f'{cw:.1f}', 22, THEME[0], THEME[1], 11, 0.9) + T(cx + cw / 2, y + 15, s, 9.5, INK)
                cx += cw + 4
        if k < 2:
            b += arrow(x + w + 2, 50, x + 222, 50, THEME[1], 2, 8)
    b += T(650, 113, '다음 대단원에서는 생명이 이어지는 바탕인 염색체와 유전자, 세포 분열을 알아본다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 그림 1: 백신의 원리 ──────────────────────────────────
PATH_A = ((30, 0), (32, 0.04), (35, 0.2), (38, 0.52), (41, 0.8), (43.5, 0.88), (46, 0.74), (49, 0.4), (52, 0.14),
          (55, 0.03), (58, 0))
AB_A = ((30, 0), (35, 0.0), (38, 0.05), (42, 0.2), (46, 0.38), (50, 0.46), (55, 0.43), (60, 0.37))
AB_B1 = ((3, 0), (8, 0.0), (11, 0.06), (14, 0.17), (17, 0.23), (21, 0.19), (26, 0.13), (30, 0.1))
AB_B2 = ((30, 0.1), (31.5, 0.13), (33, 0.36), (35, 0.72), (37, 0.9), (40, 0.97), (45, 0.9), (52, 0.8), (60, 0.72))
PATH_B = ((30, 0), (31.5, 0.05), (33, 0.13), (34.5, 0.16), (36, 0.1), (38, 0.03), (40, 0))
SYMPTOM = 0.5


def _principle_panel(x0, vax):
    y0, w, h, tmax, vmax = 40, 246, 116, 60, 1.1

    def xy(t, v):
        return x0 + t / tmax * w, y0 + h - v / vmax * h
    b = _axes(x0, y0, w, h, '양(상댓값)')
    ys = xy(0, SYMPTOM)[1]
    b += line(x0, ys, x0 + w, ys, GRAY, 1.1, '5 3')
    P = [xy(t, v) for t, v in (PATH_B if vax else PATH_A)]
    if not vax:
        cid = _gid('clip')
        b += f'<defs><clipPath id="{cid}"><rect x="{x0}" y="{y0 - 10}" width="{w}" height="{ys - y0 + 10:.1f}"/></clipPath></defs>'
        d = _sd(P) + f' L{P[-1][0]:.1f},{y0 + h} L{P[0][0]:.1f},{y0 + h} Z'
        b += f'<g clip-path="url(#{cid})">' + path(d, mix(PATH_C, '#ffffff', 0.78), 'none', 0) + '</g>'
        x, y = xy(43.5, 0.88)
        b += T(x + 9, y + 2, '증상이', 8.5, PATH_C, 'start', 700) + T(x + 9, y + 13, '나타남', 8.5, PATH_C, 'start', 700)
    b += smooth(P, 'none', PATH_C, 2.0, closed=False, dash='5 3')
    xt = xy(30, 0)[0]
    b += _event(xt, y0, h, '병원체 침입')
    if vax:
        b += smooth([xy(t, v) for t, v in AB_B1], 'none', AB, 2.4, closed=False)
        b += smooth([xy(t, v) for t, v in AB_B2], 'none', AB, 2.4, closed=False)
        xv = xy(3, 0)[0]
        b += line(xv, y0 + h, xv, y0 + 30, MUTED, 1, '3 3') + _syringe(xv, y0 + 26, 0.8)
        b += T(xv + 6, y0 + 9, '백신 접종', 8.5, INK, 'start', 700)
        x, y = xy(16, 0.23)
        b += T(x, y - 16, '1차 면역 반응', 8.5, AB, weight=700) + T(x, y - 5, '기억 세포가 생긴다', 8, MUTED)
        x, y = xy(48, 0.92)
        b += T(x, y - 6, '2차 면역 반응', 8.5, AB, 'start', 700)
        x, y = xy(36, 0.16)
        b += T(x + 2, y - 4, '증상 없이 제거', 8.5, PATH_C, 'start', 700)
    else:
        b += smooth([xy(t, v) for t, v in AB_A], 'none', AB, 2.4, closed=False)
        x, y = xy(51, 0.25)
        b += T(x, y, '1차 면역 반응', 8.5, AB, 'start', 700)
    if vax:
        b += T(x0 + w - 2, ys - 4, '증상이 나타나는 수준', 8, MUTED, 'end')
    else:
        b += T(x0 + 4, ys - 4, '증상이 나타나는 수준', 8, MUTED, 'start')
    return b


def fig_principle():
    b = _principle_panel(40, False) + _principle_panel(372, True)
    b += T(40 + 123, 188, '(가) 백신을 맞지 않은 사람', 9.5, INK, weight=700)
    b += T(372 + 123, 188, '(나) 백신을 맞은 사람', 9.5, INK, weight=700)
    ly = 204
    b += line(170, ly - 3, 196, ly - 3, PATH_C, 2.0, '5 3') + T(200, ly, '병원체의 수', 9, INK, 'start')
    b += line(300, ly - 3, 326, ly - 3, AB, 2.4) + T(330, ly, '병원체에 대한 항체 농도', 9, INK, 'start')
    return svg(650, 210, b)


# ── 그림 2: 백신의 역사 ──────────────────────────────────
HIST = [
    ('1796', '제너', ['우두 고름을 접종하여', '천연두를 예방'], LIVE),
    ('1885', '파스퇴르', ['약하게 만든 병원체로', '광견병 백신 개발'], LIVE),
    ('1955', '솔크', ['죽인 바이러스로', '소아마비 백신 개발'], INACT),
    ('1980', '세계 보건 기구', ['천연두가 사라졌다고', '선언'], ('#eef0f4', '#6b7385')),
    ('2006', '재조합 백신', ['사람 유두종 바이러스', '백신 사용 시작'], RECOMB),
    ('2020', '핵산 기반 백신', ['코로나19 백신', '접종 시작'], NUCL),
]


def fig_history():
    b = ''
    y = 40
    b += line(14, y, 636, y, '#9aa3b5', 2.0)
    b += arrow(626, y, 646, y, '#9aa3b5', 2.0, 8)
    for k, (yr, who, lines, c) in enumerate(HIST):
        x = 60 + k * 106
        b += circle(x, y, 7, c[0], c[1], 2.0)
        b += T(x, y - 14, yr, 11.5, INK, weight=700)
        b += T(x, y + 26, who, 10, c[1], weight=700)
        for j, s in enumerate(lines):
            b += T(x, y + 42 + 13 * j, s, 8.8, INK)
    return svg(650, 106, b)


# ── 그림 3: 여러 번 접종하는 까닭 ─────────────────────────
BOOST = ((0, 0), (2, 0.01), (4, 0.12), (6, 0.19), (8, 0.17), (10, 0.15), (11, 0.2), (12.5, 0.44), (14.5, 0.6),
         (17, 0.6), (22, 0.5), (27, 0.42), (30, 0.38))
BOOST3 = ((30, 0.38), (31, 0.46), (32.5, 0.86), (34.5, 0.97), (40, 0.93), (48, 0.86))


def fig_booster():
    x0, y0, w, h, tmax, vmax = 30, 30, 238, 96, 48, 1.12

    def xy(t, v):
        return x0 + t / tmax * w, y0 + h - v / vmax * h
    b = _axes(x0, y0, w, h, '항체 농도(상댓값)')
    yn = xy(0, 0.5)[1]
    b += line(x0, yn, x0 + w, yn, GRAY, 1.1, '5 3') + T(x0 + w, yn - 4, '예방에 필요한 수준', 8, MUTED, 'end')
    b += smooth([xy(t, v) for t, v in BOOST], 'none', AB, 2.2, closed=False)
    b += smooth([xy(t, v) for t, v in BOOST3], 'none', AB, 2.2, closed=False)
    for t, lab in ((0.6, '1차 접종'), (10, '2차 접종'), (30, '3차 접종')):
        x = xy(t, 0)[0]
        b += _syringe(x, y0 + h - 1, 0.62) + T(x, y0 + h + 13, lab, 8.5, INK, weight=700)
    return svg(290, 146, b)


# ── 그림 4: 백신을 만드는 방법 ────────────────────────────
DESIGN = [
    ('약독화 생백신', LIVE, ['독성을 약하게 만든', '살아 있는 병원체'], ['몸속에서 조금 증식하여', '효과가 크고 오래간다']),
    ('불활성화 백신', INACT, ['열이나 화학 약품으로', '죽인 병원체나 그 일부'], ['증식하지 않아 안전하지만', '여러 번 맞아야 한다']),
    ('재조합 백신', RECOMB, ['생명 공학 기술로', '만든 항원 단백질'], ['병원체 없이', '항원만 들어간다']),
    ('핵산 기반 백신', NUCL, ['항원의 유전 정보를', '담은 핵산'], ['몸속 세포가 항원을', '만들어 내놓는다']),
]


def fig_design():
    b = ''
    # 병원체(위)
    b += _virion(325, 40, 18)
    b += callout(325 + 23 * math.cos(math.radians(-150)), 40 + 23 * math.sin(math.radians(-150)), 262, 18, '항원(표면 돌기)', 9, AG, weight=700)
    b += callout(332, 42, 392, 22, '유전 물질(핵산)', 9, NUC_ACID, weight=700)
    b += T(250, 50, '병원체', 11, INK, 'end', 700)
    C0 = 96
    for k, (name, c, how, inbody) in enumerate(DESIGN):
        x = k * 166
        cx = x + 76
        b += arrow(325 + (k - 1.5) * 10, 66, cx, C0 - 4, '#9aa3b5', 1.4, 7)
        b += rect(x, C0, 152, 190, '#ffffff', c[1], 7, 1.3)
        b += path(f'M{x},{C0 + 26} L{x},{C0 + 7} Q{x},{C0} {x + 7},{C0} L{x + 145},{C0} Q{x + 152},{C0} {x + 152},{C0 + 7} '
                  f'L{x + 152},{C0 + 26}Z', c[0], c[1], 1.3)
        b += T(cx, C0 + 18, name, 11, c[1], weight=700)
        iy = C0 + 68
        if k == 0:
            b += _virion(cx - 6, iy, 17, 'weak')
            b += T(cx + 26, iy - 16, '독성', 8.5, c[1], 'start', 700) + arrow(cx + 34, iy - 10, cx + 34, iy + 4, c[1], 1.4, 5)
        elif k == 1:
            b += _virion(cx - 22, iy, 16, 'dead')
            b += _free_knob(cx + 18, iy - 8, 25) + _free_knob(cx + 34, iy + 2, -40) + _free_knob(cx + 22, iy + 16, 160)
            b += T(cx + 26, iy - 22, '조각', 8, MUTED)
        elif k == 2:
            b += _yeast(cx - 14, iy + 4, 1.0)
            b += _free_knob(cx + 30, iy - 14, 30) + _free_knob(cx + 38, iy + 2, 80) + _free_knob(cx + 28, iy + 18, 140)
            b += callout(cx - 2, iy + 5, cx - 30, iy + 36, '항원 유전자', 8, AG, 'end')
            b += T(cx - 14, iy - 24, '효모', 8.5, YEAST[1], weight=700)
        else:
            b += _lnp(cx - 38, iy + 2, 13)
            b += arrow(cx - 21, iy + 2, cx - 3, iy + 2, '#9aa3b5', 1.4, 6)
            b += _body_cell(cx + 26, iy + 4, 20)
            b += T(cx + 26, iy - 32, '우리 몸의 세포', 8, MUTED)
        for j, s in enumerate(how):
            b += T(cx, C0 + 124 + 14 * j, s, 9.2, INK)
        b += line(x + 12, C0 + 151, x + 140, C0 + 151, '#d5dbe6', 1, '3 2')
        for j, s in enumerate(inbody):
            b += T(cx, C0 + 168 + 14 * j, s, 9.2, c[1], weight=700)
    return svg(650, 290, b)


# ── 그림 5: 백신의 필요성 (모식 그래프) ───────────────────
SWEDEN = ((1750, 0.62), (1754, 0.8), (1757, 0.52), (1763, 0.95), (1766, 0.58), (1770, 0.68), (1773, 0.86),
          (1776, 0.52), (1779, 1.0), (1782, 0.58), (1784, 0.84), (1787, 0.5), (1790, 0.74), (1795, 0.66),
          (1800, 0.86), (1803, 0.44), (1806, 0.3), (1810, 0.2), (1815, 0.12), (1820, 0.08), (1825, 0.24),
          (1830, 0.06), (1835, 0.12), (1840, 0.07), (1850, 0.05), (1860, 0.1), (1866, 0.06), (1874, 0.2),
          (1880, 0.04), (1890, 0.01), (1900, 0.0))
MEASLES = ((1950, 0.42), (1951, 0.7), (1952, 0.9), (1953, 0.59), (1954, 0.89), (1955, 0.73), (1956, 0.8),
           (1957, 0.64), (1958, 1.0), (1959, 0.53), (1960, 0.58), (1961, 0.56), (1962, 0.63), (1963, 0.5),
           (1964, 0.6), (1965, 0.34), (1966, 0.27), (1967, 0.08), (1968, 0.03), (1970, 0.06), (1971, 0.1),
           (1972, 0.04), (1975, 0.03), (1977, 0.075), (1979, 0.018), (1981, 0.004), (1986, 0.008), (1988, 0.004),
           (1989, 0.024), (1990, 0.036), (1991, 0.013), (1993, 0.001), (2000, 0.0), (2010, 0.0))


def _need_panel(x0, data, t0, t1, ticks, tv, ylab, title):
    y0, w, h = 34, 236, 100

    def xy(t, v):
        return x0 + (t - t0) / (t1 - t0) * w, y0 + h - v / 1.1 * h
    b = _axes(x0, y0, w, h, ylab, '')
    for t in ticks:
        x = xy(t, 0)[0]
        b += line(x, y0 + h, x, y0 + h + 3, INK, 0.9) + T(x, y0 + h + 13, str(t), 8.5, MUTED)
    P = [xy(t, v) for t, v in data]
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in P)
    b += path(d + f' L{P[-1][0]:.1f},{y0 + h} L{P[0][0]:.1f},{y0 + h} Z', mix(PATH_C, '#ffffff', 0.82), 'none', 0)
    b += path(d, 'none', PATH_C, 1.6)
    xv = xy(tv, 0)[0]
    b += line(xv, y0 + h, xv, y0 - 4, INACT[1], 1.2, '4 3')
    b += T(xv + 5, y0 + 4, f'{tv}년 백신 접종 시작', 8.5, INACT[1], 'start', 700)
    b += T(x0 + w / 2, y0 + h + 34, title, 9.5, INK, weight=700)
    return b


def fig_need():
    b = _need_panel(40, SWEDEN, 1750, 1900, (1750, 1800, 1850, 1900), 1801, '사망자 수(상댓값)',
                    '(가) 스웨덴의 천연두 사망자 수')
    b += _need_panel(372, MEASLES, 1950, 2010, (1950, 1970, 1990, 2010), 1963, '환자 수(상댓값)',
                     '(나) 미국의 홍역 환자 수')
    return svg(650, 176, b)


# ── 그림 6: 집단 면역 ─────────────────────────────────────
HERD_COLS, HERD_ROWS = 10, 4


def _herd_panel(x0, y0, vax, infected, source, blocked=(), spread=()):
    """사람 40명. vax/infected = 칸 번호 집합, source = 처음 감염된 사람, spread = 감염이 옮아간 (from, to)"""
    def pos(i):
        r, c = divmod(i, HERD_COLS)
        return x0 + 14 + c * 28, y0 + 14 + r * 30
    b = ''
    for a, z in spread:
        (xa, ya), (xz, yz) = pos(a), pos(z)
        L = math.hypot(xz - xa, yz - ya)
        ux, uy = (xz - xa) / L, (yz - ya) / L
        b += arrow(xa + ux * 9, ya + uy * 9, xz - ux * 10, yz - uy * 10, PATH_C, 1.3, 5)
    for a, z in blocked:
        (xa, ya), (xz, yz) = pos(a), pos(z)
        L = math.hypot(xz - xa, yz - ya)
        ux, uy = (xz - xa) / L, (yz - ya) / L
        ex, ey = xz - ux * 11, yz - uy * 11
        b += line(xa + ux * 9, ya + uy * 9, ex, ey, PATH_C, 1.3)
        b += line(ex - uy * 4, ey + ux * 4, ex + uy * 4, ey - ux * 4, PATH_C, 1.6)
    for i in range(HERD_COLS * HERD_ROWS):
        x, y = pos(i)
        c = INF if (i in infected or i == source) else VAXP if i in vax else SUS
        b += _person(x, y, c, 0.95)
    xs, ys = pos(source)
    b += circle(xs, ys, 13, 'none', PATH_C, 1.2, '2 2')
    return b


def fig_herd():
    # (가) 백신을 맞은 사람이 적다: 감염이 널리 퍼진다.
    vax_a = {2, 9, 15, 27, 31, 38}
    inf_a = {11, 12, 13, 21, 22, 23, 24, 1, 3, 4, 14, 25, 33, 32, 34, 20, 30, 10, 0, 5, 16, 26, 35}
    spread_a = ((22, 12), (22, 21), (22, 23), (22, 32), (12, 3), (23, 24), (24, 25), (21, 20), (32, 33), (24, 14))
    b = _herd_panel(20, 26, vax_a, inf_a, 22, spread=spread_a)
    # (나) 백신을 맞은 사람이 많다: 감염이 거의 퍼지지 않는다.
    vax_b = set(range(40)) - {22, 23, 6, 17, 30, 39}
    b += _herd_panel(352, 26, vax_b, {23}, 22, spread=((22, 23),),
                     blocked=((22, 12), (22, 21), (22, 32), (23, 24), (23, 13), (23, 33)))
    b += T(20 + 140, 18, '(가) 백신을 맞은 사람이 적을 때', 9.5, INK, weight=700)
    b += T(352 + 140, 18, '(나) 백신을 맞은 사람이 많을 때', 9.5, INK, weight=700)
    ly = 160
    for k, (c, lab) in enumerate(((INF, '감염된 사람'), (VAXP, '백신을 맞은 사람'), (SUS, '백신을 맞지 않은 사람'))):
        x = 132 + k * 140
        b += _person(x, ly, c, 0.8) + T(x + 11, ly + 4, lab, 9, INK, 'start')
    b += circle(80, ly, 10, 'none', PATH_C, 1.2, '2 2') + T(68, ly + 4, '처음 감염된 사람', 9, INK, 'end')
    return svg(650, 172, b)


# ── 그림 7: 생쥐 실험으로 백신의 효과 확인하기 ──────────────
MICE = [
    ('Ⅰ', '생리 식염수', '2주 뒤', '살아 있는 X', False, ['X에 대한 기억 세포가 없다.']),
    ('Ⅱ', '죽은 X', '2주 뒤', '살아 있는 X', True, ['기억 세포가 2차 면역 반응을', '일으켜 X를 빠르게 제거한다.']),
    ('Ⅲ', '죽은 X', '2주 뒤', '살아 있는 Y', False, ['X에 대한 기억 세포는', 'Y를 알아보지 못한다(특이성).']),
    ('Ⅳ', 'Ⅱ에서 얻은 혈청', '바로', '살아 있는 X', True, ['혈청 속 X에 대한 항체가', '바로 X와 결합한다.']),
    ('Ⅴ', 'Ⅱ에서 얻은 기억 세포', '2주 뒤', '살아 있는 X', True, ['옮겨 받은 기억 세포가', '2차 면역 반응을 일으킨다.']),
]


def fig_mice():
    b = ''
    hy = 14
    for x, lab in ((34, '생쥐'), (152, '주사 ①'), (322, '주사 ②'), (432, '결과'), (560, '까닭')):
        b += T(x, hy, lab, 9.5, MUTED, weight=700)
    b += line(0, hy + 7, 650, hy + 7, '#c9d2e3', 1)
    for k, (g, s1, gap, s2, alive, why) in enumerate(MICE):
        y = 46 + k * 42
        b += T(8, y + 4, g, 11, INK, 'start', 700) + _mouse(44, y + 2, 0.9)
        fill1 = (INACT if '죽은' in s1 else MC if '기억' in s1
                 else ('#e9f3e6', AB) if '혈청' in s1 else ('#f1f2f5', '#8a94a6'))
        b += node(80, y - 11, 144, 26, s1, fill1[0], fill1[1], INK, 9.5)
        b += arrow(226, y + 2, 268, y + 2, '#9aa3b5', 1.3, 6) + T(247, y - 3, gap, 8.5, MUTED)
        fill2 = ('#fbe3e0', PATH_C) if 'X' in s2 else ('#fdeedd', '#c0661c')
        b += node(270, y - 11, 104, 26, s2, fill2[0], fill2[1], INK, 9.5)
        b += arrow(376, y + 2, 398, y + 2, '#9aa3b5', 1.3, 6)
        b += _mouse(420, y + 2, 0.9, dead=not alive)
        b += T(446, y + 6, '산다' if alive else '죽는다', 9.5, RECOMB[1] if alive else '#a33232', 'start', 700)
        for j, s in enumerate(why):
            b += T(500, y + (6 if len(why) == 1 else 0) + 12 * j, s, 8.5, INK, 'start')
        if k < 4:
            b += line(0, y + 21, 650, y + 21, '#eef0f4', 1)
    return svg(650, 240, b)


# ── 그림 8: 백신과 혈청 주사의 비교 ───────────────────────
SER_A1 = ((2, 0), (7, 0.0), (10, 0.06), (13, 0.17), (16, 0.22), (20, 0.18), (25, 0.12), (30, 0.1))
SER_A2 = ((30, 0.1), (31.5, 0.13), (33, 0.36), (35, 0.72), (37, 0.9), (40, 0.97), (45, 0.9), (52, 0.8), (60, 0.72))
SER_B1 = ((2, 0.62), (5, 0.48), (9, 0.33), (14, 0.2), (20, 0.11), (25, 0.06), (30, 0.04))
SER_B2 = ((30, 0.04), (34, 0.03), (37, 0.07), (40, 0.17), (44, 0.31), (48, 0.39), (53, 0.4), (60, 0.35))


def _serum_panel(x0, first, A, B, notes):
    y0, w, h, tmax, vmax = 38, 246, 112, 60, 1.1

    def xy(t, v):
        return x0 + t / tmax * w, y0 + h - v / vmax * h
    b = _axes(x0, y0, w, h, 'X에 대한 항체 농도(상댓값)')
    for t, lab in ((2, first), (30, 'X 주사')):
        x = xy(t, 0)[0]
        b += line(x, y0 + h, x, y0 + 28, MUTED, 1, '3 3') + _syringe(x, y0 + 24, 0.7)
        b += T(x + 6, y0 + 9, lab, 8.5, INK, 'start', 700)
    if A[0][1] > 0:      # 혈청: 주사하자마자 항체가 있다
        x, y = xy(*A[0])
        b += line(x, y0 + h, x, y, AB, 2.4)
    b += smooth([xy(t, v) for t, v in A], 'none', AB, 2.4, closed=False)
    b += smooth([xy(t, v) for t, v in B], 'none', AB, 2.4, closed=False)
    for t, v, s, anc, col in notes:
        x, y = xy(t, v)
        for j, line_s in enumerate(s.split('|')):
            b += T(x, y + 11 * j, line_s, 8.5, col, anc, 700 if j == 0 else 400)
    return b


def fig_serum():
    b = _serum_panel(40, '죽은 X 주사', SER_A1, SER_A2,
                     ((17, 0.4, '1차 면역 반응|기억 세포가 생긴다', 'middle', AB),
                      (47, 0.98, '2차 면역 반응', 'start', AB)))
    b += _serum_panel(372, '혈청 주사', SER_B1, SER_B2,
                      ((6, 0.68, '주사한 항체가 바로 작용|시간이 지나면 분해된다', 'start', AB),
                       (45, 0.55, '1차 면역 반응|기억 세포가 없었다', 'middle', AB)))
    b += T(40 + 123, 186, '(가) 죽은 X(백신)를 주사한 생쥐', 9.5, INK, weight=700)
    b += T(372 + 123, 186, '(나) X에 대한 항체가 든 혈청을 주사한 생쥐', 9.5, INK, weight=700)
    return svg(650, 192, b)


# ── 문제 그림 ─────────────────────────────────────────────
QV1 = ((3, 0), (8, 0.0), (11, 0.05), (14, 0.15), (17, 0.21), (21, 0.17), (26, 0.11), (30, 0.09))
QV2 = ((30, 0.09), (31.5, 0.12), (33, 0.34), (35, 0.7), (37, 0.88), (40, 0.96), (45, 0.88), (50, 0.8))


def fig_q_vax():
    x0, y0, w, h, tmax, vmax = 26, 26, 250, 88, 50, 1.1

    def xy(t, v):
        return x0 + t / tmax * w, y0 + h - v / vmax * h
    b = _axes(x0, y0, w, h, 'P에 대한 항체 농도', size=8.5)
    for t, sub, lab in ((3, '0', '백신 ㉠ 접종'), (30, '1', 'P 감염')):
        x = xy(t, 0)[0]
        b += line(x, y0 + h, x, y0 + 2, MUTED, 1, '3 3') + T(x, y0 + h + 14, sb('t', sub), 10, INK)
        b += T(x + 4, y0 + 8, lab, 8.5, INK, 'start', 700)
    b += smooth([xy(t, v) for t, v in QV1], 'none', AB, 2.0, closed=False)
    b += smooth([xy(t, v) for t, v in QV2], 'none', AB, 2.0, closed=False)
    xa, xb, xc = xy(3, 0)[0], xy(30, 0)[0], xy(50, 0)[0]
    b += T((xa + xb) / 2, y0 + h + 14, '구간 Ⅰ', 9, INK, weight=700)
    b += T((xb + xc) / 2 + 6, y0 + h + 14, '구간 Ⅱ', 9, INK, weight=700)
    return svg(300, 132, b)


QS_A1 = ((2, 0.62), (6, 0.42), (10, 0.27), (15, 0.15), (20, 0.08), (25, 0.05), (30, 0.04))
QS_A2 = ((30, 0.04), (34, 0.03), (37, 0.07), (40, 0.16), (44, 0.29), (48, 0.36), (50, 0.37))
QS_B1 = ((2, 0), (7, 0.0), (10, 0.05), (13, 0.14), (16, 0.19), (20, 0.16), (25, 0.11), (30, 0.09))
QS_B2 = ((30, 0.09), (31.5, 0.12), (33, 0.34), (35, 0.7), (37, 0.88), (40, 0.95), (45, 0.88), (50, 0.8))


def fig_q_serum():
    x0, y0, w, h, tmax, vmax = 26, 26, 250, 90, 50, 1.1

    def xy(t, v):
        return x0 + t / tmax * w, y0 + h - v / vmax * h
    b = _axes(x0, y0, w, h, 'X에 대한 항체 농도', size=8.5)
    for t, sub, lab in ((2, '0', '㉠, ㉡ 주사'), (30, '1', 'X 주사')):
        x = xy(t, 0)[0]
        b += line(x, y0 + h, x, y0 + 2, MUTED, 1, '3 3') + T(x, y0 + h + 14, sb('t', sub), 10, INK)
        b += T(x + 4, y0 + 8, lab, 8.5, INK, 'start', 700)
    x, y = xy(*QS_A1[0])
    b += line(x, y0 + h, x, y, AB, 2.0)
    for A in (QS_A1, QS_A2):
        b += smooth([xy(t, v) for t, v in A], 'none', AB, 2.0, closed=False)
    for B in (QS_B1, QS_B2):
        b += smooth([xy(t, v) for t, v in B], 'none', '#c2571c', 2.0, closed=False, dash='5 3')
    xa, xb, xc = xy(2, 0)[0], xy(30, 0)[0], xy(50, 0)[0]
    b += T((xa + xb) / 2, y0 + h + 14, '구간 Ⅰ', 9, INK, weight=700)
    b += T((xb + xc) / 2 + 6, y0 + h + 14, '구간 Ⅱ', 9, INK, weight=700)
    ly = y0 + h + 32
    b += line(52, ly - 3, 76, ly - 3, AB, 2.0) + T(80, ly, '생쥐 A(㉠ 주사)', 8.5, INK, 'start')
    b += line(170, ly - 3, 194, ly - 3, '#c2571c', 2.0, '5 3') + T(198, ly, '생쥐 B(㉡ 주사)', 8.5, INK, 'start')
    return svg(300, 152, b)
