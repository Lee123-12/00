"""Ⅲ-4 원자의 에너지 준위와 스펙트럼: 그림

색 약속: 스펙트럼의 선과 가시광선 광자 = 실제 빛의 색(wl_color), 자외선 = 보라, 적외선 = 짙은 빨강,
선 스펙트럼의 바탕 = 검정, 흡수선 = 검은 선. 에너지 준위 = 회색 가로선, 전자 = 연한 파랑 원(−),
원자핵 = 빨강 원(+). 빛을 내는 전이 = 아래로 향한 화살표, 빛을 흡수하는 전이 = 위로 향한 화살표.
"""
import math
import random

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import panel, electron
from units.fig_u3_1 import pl, RAY
from units.fig_u3_3 import photon, lamp

UVC = '#7b4fb3'                      # 자외선
IRC = '#8b2c2c'                      # 적외선
LEVEL = '#5b6578'                    # 에너지 준위 선
NUC = '#d64545'                      # 원자핵
DARK = '#0d0f14'                     # 선 스펙트럼 바탕
_clip_n = [0]


def _clip_id():
    _clip_n[0] += 1
    return f'u34c{_clip_n[0]}'


# ── 스펙트럼 자료(nm, 상대 세기) ─────────────────────────
H_LINES = ((656.3, 1.0), (486.1, 0.8), (434.0, 0.6), (410.2, 0.45))
HE_LINES = ((447.1, 0.6), (471.3, 0.3), (492.2, 0.3), (501.6, 0.6), (587.6, 1.0), (667.8, 0.7), (706.5, 0.5))
NE_LINES = ((540.1, 0.4), (585.2, 1.0), (588.2, 0.6), (594.5, 0.7), (597.6, 0.5), (603.0, 0.6), (607.4, 0.7),
            (609.6, 0.6), (614.3, 0.8), (616.4, 0.5), (621.7, 0.6), (626.6, 0.7), (633.4, 0.8), (638.3, 0.8),
            (640.2, 1.0), (650.7, 0.8), (659.9, 0.6), (692.9, 0.6), (703.2, 0.7))
HG_LINES = ((404.7, 0.6), (435.8, 1.0), (546.1, 1.0), (577.0, 0.8), (579.1, 0.8))
NA_LINES = ((589.0, 1.0), (589.6, 0.9))
SUN_DARK = (393.4, 396.8, 410.2, 430.8, 434.0, 438.4, 486.1, 495.8, 517.3, 527.0, 589.0, 589.6, 656.3)


# ── 공용 도구 ─────────────────────────────────────────────
def wl_color(lam):
    """파장 lam(nm)인 단색광의 색. 브루턴(Bruton)의 근사(눈에 익은 무지개 색)."""
    if lam < 440:
        r, g, b = -(lam - 440) / 60, 0.0, 1.0
    elif lam < 490:
        r, g, b = 0.0, (lam - 440) / 50, 1.0
    elif lam < 510:
        r, g, b = 0.0, 1.0, -(lam - 510) / 20
    elif lam < 580:
        r, g, b = (lam - 510) / 70, 1.0, 0.0
    elif lam < 645:
        r, g, b = 1.0, -(lam - 645) / 65, 0.0
    else:
        r, g, b = 1.0, 0.0, 0.0
    if lam < 420:
        f = 0.3 + 0.7 * max(0.0, lam - 380) / 40
    elif lam > 700:
        f = 0.3 + 0.7 * max(0.0, 780 - lam) / 80
    else:
        f = 1.0
    return '#%02x%02x%02x' % tuple(int(255 * (max(0.0, c) * f) ** 0.8 + 0.5) for c in (r, g, b))


def strip(x, y, w, h, lam0=380, lam1=720, cont=False, lines=(), dark=(), lw=2.2, bg=DARK):
    """스펙트럼 띠. cont=True면 연속 스펙트럼, lines = 밝은 선(파장, 세기), dark = 검은 흡수선의 파장."""
    def X(lam):
        return x + (lam - lam0) / (lam1 - lam0) * w
    b = ''
    if cont:
        gid = _clip_id()
        stops = ''.join(f'<stop offset="{(lam - lam0) / (lam1 - lam0):.3f}" stop-color="{wl_color(lam)}"/>'
                        for lam in range(lam0, lam1 + 1, 5))
        b += (f'<defs><linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0">{stops}</linearGradient></defs>'
              f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{gid})"/>')
    else:
        b += rect(x, y, w, h, bg, 'none', 0, 0)
    for item in lines:
        lam, s = item if isinstance(item, tuple) else (item, 1.0)
        if lam0 <= lam <= lam1:
            b += f'<rect x="{X(lam) - lw / 2:.1f}" y="{y}" width="{lw}" height="{h}" fill="{wl_color(lam)}" opacity="{s:.2f}"/>'
    for lam in dark:
        if lam0 <= lam <= lam1:
            b += f'<rect x="{X(lam) - lw / 2:.1f}" y="{y}" width="{lw}" height="{h}" fill="#15161c"/>'
    return b


def nm_axis(x, y, w, lam0=380, lam1=720, ticks=(400, 500, 600, 700), size=9):
    b = line(x, y, x + w, y, MUTED, 1)
    for t in ticks:
        tx = x + (t - lam0) / (lam1 - lam0) * w
        b += line(tx, y, tx, y + 4, MUTED, 1) + T(tx, y + 15, str(t), size, MUTED)
    b += T(x + w + 6, y + 15, '파장(nm)', size, MUTED, 'start')
    return b


def nucleus(cx, cy, r=9):
    return circle(cx, cy, r, NUC, '#8f2424', 1.2) + T(cx, cy + 4.5, '+', 12, '#fff', weight=700)


def orbit(cx, cy, r, label=None, side='right'):
    b = circle(cx, cy, r, 'none', '#aab3c4', 1.1)
    if label:
        lx = cx + r * 0.72 + 4 if side == 'right' else cx - r * 0.72 - 4
        b += T(lx, cy - r * 0.72 - 3, label, 9.5, MUTED, 'start' if side == 'right' else 'end', 700)
    return b


def hop(x1, y1, x2, y2, color, bend=0.35, w=1.8):
    """전자가 궤도를 옮겨 가는 모습: 굽은 점선 화살표."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    cx, cy = mx - dy * bend, my + dx * bend
    ang = math.atan2(y2 - cy, x2 - cx)
    hx, hy = x2 - 8 * math.cos(ang), y2 - 8 * math.sin(ang)
    b = (f'<path d="M{x1:.1f},{y1:.1f} Q{cx:.1f},{cy:.1f} {hx:.1f},{hy:.1f}" fill="none" stroke="{color}" '
         f'stroke-width="{w}" stroke-dasharray="4 3"/>')
    return b + arrow(hx - 0.5 * math.cos(ang), hy - 0.5 * math.sin(ang), x2, y2, color, w, 7)


def level_y(E, top, s=30.0, gap=62.0):
    """수소 에너지 준위의 화면 높이. E ≥ −3.4 eV는 비례(1 eV = s px), n = 1은 끊어서 gap만큼 아래에."""
    if E >= -3.4:
        return top - E * s
    return top + 3.4 * s + gap


def h_levels(x1, x2, top, nmax=6, s=30.0, gap=62.0, labels=True, values=False, lab_x=None):
    """수소의 에너지 준위 n = 1~nmax와 n = ∞."""
    b = ''
    ys = {}
    for n in range(1, nmax + 1):
        E = -13.6 / n ** 2
        y = level_y(E, top, s, gap)
        ys[n] = y
        b += line(x1, y, x2, y, LEVEL, 1.6 if n <= 4 else 1.1)
        if labels and n <= 4:
            b += T((lab_x or x1) - 6, y + 4, f'<tspan font-style="italic">n</tspan> = {n}', 9.5, INK, 'end', 700)
        if values and n <= 4:
            b += T(x2 + 6, y + 4, f'{E:.2f} eV'.replace('-', '−'), 9, MUTED, 'start')
    ys['inf'] = top
    b += line(x1, top, x2, top, LEVEL, 1.1, '4 3')
    if labels:
        b += T((lab_x or x1) - 6, top + 4, '<tspan font-style="italic">n</tspan> = ∞', 9.5, INK, 'end', 700)
    if values:
        b += T(x2 + 6, top + 4, '0', 9, MUTED, 'start')
    return b, ys


def trans(x, y1, y2, color, w=2.2):
    """전이 화살표(y1 → y2). 아래로 가면 빛을 내고, 위로 가면 빛을 흡수한다."""
    return arrow(x, y1, x, y2, color, w, 7)


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 142, 58, '#fff', color, 9, 2)
                + T(x + 71, 39, title, 12.5, color, weight=700) + T(x + 71, 59, subt, 10.5, MUTED))
    b = node_(4, '① 스펙트럼', '연속·선·흡수 스펙트럼', ORANGE)
    b += node_(170, '② 에너지 준위', '보어 원자 모형', BLUE)
    b += node_(336, '③ 전자의 전이', '빛의 방출과 흡수', PURPLE)
    b += node_(502, '④ 활용과 한계', '원소 분석, 별빛', GREEN)
    for x in (146, 312, 478):
        b += arrow(x + 1, 43, x + 23, 43, MUTED, 1.8, 8)
    b += T(75, 94, '관찰: 원자는 특정한 빛만 낸다', 10.5, ORANGE, weight=700)
    b += T(400, 94, '설명: 원자 속 전자의 에너지는 양자화되어 있다', 10.5, BLUE, weight=700)
    b += line(8, 82, 144, 82, ORANGE, 1.2) + line(176, 82, 640, 82, BLUE, 1.2)
    return svg(648, 102, b)


# ── 1. 빛의 스펙트럼 ─────────────────────────────────────
def fig_prism():
    b = ''
    # (가) 프리즘
    b += panel(4, 4, 312, 176)
    px, py = 128, 82
    pts = [(px, py - 44), (px - 44, py + 46), (px + 44, py + 46)]
    b += poly(pts, '#e3eef9', '#6f93b8', 1.2)
    b += line(18, 74, 108, 84, RAY, 5) + T(40, 66, '햇빛', 10, INK, weight=700)
    # 프리즘 속 흰빛: 밑면 쪽으로 꺾이고, 보랏빛이 더 많이 꺾인다
    b += line(108, 84, 154, 92, '#f2e6b8', 4)
    sx = 262
    for k in range(13):
        lam = 700 - 25 * k
        b += line(154, 92, sx, 96 + 5.4 * k, wl_color(lam), 2.2)
    gid = _clip_id()
    stops = ''.join(f'<stop offset="{k / 12:.3f}" stop-color="{wl_color(700 - 25 * k)}"/>' for k in range(13))
    b += (f'<defs><linearGradient id="{gid}" x1="0" x2="0" y1="0" y2="1">{stops}</linearGradient></defs>'
          f'<rect x="{sx}" y="93" width="12" height="71" fill="url(#{gid})" stroke="{MUTED}" stroke-width="0.8"/>')
    b += T(sx + 6, 86, '스크린', 9.5, MUTED, 'middle', 700)
    b += T(px - 2, py + 64, '프리즘', 9.5, INK, weight=700)
    b += T(sx + 18, 102, '빨강', 9, MUTED, 'start') + T(sx + 18, 164, '보라', 9, MUTED, 'start')
    b += T(160, 198, '(가) 프리즘으로 나눈 햇빛', 11, INK, weight=700)
    # (나) 간이 분광기
    b += panel(324, 4, 312, 176)
    b += lamp(334, 82, '#e9f1ff', '광원', 40, 24, 9.5)
    bx, by, bw, bh = 400, 78, 150, 34
    b += f'<path d="M{bx},{by} L{bx + 14},{by - 12} L{bx + bw + 14},{by - 12} L{bx + bw},{by} Z" fill="#e7dcc8" stroke="#8b7653" stroke-width="1"/>'
    b += rect(bx, by, bw, bh, '#efe4d0', '#8b7653', 0, 1)
    b += f'<path d="M{bx + bw},{by} L{bx + bw + 14},{by - 12} L{bx + bw + 14},{by + bh - 12} L{bx + bw},{by + bh} Z" fill="#d9ccb3" stroke="#8b7653" stroke-width="1"/>'
    b += rect(bx - 3, by + 6, 3, bh - 12, '#2b2f3a', 'none', 0, 0) + line(bx - 1.5, by + 10, bx - 1.5, by + bh - 10, '#fff', 1)
    b += line(374, 94, bx - 4, 95, RAY, 2.4)
    b += rect(bx + bw + 2, by - 2, 10, bh - 4, '#9fb4d4', '#4f6a93', 0, 1)
    for k in range(4):
        b += line(bx + bw + 4 + 2 * k, by, bx + bw + 4 + 2 * k, by + bh - 8, '#4f6a93', 0.6)
    b += f'<ellipse cx="{bx + bw + 36}" cy="{by + 12}" rx="11" ry="6" fill="#fff" stroke="{INK}" stroke-width="1.2"/>' + circle(bx + bw + 36, by + 12, 2.6, INK, 'none', 0)
    b += T(bx - 2, by + bh + 16, '슬릿', 9.5, INK, 'middle', 700)
    b += T(bx + bw + 8, by + bh + 16, '회절 격자', 9.5, INK, 'middle', 700)
    b += T(bx + bw + 36, by - 4, '눈', 9.5, INK, 'middle', 700)
    # 눈에 보이는 스펙트럼
    b += strip(414, 140, 196, 16, lines=HG_LINES, lw=2.4)
    b += T(512, 172, '보이는 스펙트럼(형광등)', 9, MUTED)
    b += T(480, 198, '(나) 간이 분광기', 11, INK, weight=700)
    return svg(640, 204, b)


def fig_spectra():
    b = ''
    x0, w, h = 118, 400, 22
    rows = (('햇빛·백열등', dict(cont=True)), ('수소', dict(lines=H_LINES)), ('헬륨', dict(lines=HE_LINES)),
            ('네온', dict(lines=NE_LINES)), ('수은', dict(lines=HG_LINES)))
    for k, (name, kw) in enumerate(rows):
        y = 10 + k * 34
        b += T(x0 - 10, y + 15, name, 10.5, INK, 'end', 700) + strip(x0, y, w, h, **kw)
    yb = 10 + 5 * 34 - 4
    b += nm_axis(x0, yb, w)
    # 묶음 표시
    b += line(x0 + w + 12, 10, x0 + w + 12, 32, ORANGE, 1.6) + T(x0 + w + 20, 25, '연속 스펙트럼', 10, ORANGE, 'start', 700)
    b += line(x0 + w + 12, 44, x0 + w + 12, 168, BLUE, 1.6) + T(x0 + w + 20, 102, '선 스펙트럼', 10, BLUE, 'start', 700)
    b += T(x0 + w + 20, 117, '(원소마다 다르다)', 9, MUTED, 'start')
    return svg(640, 198, b)


def _gas_tube(x, y, color, label):
    b = rect(x, y, 56, 18, color, '#7d8799', 9, 1.1)
    b += rect(x - 6, y + 5, 6, 8, '#9aa7c2', 'none', 1, 0) + rect(x + 56, y + 5, 6, 8, '#9aa7c2', 'none', 1, 0)
    b += T(x + 28, y + 32, label, 9, MUTED)
    return b


def _scope(x, y):
    """분광기(작은 상자 기호)."""
    b = rect(x, y, 40, 22, '#efe4d0', '#8b7653', 2, 1)
    b += poly([(x + 14, y + 17), (x + 20, y + 5), (x + 26, y + 17)], '#d7e7f5', '#6f93b8', 0.9)
    b += T(x + 20, y + 34, '분광기', 9, MUTED)
    return b


def fig_absorb():
    b = ''
    rows = (('(가)', '연속 스펙트럼'), ('(나)', '방출 스펙트럼(선 스펙트럼)'), ('(다)', '흡수 스펙트럼'))
    sx, sw, sh = 330, 300, 24
    for k, (tag, name) in enumerate(rows):
        y = 8 + k * 70
        b += panel(4, y, 632, 62)
        b += T(20, y + 36, tag, 11, INK, 'start', 700)
        cy = y + 26
        if k == 1:
            b += _gas_tube(70, cy - 9, '#ffd98a', '뜨거운 나트륨 기체')
            b += arrow(136, cy, 220, cy, '#f0b429', 2.2, 7)
        else:
            b += lamp(64, cy - 12, '#ffe8a3', '', 40, 24, 9) + T(84, cy + 28, '백열등', 9, MUTED)
            if k == 2:
                b += f'<ellipse cx="160" cy="{cy}" rx="26" ry="15" fill="#eef3fb" stroke="#9aa7c2" stroke-width="1.1" stroke-dasharray="3 2"/>'
                b += T(160, cy + 28, '온도가 낮은 나트륨 기체', 9, MUTED)
                b += arrow(108, cy, 132, cy, RAY, 2.2, 7) + arrow(188, cy, 220, cy, RAY, 2.2, 7)
            else:
                b += arrow(108, cy, 220, cy, RAY, 2.2, 7)
        b += _scope(226, cy - 11)
        b += arrow(270, cy, 322, cy, MUTED, 1.4, 6)
        kw = dict(cont=True) if k == 0 else (dict(lines=NA_LINES, lw=2.2) if k == 1 else dict(cont=True, dark=[l for l, _ in NA_LINES], lw=2.2))
        b += strip(sx, cy - 16, sw, sh, **kw)
        b += T(sx, cy + 24, name, 9.5, INK, 'start', 700)
    # 같은 파장 표시
    xx = sx + (589.3 - 380) / 340 * sw
    b += line(xx, 8 + 70 + 26 + 9, xx, 8 + 140 + 26 - 17, '#9aa7c2', 0.9, '2 2')
    return svg(640, 222, b)


# ── 2. 보어 원자 모형 ────────────────────────────────────
def fig_models():
    b = ''
    for k in range(2):
        ox = 4 + 320 * k
        b += panel(ox, 4, 312, 214)
        cx, cy = ox + 72, 86
        if k == 0:
            gid = _clip_id()
            b += (f'<defs><radialGradient id="{gid}"><stop offset="0.12" stop-color="#c9d6f2" stop-opacity="0"/>'
                  f'<stop offset="0.2" stop-color="#c9d6f2" stop-opacity="0.9"/><stop offset="1" stop-color="#c9d6f2" stop-opacity="0.9"/>'
                  f'</radialGradient></defs><circle cx="{cx}" cy="{cy}" r="58" fill="url(#{gid})"/>')
            b += T(cx, 160, '전자가 어떤 궤도에나', 9.5, MUTED) + T(cx, 173, '있을 수 있다', 9.5, MUTED)
        else:
            for r in (20, 38, 58):
                b += orbit(cx, cy, r)
            b += T(cx, 160, '전자가 특정한 궤도에만', 9.5, MUTED) + T(cx, 173, '있을 수 있다', 9.5, MUTED)
        b += nucleus(cx, cy, 8)
        b += electron(cx + (38 if k else 44) * 0.7, cy - (38 if k else 44) * 0.7, 5)
        # 에너지
        ex, top, bot = ox + 162, 30, 140
        b += arrow(ex, bot + 6, ex, top - 10, INK, 1.2, 7) + T(ex + 4, top - 12, '에너지', 9.5, INK, 'start', 700)
        if k == 0:
            gid = _clip_id()
            b += (f'<defs><linearGradient id="{gid}" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="#3d63b8" stop-opacity="0.08"/>'
                  f'<stop offset="1" stop-color="#3d63b8" stop-opacity="0.45"/></linearGradient></defs>'
                  f'<rect x="{ex + 10}" y="{top}" width="54" height="{bot - top}" fill="url(#{gid})"/>')
            b += T(ex + 37, bot + 16, '어떤 값이든 가능', 9, MUTED)
            for x_, y1, y2 in ((ex + 24, 52, 70), (ex + 36, 44, 108), (ex + 50, 80, 96)):
                b += trans(x_, y1, y2, '#9b6bd1', 1.6)
        else:
            for yy in (40, 64, 100, 136):
                b += line(ex + 10, yy, ex + 64, yy, LEVEL, 1.6)
            b += T(ex + 37, bot + 16, '정해진 값만 가능', 9, MUTED)
            b += trans(ex + 26, 64, 100, '#e04848', 1.8) + trans(ex + 46, 40, 100, '#2fb3c9', 1.8)
        # 예상되는 스펙트럼
        b += T(ox + 262, 52, '예상되는', 9.5, INK, 'middle', 700) + T(ox + 262, 65, '스펙트럼', 9.5, INK, 'middle', 700)
        b += strip(ox + 236, 74, 52, 60, cont=(k == 0), lines=(() if k == 0 else H_LINES), lw=2)
        mark, col, msg = (('✗', RED, '관찰 결과와 다르다') if k == 0 else ('○', GREEN, '관찰 결과와 같다'))
        b += T(ox + 262, 158, mark, 16, col, weight=700) + T(ox + 262, 176, msg, 9, col, 'middle', 700)
        b += T(ox + 156, 236, ('(가) 모형 A: 에너지가 연속적이다' if k == 0 else '(나) 모형 B: 에너지가 띄엄띄엄하다'), 11, INK, weight=700)
    return svg(640, 242, b)


def fig_bohr():
    b = ''
    for k in range(2):
        ox = 4 + 320 * k
        b += panel(ox, 4, 312, 196)
        cx, cy = ox + 100, 108
        radii = (20, 46, 78)
        for n, r in zip((1, 2, 3), radii):
            b += orbit(cx, cy, r)
            b += T(cx + 3, cy - r + 11, f'<tspan font-style="italic">n</tspan>={n}', 8.5, MUTED, 'start', 700)
        b += nucleus(cx, cy, 7)

        def at(r, deg):
            return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))
        faded = lambda e: e.replace('fill="', 'opacity="0.5" fill="', 1)
        if k == 0:     # 방출: n = 3 → n = 2
            x1, y1 = at(78, -112)
            x2, y2 = at(46, -140)
            b += faded(electron(x1, y1, 5)) + electron(x2, y2, 5)
            b += hop(x1 - 5, y1 + 3, x2 + 2, y2 - 6, BLUE, -0.25)
            b += photon(x2 - 8, y2 - 4, ox + 14, 26, 9, '#e04848', 4.2)
            b += T(ox + 12, 192, '전자가 낮은 궤도로 옮기며 광자 방출', 9.5, '#c63d3d', 'start', 700)
        else:          # 흡수: n = 1 → n = 3
            x1, y1 = at(20, 160)
            x3, y3 = at(78, 205)
            b += faded(electron(x1, y1, 5)) + electron(x3, y3, 5)
            b += hop(x1 - 6, y1 - 2, x3 + 6, y3 + 1, BLUE, -0.3)
            b += photon(ox + 14, 176, x1 - 6, y1 + 5, 6, UVC, 4.0)
            b += T(ox + 12, 26, '광자를 흡수하여 높은 궤도로', 9.5, UVC, 'start', 700)
        # 에너지 준위로 나타낸 모습
        lx1, lx2 = ox + 226, ox + 296
        ys = {1: 172, 2: 96, 3: 64}
        for n, y in ys.items():
            b += line(lx1, y, lx2, y, LEVEL, 1.5) + T(lx2, y - 4, f'<tspan font-style="italic">n</tspan>={n}', 8.5, MUTED, 'end', 700)
        if k == 0:
            b += trans(lx1 + 26, ys[3], ys[2], '#e04848', 2.2)
        else:
            b += trans(lx1 + 26, ys[1], ys[3], UVC, 2.2)
        b += T((lx1 + lx2) / 2, 40, '에너지 준위', 9, MUTED, 'middle', 700)
        b += T(ox + 156, 218, ('(가) 빛의 방출: 높은 궤도 → 낮은 궤도' if k == 0 else '(나) 빛의 흡수: 낮은 궤도 → 높은 궤도'), 11, INK, weight=700)
    return svg(640, 224, b)


def fig_levels():
    b = ''
    b += panel(4, 4, 632, 204)
    top = 30
    body, ys = h_levels(150, 330, top, 6, 34.0, 44.0, values=True)
    b += body
    # 들뜬상태 / 바닥상태
    b += line(110, ys[2] + 2, 110, ys[6] - 2, PURPLE, 1.4) + T(100, (ys[2] + ys[6]) / 2 + 4, '들뜬상태', 10, PURPLE, 'end', 700)
    b += T(100, ys[1] + 4 - 14, '', 10) + T(66, ys[1] + 4, '바닥상태', 10, BLUE, 'end', 700)
    # 끊어진 축 표시
    yb = (ys[2] + ys[1]) / 2
    b += line(146, yb - 4, 154, yb + 2, MUTED, 1.2) + line(146, yb + 2, 154, yb + 8, MUTED, 1.2)
    b += electron(240, ys[1], 5)
    # 설명
    tx = 404
    b += T(tx, 40, '• <tspan font-style="italic">n</tspan> = ∞: 전자가 원자에서 떨어져 나간 상태(에너지 0)', 9.5, INK, 'start')
    b += T(tx, 62, '• 원자에 붙잡힌 전자의 에너지는 음(−)의 값', 9.5, INK, 'start')
    b += T(tx, 84, '• <tspan font-style="italic">n</tspan>이 클수록 에너지가 크고,', 9.5, INK, 'start')
    b += T(tx + 9, 98, '준위 사이의 간격은 좁아진다', 9.5, INK, 'start')
    b += T(tx, 120, '• 전자는 준위와 준위 사이의', 9.5, INK, 'start') + T(tx + 9, 134, '에너지를 가질 수 없다', 9.5, INK, 'start')
    b += T(tx, 156, '• 오른쪽 값은 수소 원자의 경우', 9.5, MUTED, 'start') + T(tx + 9, 170, '(값을 외울 필요는 없다)', 9.5, MUTED, 'start')
    return svg(640, 214, b)


# ── 3. 전자의 전이와 수소 스펙트럼 ───────────────────────
def fig_series():
    b = ''
    b += panel(4, 4, 632, 316)
    top = 34
    body, ys = h_levels(70, 620, top, 6, 40.0, 60.0, lab_x=70)
    b += body
    groups = (
        (1, UVC, 110, (2, 3, 4, 5, 6), '자외선', None),
        (2, None, 268, (3, 4, 5, 6), '가시광선', (656.3, 486.1, 434.0, 410.2)),
        (3, IRC, 450, (4, 5, 6), '적외선', None),
    )
    for low, col, x0, highs, name, lams in groups:
        for j, n in enumerate(highs):
            c = col or wl_color(lams[j])
            b += trans(x0 + 22 * j, ys[n], ys[low] - 1, c, 2.2)
        gx = x0 - 10
        gw = 22 * (len(highs) - 1) + 20
        b += T(gx + gw / 2, ys[low] + 16, f'<tspan font-style="italic">n</tspan> = {low}{"으로" if low == 3 else "로"} 전이', 9, MUTED, 'middle', 700)
    # 아래: 영역별 스펙트럼
    yb = 262
    specs = (
        (40, 150, '자외선', [(UVC, 0.0), (UVC, 0.55), (UVC, 0.75), (UVC, 0.84), (UVC, 0.89)], '#2a2140'),
        (240, 170, '가시광선', None, DARK),
        (470, 150, '적외선', [(IRC, 0.0), (IRC, 0.55), (IRC, 0.78), (IRC, 0.88)], '#2a1414'),
    )
    for x, w, name, ls, bg in specs:
        if ls is None:
            b += strip(x, yb, w, 22, lam0=395, lam1=670, lines=H_LINES, lw=2.6)
        else:
            b += rect(x, yb, w, 22, bg, 'none', 0, 0)
            for c, f_ in ls:
                lx = x + w - 12 - f_ * (w - 30)
                b += rect(lx - 1.2, yb, 2.4, 22, '#c9b6ef' if c == UVC else '#e49a9a', 'none', 0, 0)
        b += T(x + w / 2, yb + 38, name + ' 영역', 10, INK, weight=700)
    b += T(332, yb - 8, '파장이 짧다 ←', 9, MUTED, 'end') + T(342, yb - 8, '→ 파장이 길다', 9, MUTED, 'start')
    b += T(215, yb + 15, '…', 12, MUTED) + T(436, yb + 15, '…', 12, MUTED)
    return svg(640, 326, b)


# ── 4. 보어 모형의 한계와 활용 ───────────────────────────
def fig_atom_models():
    b = ''
    # (가) 보어 모형
    b += panel(4, 4, 200, 176)
    cx, cy = 104, 92
    for r in (22, 46, 72):
        b += orbit(cx, cy, r)
    b += nucleus(cx, cy, 7)
    for r, a in ((22, -30), (46, 140), (72, 20)):
        b += electron(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)), 4.5)
    b += T(104, 198, '(가) 보어 모형', 11, INK, weight=700)
    # (나) 현대 원자 모형
    b += panel(212, 4, 200, 176)
    cx = 312
    rnd = random.Random(5)
    d = ''
    k = 0
    while k < 2200:
        r = abs(rnd.gauss(0, 28))
        a = rnd.uniform(0, 2 * math.pi)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        if abs(x - cx) < 92 and abs(y - cy) < 80:
            d += f'M{x:.1f},{y:.1f}h1.6v1.6h-1.6z'
            k += 1
    b += f'<path d="{d}" fill="{BLUE}" opacity="0.6"/>'
    b += nucleus(cx, cy, 7)
    b += T(312, 198, '(나) 현대 원자 모형', 11, INK, weight=700)
    # 설명
    b += T(424, 40, '보어 모형', 10.5, INK, 'start', 700)
    b += T(424, 58, '전자가 정해진 궤도를 돈다.', 9.5, MUTED, 'start')
    b += T(424, 74, '전자가 하나인 수소만 잘 설명한다.', 9.5, MUTED, 'start')
    b += T(424, 112, '현대 원자 모형', 10.5, INK, 'start', 700)
    b += T(424, 130, '전자가 발견될 가능성을', 9.5, MUTED, 'start')
    b += T(424, 146, '구름처럼 나타낸다(점이 짙을수록', 9.5, MUTED, 'start')
    b += T(424, 162, '전자를 발견할 가능성이 크다).', 9.5, MUTED, 'start')
    return svg(640, 204, b)


def fig_sun():
    b = ''
    x0, w, h = 118, 420, 24
    rows = (('태양 빛', dict(cont=True, dark=SUN_DARK, lw=1.8)), ('수소', dict(lines=H_LINES, lw=2.2)),
            ('나트륨', dict(lines=NA_LINES, lw=1.8)))
    for k, (name, kw) in enumerate(rows):
        y = 10 + k * 40
        b += T(x0 - 10, y + 16, name, 10.5, INK, 'end', 700) + strip(x0, y, w, h, **kw)
    for lam, _ in H_LINES:
        xx = x0 + (lam - 380) / 340 * w
        b += line(xx, 36, xx, 48, '#9aa7c2', 1, '2 2')
    for lam in (589.3,):
        xx = x0 + (lam - 380) / 340 * w
        b += line(xx, 36, xx, 88, '#9aa7c2', 1, '2 2')
    b += nm_axis(x0, 10 + 3 * 40 - 4, w)
    b += T(x0 + w + 10, 26, '흡수선', 9.5, MUTED, 'start')
    return svg(640, 150, b)


# ── 예제·문제 그림 ───────────────────────────────────────
EX_A = ((420, 0.9), (505, 0.6), (610, 1.0))
EX_B = ((450, 0.8), (540, 1.0), (660, 0.7))
EX_C = ((470, 0.7), (575, 1.0), (690, 0.8))


def fig_ex_mix():
    """예제: 원소 A, B, C와 시료 X의 선 스펙트럼."""
    b = ''
    x0, w, h = 36, 230, 18
    X = tuple(sorted(EX_A + EX_C))
    for k, (name, ls) in enumerate((('A', EX_A), ('B', EX_B), ('C', EX_C), ('X', X))):
        y = 8 + k * 30 + (8 if k == 3 else 0)
        b += T(x0 - 10, y + 13, name, 11, INK, 'end', 700) + strip(x0, y, w, h, lam0=400, lam1=700, lines=ls, lw=2.6)
    b += line(x0 - 20, 8 + 3 * 30 + 1, x0 + w, 8 + 3 * 30 + 1, '#c9cfdb', 1, '3 2')
    b += nm_axis(x0, 8 + 3 * 30 + 8 + h + 4, w, 400, 700, (400, 500, 600, 700), 8.5).replace('파장(nm)', '')
    return svg(280, 150, b)


def _levels_box(x1, x2, ys, names=True):
    b = ''
    for n, y in ys.items():
        b += line(x1, y, x2, y, LEVEL, 1.5)
        if names:
            b += T(x1 - 6, y + 4, f'<tspan font-style="italic">n</tspan> = {n}', 9.5, INK, 'end', 700)
    return b


def fig_ex_levels():
    """예제: 수소의 에너지 준위와 전이 a, b, c."""
    ys = {4: 22, 3: 46, 2: 92, 1: 170}
    b = _levels_box(54, 236, ys)
    for x, n1, n2, lab in ((90, 3, 2, 'a'), (140, 4, 2, 'b'), (196, 2, 1, 'c')):
        b += trans(x, ys[n1], ys[n2] - 1, INK, 1.8)
        b += T(x + 8, (ys[n1] + ys[n2]) / 2 + 4, lab, 11, INK, 'start', 700)
    return svg(250, 180, b)


def fig_q_levels():
    """문제: 에너지 준위와 전이 a~d(c는 흡수)."""
    ys = {4: 22, 3: 46, 2: 92, 1: 170}
    b = _levels_box(54, 250, ys)
    for x, n1, n2, lab in ((86, 2, 1, 'a'), (130, 3, 2, 'b'), (176, 1, 3, 'c'), (220, 4, 3, 'd')):
        end = ys[n2] - 1 if ys[n2] > ys[n1] else ys[n2] + 1
        b += trans(x, ys[n1], end, INK, 1.8)
        b += T(x + 8, (ys[n1] + ys[n2]) / 2 + 4, lab, 11, INK, 'start', 700)
    return svg(262, 180, b)


def fig_ex_star():
    """예제: 어떤 별빛의 흡수 스펙트럼과 원소 A, B, C의 방출 스펙트럼(별에는 A, B가 있다)."""
    b = ''
    x0, w, h = 50, 220, 18
    dark = [l for l, _ in EX_A] + [l for l, _ in EX_B]
    b += T(x0 - 8, 21, '별빛', 10, INK, 'end', 700) + strip(x0, 8, w, h, 400, 700, cont=True, dark=dark, lw=2.2)
    for k, (name, ls) in enumerate((('A', EX_A), ('B', EX_B), ('C', EX_C))):
        y = 44 + k * 28
        b += T(x0 - 8, y + 13, name, 11, INK, 'end', 700) + strip(x0, y, w, h, 400, 700, lines=ls, lw=2.6)
    b += nm_axis(x0, 44 + 3 * 28 + 2, w, 400, 700, (400, 500, 600, 700), 8.5).replace('파장(nm)', '')
    return svg(290, 150, b)


def _flame(cx, base, h=64):
    gid = _clip_id()
    return (f'<defs><linearGradient id="{gid}" x1="0" x2="0" y1="1" y2="0"><stop offset="0" stop-color="#f6b04a"/>'
            f'<stop offset="0.45" stop-color="#e8473a"/><stop offset="1" stop-color="#c62d2d" stop-opacity="0.85"/></linearGradient></defs>'
            f'<path d="M{cx},{base - h} C{cx + 6},{base - h * 0.62} {cx + 22},{base - h * 0.4} {cx + 18},{base - 12} '
            f'C{cx + 14},{base} {cx - 14},{base} {cx - 18},{base - 12} C{cx - 22},{base - h * 0.4} {cx - 6},{base - h * 0.62} {cx},{base - h} Z" '
            f'fill="url(#{gid})"/>' + rect(cx - 3, base - 2, 6, 10, '#9aa7c2', 'none', 1, 0))


FLAME_P = ((610.4, 0.35), (670.8, 1.0))
FLAME_Q = ((460.7, 0.55), (606.0, 0.6), (640.8, 0.9), (662.0, 0.7), (687.0, 0.6))


def fig_q_flame():
    """문제: 불꽃 반응 색이 모두 빨간 원소 P, Q와 그 선 스펙트럼."""
    b = ''
    for k, (name, ls) in enumerate((('P', FLAME_P), ('Q', FLAME_Q))):
        y = 6 + k * 58
        b += _flame(42, y + 48, 44) + T(12, y + 34, name, 11, INK, 'start', 700)
        b += strip(76, y + 18, 204, 20, 400, 700, lines=ls, lw=2.6)
    b += nm_axis(76, 6 + 2 * 58 + 2, 204, 400, 700, (400, 500, 600, 700), 8.5).replace('파장(nm)', '')
    return svg(290, 144, b)


def fig_q_balmer():
    """문제: 수소의 가시광선 영역 선 스펙트럼(p, q, r, s)."""
    b = ''
    x0, w = 14, 260
    b += strip(x0, 22, w, 26, 380, 700, lines=H_LINES, lw=2.8)
    for lam, lab in ((410.2, 'p'), (434.0, 'q'), (486.1, 'r'), (656.3, 's')):
        xx = x0 + (lam - 380) / 320 * w
        b += T(xx, 16, lab, 11, INK, weight=700)
    b += nm_axis(x0, 52, w, 380, 700, (400, 500, 600, 700), 8.5).replace('파장(nm)', '')
    b += T(x0 + w, 84, '파장(nm)', 8.5, MUTED, 'end')
    return svg(290, 90, b)
