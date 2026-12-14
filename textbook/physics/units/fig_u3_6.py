"""Ⅲ-6 특수 상대성 이론: 그림

색 약속: 속도 = 파랑 화살표, 가속도 = 초록 화살표, 빛 = 노랑 광선(RAY), 우주선·빛 시계 = 연한 회청색,
움직이는 쪽 관찰자 A = 주황 사람, 정지한 쪽 관찰자 B = 검정 사람, 고유 길이 = 회색 점선 윤곽,
뮤온 = 보라 점(μ), 대기 = 연한 파랑, 행성 P = 청록, 행성 Q = 연한 주황.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import panel
from units.fig_u3_1 import RAY

SHIP_FILL, SHIP_LINE, WIN = '#e8edf6', '#56657f', '#bcd3f0'
MIRROR = '#c9d3e0'
OBS_A, OBS_B = ORANGE, INK                 # 움직이는 쪽(A), 정지한 쪽(B)
MUON = PURPLE
AIR_TOP, AIR_BOT = '#f3f7fd', '#cfe0f6'
P_FILL, P_LINE = '#bfe3df', '#2f8a7f'
Q_FILL, Q_LINE = '#fbdcc0', '#c07a3a'
GHOST = '#9aa3b5'
_clip_n = [0]


def _clip_id():
    _clip_n[0] += 1
    return f'u36c{_clip_n[0]}'


# ── 공용 도구 ─────────────────────────────────────────────
def obs(x, feet, color=INK, label='', h=28, label_side='right', size=12):
    """관찰자(서 있는 사람). feet = 발 높이, h = 키"""
    k = h / 28
    hip, neck = feet - 10 * k, feet - 19 * k
    b = (line(x - 4 * k, feet, x, hip, color, 2.4) + line(x + 4 * k, feet, x, hip, color, 2.4)
         + line(x, hip, x, neck, color, 2.6)
         + line(x, neck + 2 * k, x - 6 * k, hip + 1 * k, color, 2) + line(x, neck + 2 * k, x + 6 * k, hip + 1 * k, color, 2)
         + circle(x, feet - 24 * k, 4.3 * k, color, 'none', 0))
    if label:
        if label_side == 'right':
            b += T(x + 9 * k, feet - 16 * k, label, size, color, 'start', 700)
        else:
            b += T(x - 9 * k, feet - 16 * k, label, size, color, 'end', 700)
    return b


def ship(x, y, L=150, H=40, k=1.0, dash=None, fill=SHIP_FILL, win=True, stroke=SHIP_LINE):
    """우주선 옆모습(오른쪽을 향함). (x, y) = 몸체 왼쪽 위, L = 정지했을 때의 길이(코 포함), H = 몸체 높이.
    k = 운동 방향으로 줄어든 비율(1이면 고유 길이). 날개는 위아래로 0.34H씩 나온다."""
    Lk = L * k
    nose = 0.26 * Lk
    xb = x + Lk - nose
    f = 'none' if dash else fill
    ds = f' stroke-dasharray="{dash}"' if dash else ''
    fy = 0.34 * H
    fin = (f'<path d="M{x + 0.22 * Lk:.1f},{y:.1f} L{x + 0.03 * Lk:.1f},{y - fy:.1f} L{x - 0.02 * Lk:.1f},{y - fy:.1f} '
           f'L{x:.1f},{y:.1f} Z M{x + 0.22 * Lk:.1f},{y + H:.1f} L{x + 0.03 * Lk:.1f},{y + H + fy:.1f} '
           f'L{x - 0.02 * Lk:.1f},{y + H + fy:.1f} L{x:.1f},{y + H:.1f} Z" fill="{"none" if dash else "#cdd6e6"}" '
           f'stroke="{stroke}" stroke-width="1.2" stroke-linejoin="round"{ds}/>')
    body = (f'<path d="M{x:.1f},{y:.1f} L{xb:.1f},{y:.1f} Q{x + Lk:.1f},{y:.1f} {x + Lk:.1f},{y + H / 2:.1f} '
            f'Q{x + Lk:.1f},{y + H:.1f} {xb:.1f},{y + H:.1f} L{x:.1f},{y + H:.1f} Z" fill="{f}" '
            f'stroke="{stroke}" stroke-width="1.3" stroke-linejoin="round"{ds}/>')
    b = fin + body
    if win and not dash:
        r = 0.15 * H
        for t in (0.42, 0.56, 0.70):
            b += f'<ellipse cx="{x + t * Lk:.1f}" cy="{y + 0.42 * H:.1f}" rx="{r * k:.1f}" ry="{r:.1f}" fill="{WIN}" stroke="{SHIP_LINE}" stroke-width="0.9"/>'
    return b


def vel(x1, x2, y, label, color=BLUE, size=12, above=True):
    """속도 화살표와 글자(화살표 가운데 위)"""
    ty = y - 7 if above else y + 16
    return arrow(x1, y, x2, y, color, 2.4, 9) + T((x1 + x2) / 2, ty, label, size, color, weight=700)


def light(x1, y1, x2, y2, w=2.2, head=8):
    return arrow(x1, y1, x2, y2, RAY, w, head)


def clock(cx, cy, r=10, hand=60, color=INK, fill='#fff'):
    """시계 그림. hand = 긴바늘 방향(도, 12시 = 0, 시계 방향)"""
    b = circle(cx, cy, r, fill, color, 1.3)
    for a in range(0, 360, 90):
        t = math.radians(a)
        b += line(cx + 0.72 * r * math.sin(t), cy - 0.72 * r * math.cos(t),
                  cx + 0.9 * r * math.sin(t), cy - 0.9 * r * math.cos(t), color, 1)
    t = math.radians(hand)
    b += line(cx, cy, cx + 0.72 * r * math.sin(t), cy - 0.72 * r * math.cos(t), color, 1.4)
    b += line(cx, cy, cx, cy - 0.45 * r, color, 1.6)
    return b


def planet(cx, cy, r, fill, stroke, label=None, k=1.0, size=12, label_dy=None):
    """행성. k = 운동 방향(가로)으로 줄어든 비율"""
    b = f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{r * k:.1f}" ry="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>'
    b += f'<ellipse cx="{cx - 0.3 * r * k:.1f}" cy="{cy - 0.35 * r:.1f}" rx="{0.28 * r * k:.1f}" ry="{0.18 * r:.1f}" fill="#fff" opacity="0.55"/>'
    if label:
        dy = r + 16 if label_dy is None else label_dy
        b += T(cx, cy + dy, label, size, stroke, weight=700)
    return b


def ground(x1, x2, y, label=None):
    b = floor(x1, x2, y)
    if label:
        b += T(x2 - 4, y + 22, label, 10.5, MUTED, 'end')
    return b


def sci_t(m, e):
    """그림 글자 속 m×10^e (위첨자)"""
    return f'{m}×10<tspan dy="-5" font-size="0.72em">{str(e).replace("-", "−")}</tspan><tspan dy="5">\u200b</tspan>'


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 142, 58, '#fff', color, 9, 2)
                + T(x + 71, 39, title, 12.5, color, weight=700) + T(x + 71, 59, subt, 10.5, MUTED))
    b = node_(4, '① 두 가설', '상대성 원리, 광속 불변', BLUE)
    b += node_(170, '② 시간 팽창', '움직이는 시계가 느리다', ORANGE)
    b += node_(336, '③ 길이 수축', '운동 방향으로 짧아진다', PURPLE)
    b += node_(502, '④ 사회에 미친 영향', 'GPS, 입자 가속기', GREEN)
    for x in (146, 312, 478):
        b += arrow(x + 1, 43, x + 23, 43, MUTED, 1.8, 8)
    b += line(8, 82, 142, 82, BLUE, 1.2) + T(75, 97, '출발점: 빛의 속력은 늘 c', 10.5, BLUE, weight=700)
    b += line(176, 82, 474, 82, PURPLE, 1.2) + T(325, 97, '증거: 뮤온이 지표면까지 내려온다', 10.5, PURPLE, weight=700)
    b += line(508, 82, 640, 82, GREEN, 1.2) + T(573, 97, '활용: 위성 시계 보정', 10.5, GREEN, weight=700)
    return svg(648, 104, b)


# ── 1. 관성계와 빛의 속력 ─────────────────────────────────
def _bus(x, y, w=228, h=70):
    """버스 단면(오른쪽이 앞). (x, y) = 왼쪽 위"""
    b = rect(x, y, w, h, '#f4f7fc', INK, 10, 1.4)
    b += line(x + w - 18, y + 4, x + w - 4, y + 30, MUTED, 1.1)
    b += line(x + 6, y + h - 12, x + w - 6, y + h - 12, MUTED, 1.2)
    b += line(x + 22, y + 10, x + w - 34, y + 10, GRAY, 2.2)
    for wx in (x + 42, x + w - 48):
        b += circle(wx, y + h + 2, 11, INK, 'none', 0) + circle(wx, y + h + 2, 4.5, '#fff', 'none', 0)
    return b


def _strap(sx, sy, deg):
    t = math.radians(deg)
    ex, ey = sx - 28 * math.sin(t), sy + 28 * math.cos(t)
    rx, ry = sx - 35 * math.sin(t), sy + 35 * math.cos(t)
    return line(sx, sy, ex, ey, '#7a6347', 2.2) + circle(rx, ry, 7, 'none', '#7a6347', 2.2)


def fig_frames():
    b = ''
    caps = ('(가) 등속 직선 운동하는 버스: 관성계', '(나) 속력이 빨라지는 버스: 관성계가 아니다')
    for k in range(2):
        ox = 4 + k * 320
        b += panel(ox, 4, 312, 178)
        bx, by = ox + 42, 56
        b += _bus(bx, by)
        if k == 0:
            b += vel(bx + 64, bx + 164, 36, '일정한 속도', BLUE, 11)
        else:
            b += arrow(bx + 64, 36, bx + 164, 36, GREEN, 2.4, 9) + T(bx + 114, 29, '가속도', 11, GREEN, weight=700)
        # 손잡이
        for sx in (bx + 78, bx + 150):
            b += _strap(sx, by + 10, 0 if k == 0 else 26)
        # 바닥의 공
        fy = by + 70 - 12
        if k == 0:
            b += circle(bx + 118, fy - 7, 7, '#e9b44c', INK, 1)
            b += T(ox + 156, 158, '손잡이는 똑바로, 공은 그대로 있다', 10.5, MUTED)
        else:
            b += circle(bx + 118, fy - 7, 7, '#e9b44c', INK, 1)
            b += arrow(bx + 108, fy - 7, bx + 72, fy - 7, MUTED, 1.4, 7)
            b += T(ox + 156, 158, '손잡이는 뒤로 기울고, 공은 뒤로 굴러간다', 10.5, MUTED)
        b += T(ox + 156, 176, caps[k], 11.5, INK, weight=700)
    return svg(640, 186, b)


def _cabin(x, y, w, h):
    """기차 객실 단면(오른쪽이 앞)"""
    b = rect(x, y, w, h, '#f4f7fc', INK, 8, 1.3)
    b += line(x + 5, y + h - 8, x + w - 5, y + h - 8, MUTED, 1)
    for wx in (x + 24, x + 52, x + w - 52, x + w - 24):
        b += circle(wx, y + h + 5, 6.5, INK, 'none', 0)
    return b


def fig_ball_light():
    b = ''
    caps = ('(가) 공을 던질 때', '(나) 빛을 비출 때')
    for k in range(2):
        ox = 4 + k * 320
        b += panel(ox, 4, 312, 196)
        cx, cy, cw, ch = ox + 22, 52, 200, 58
        b += _cabin(cx, cy, cw, ch)
        b += vel(cx + 60, cx + 140, 34, I('v'), BLUE, 13)
        b += ground(ox + 10, ox + 302, cy + ch + 12)
        feet = cy + ch - 8
        b += obs(cx + 28, feet, OBS_A, 'A', 30, 'left')
        b += obs(ox + 272, cy + ch + 12, OBS_B, 'B', 30, 'left')
        hy = feet - 16
        if k == 0:
            b += circle(cx + 46, hy, 5.5, '#e9b44c', INK, 1)
            b += arrow(cx + 55, hy, cx + 110, hy, BLUE, 2.2, 8) + T(cx + 117, hy + 4, I('u'), 13, BLUE, 'start', 700)
            rows = [('A가 잰 공의 속력', I('u')), ('B가 잰 공의 속력', f'{I("v")} + {I("u")}')]
        else:
            b += rect(cx + 34, hy - 4, 14, 8, '#4a5163', INK, 2, 0.8)
            b += light(cx + 50, hy, cx + cw - 6, hy, 2.4, 9)
            b += T(cx + 124, hy - 8, I('c'), 13, '#b07d10', weight=700)
            rows = [('A가 잰 빛의 속력', I('c')), ('B가 잰 빛의 속력', f'{I("c")} ({I("v")} + {I("c")}가 아니다)')]
        for j, (lab, val) in enumerate(rows):
            yy = 152 + 18 * j
            b += T(ox + 20, yy, lab + ':', 11, INK, 'start') + T(ox + 130, yy, val, 12, BLUE if k == 0 else '#b07d10', 'start', 700)
        b += T(ox + 156, 194, caps[k], 11.5, INK, weight=700)
    return svg(640, 204, b)


# ── 2. 시간 팽창 ─────────────────────────────────────────
def _lclock(x, y, w=56, h=104, op=1.0):
    """빛 시계를 실은 객실. 위 = 거울, 아래 = 광원·검출기. 돌려주는 값: (그림, 아래 점, 위 점)"""
    b = rect(x, y, w, h, SHIP_FILL, SHIP_LINE, 8, 1.3)
    b += rect(x + 7, y + 7, w - 14, 5, MIRROR, INK, 1, 0.8)
    b += rect(x + w / 2 - 8, y + h - 15, 16, 8, '#4a5163', INK, 2, 0.8)
    if op != 1:
        b = f'<g opacity="{op}">{b}</g>'
    return b, (x + w / 2, y + h - 15), (x + w / 2, y + 12)


def fig_light_clock():
    b = panel(4, 4, 170, 222) + panel(182, 4, 454, 222)
    # (가) A가 본 빛 시계
    g, lo, hi = _lclock(54, 46, 60, 112)
    b += g
    b += light(lo[0] - 5, lo[1], hi[0] - 5, hi[1] + 2) + light(hi[0] + 5, hi[1] + 2, lo[0] + 5, lo[1])
    b += T(48, 59, '거울', 10, MUTED, 'end') + T(48, 152, '광원', 10, MUTED, 'end')
    b += obs(140, 158, OBS_A, 'A', 30, 'left')
    b += line(20, 158, 160, 158, MUTED, 0.8, '3 3')
    b += T(89, 182, '빛은 위아래로 왕복한다', 10.5, MUTED)
    b += T(89, 218, '(가) 우주선 안의 A가 볼 때', 11.5, INK, weight=700)
    # (나) B가 본 빛 시계
    d = 132
    xs = [214 + d * i for i in range(3)]
    pts = []
    for i, x in enumerate(xs):
        g, lo, hi = _lclock(x, 46, 60, 112, 0.45 if i < 2 else 1.0)
        b += g
        pts.append(lo if i != 1 else hi)
    b += f'<g opacity="0.55">{line(pts[1][0], pts[1][1] + 2, pts[1][0], 143, GHOST, 1.2, "4 3")}</g>'
    b += light(pts[0][0], pts[0][1], pts[1][0], pts[1][1] + 2) + light(pts[1][0], pts[1][1] + 2, pts[2][0], pts[2][1])
    b += vel(250, 330, 30, I('v'), BLUE, 13)
    for x, s in zip(xs, ('① 빛이 나갈 때', '② 거울에 닿을 때', '③ 돌아올 때')):
        b += T(x + 30, 176, s, 10, MUTED)
    b += ground(190, 628, 196)
    b += obs(604, 196, OBS_B, 'B', 30, 'left')
    b += T(409, 218, '(나) 행성의 B가 볼 때: 빛의 경로가 더 길다', 11.5, INK, weight=700)
    return svg(640, 230, b)


def fig_mutual():
    b = ''
    caps = ('(가) B가 볼 때: A의 시계가 느리게 간다', '(나) A가 볼 때: B의 시계가 느리게 간다')
    for k in range(2):
        ox = 4 + k * 320
        b += panel(ox, 4, 312, 152)
        b += ship(ox + 128, 38, 140, 32)
        b += obs(ox + 164, 66, OBS_A, '', 18) + T(ox + 156, 58, 'A', 11, OBS_A, 'end', 700)
        b += planet(ox + 58, 112, 22, P_FILL, P_LINE)
        b += obs(ox + 58, 90, OBS_B, '', 22) + T(ox + 48, 79, 'B', 11, OBS_B, 'end', 700)
        slow_a = k == 0
        b += clock(ox + 290, 52, 11, 60 if slow_a else 130, OBS_A)
        b += T(ox + 290, 78, '느리게' if slow_a else '정상', 10, OBS_A, weight=700)
        b += clock(ox + 104, 84, 11, 130 if slow_a else 60, INK)
        b += T(ox + 104, 110, '정상' if slow_a else '느리게', 10, INK, weight=700)
        if k == 0:
            b += vel(ox + 160, ox + 240, 22, I('v'), BLUE, 13)
        else:
            b += vel(ox + 196, ox + 136, 124, I('v'), BLUE, 13)
        b += T(ox + 156, 149, caps[k], 11.5, INK, weight=700)
    return svg(640, 160, b)


def fig_dilation_graph():
    x0, y0, W, H = 46, 152, 232, 128
    ymax = 5.0
    b = ''
    for v in (1, 2, 3, 4, 5):
        yy = y0 - (v - 1) / (ymax - 1) * H
        b += line(x0, yy, x0 + W, yy, '#e4e8ef', 0.8) + T(x0 - 7, yy + 4, f'{v}', 10.5, MUTED, 'end')
    for i, s_ in enumerate(('0', '0.2' + I('c'), '0.4' + I('c'), '0.6' + I('c'), '0.8' + I('c'), I('c'))):
        xx = x0 + W * i / 5
        b += line(xx, y0, xx, y0 + 4, INK, 1) + T(xx, y0 + 18, s_, 10.5, MUTED)
    b += line(x0 + W, y0, x0 + W, y0 - H - 6, MUTED, 1, '4 3')
    pts = []
    n = 120
    for i in range(n + 1):
        beta = 0.979 * i / n
        g = 1 / math.sqrt(1 - beta * beta)
        pts.append((x0 + W * beta, y0 - (g - 1) / (ymax - 1) * H))
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    b += f'<path d="{d}" fill="none" stroke="{ORANGE}" stroke-width="2.6" stroke-linecap="round"/>'
    b += arrow(x0, y0, x0 + W + 18, y0, INK, 1.4, 8) + arrow(x0, y0, x0, y0 - H - 16, INK, 1.4, 8)
    b += T(x0 + W + 22, y0 + 4, '속력', 11, INK, 'start', 700)
    b += T(x0 + 6, y0 - H - 12, '늘어난 시간 ÷ 고유 시간(배)', 11, INK, 'start', 700)
    b += T(x0 + 24, y0 - 14, '일상의 속력: 거의 1배', 10.5, MUTED, 'start')
    b += T(x0 + 20, y0 - H + 30, '빛의 속력에 가까울수록', 10.5, ORANGE, 'start', 700)
    b += T(x0 + 20, y0 - H + 45, '급격히 커진다', 10.5, ORANGE, 'start', 700)
    return svg(330, 180, b)


# ── 3. 길이 수축 ─────────────────────────────────────────
def fig_contraction():
    b = panel(4, 4, 312, 222) + panel(324, 4, 312, 222)
    # (가) 우주선의 길이
    L, H, x = 196, 34, 58
    b += T(20, 26, '우주선이 정지해 있을 때', 10.5, MUTED, 'start', 700)
    b += ship(x, 46, L, H)
    b += dim(x, x + L, 106, '고유 길이', MUTED, size=10.5)
    k = 0.6
    b += T(20, 136, 'B에 대해 빠르게 움직일 때', 10.5, MUTED, 'start', 700)
    b += vel(206, 266, 131, I('v'), BLUE, 13)
    b += ship(x, 156, L, H, dash='4 3', stroke=GHOST)
    b += ship(x, 156, L, H, k)
    b += T(160, 220, '(가) B가 잰 우주선: 운동 방향으로만 짧다', 11.5, INK, weight=700)
    # (나) 행성 사이 거리
    ox = 324
    px, qx, py = ox + 52, ox + 262, 80
    b += T(ox + 16, 26, 'B가 잰 P와 Q 사이 거리', 10.5, MUTED, 'start', 700)
    b += planet(px, py, 20, P_FILL, P_LINE, 'P', label_dy=6)
    b += planet(qx, py, 20, Q_FILL, Q_LINE, 'Q', label_dy=6)
    b += obs(px, py - 20, OBS_B, 'B', 22)
    b += dim(px, qx, 116, '고유 길이', MUTED, size=10.5)
    b += T(ox + 16, 136, 'A가 잰 P와 Q 사이 거리', 10.5, MUTED, 'start', 700)
    b += arrow(ox + 300, 136, ox + 252, 136, BLUE, 2.4, 9) + T(ox + 244, 141, I('v'), 13, BLUE, 'end', 700)
    py2 = 178
    qx2 = px + (qx - px) * k
    b += circle(qx, py2, 20, 'none', GHOST, 1.1, '4 3')
    b += planet(px, py2, 20, P_FILL, P_LINE, 'P', k=k, label_dy=6)
    b += planet(qx2, py2, 20, Q_FILL, Q_LINE, 'Q', k=k, label_dy=6)
    b += T(ox + 156, 220, '(나) A가 잰 행성 사이 거리: 짧다', 11.5, INK, weight=700)
    return svg(640, 230, b)


def _air(x, y, w, h, cid):
    return (f'<defs><linearGradient id="{cid}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{AIR_TOP}"/><stop offset="1" stop-color="{AIR_BOT}"/></linearGradient></defs>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{cid})"/>')


def muon_dot(x, y, r=6):
    return circle(x, y, r, MUON, 'none', 0) + T(x + r + 3, y + 4, 'μ', 11, MUON, 'start', 700)


def fig_muon():
    b = panel(4, 4, 312, 262) + panel(324, 4, 312, 262)
    # (가) 지표면의 관찰자
    top, gy = 50, 212
    mx = 100
    b += _air(14, top, 292, gy - top, _clip_id())
    b += line(14, top, 306, top, '#9db6dc', 1, '5 4')
    b += T(300, top - 7, '지상 약 10 km', 10.5, MUTED, 'end')
    b += T(18, 20, '우주에서 온 입자', 10, '#d64545', 'start', 700)
    b += arrow(46, 26, mx - 9, top - 6, '#d64545', 2, 8)
    b += f'<circle cx="{mx}" cy="{top}" r="9" fill="#ffd6a0" opacity="0.8"/>'
    b += muon_dot(mx, top + 2)
    b += arrow(mx, top + 12, mx, gy - 9, MUON, 2, 9)
    b += line(mx - 14, top + 2, mx - 14, top + 30, '#d64545', 1.2) + line(mx - 18, top + 30, mx - 10, top + 30, '#d64545', 1.2)
    b += T(mx - 20, top + 21, '약 660 m', 10, '#d64545', 'end', 700)
    b += ground(14, 306, gy)
    b += rect(mx - 14, gy - 8, 28, 8, '#4a5163', INK, 2, 0.8)
    b += T(mx, gy + 18, '검출기', 10, MUTED)
    b += clock(198, 98, 12, 70, MUON)
    b += T(160, 128, '뮤온의 시간이', 10.5, MUON, 'start', 700) + T(160, 143, '느리게 간다', 10.5, MUON, 'start', 700)
    b += T(160, 164, '→ 수명이 길어져', 10.5, INK, 'start') + T(160, 179, '지표면까지 온다', 10.5, INK, 'start')
    b += obs(268, gy, OBS_B, '', 26)
    b += T(160, 254, '(가) 지표면의 관찰자가 볼 때', 11.5, INK, weight=700)
    # (나) 뮤온과 함께 움직이는 관찰자
    ox = 324
    mx2 = ox + 70
    gy2 = top + 58
    b += _air(ox + 10, top, 292, gy2 - top, _clip_id())
    b += line(ox + 10, top, ox + 302, top, '#9db6dc', 1, '5 4')
    b += ground(ox + 10, ox + 302, gy2)
    b += rect(mx2 - 14, gy2 - 8, 28, 8, '#4a5163', INK, 2, 0.8)
    b += muon_dot(mx2, top)
    b += clock(ox + 140, top - 22, 11, 70, MUON)
    b += T(ox + 158, top - 25, '수명은 그대로', 10.5, MUON, 'start', 700)
    b += T(ox + 158, top - 10, sci_t('2.2', -6) + ' s', 10.5, MUON, 'start', 700)
    for xx in (ox + 170, ox + 250):
        b += arrow(xx, gy2 + 58, xx, gy2 + 22, BLUE, 2.2, 8)
    b += T(ox + 210, gy2 + 46, I('v'), 13, BLUE, weight=700)
    b += T(ox + 210, gy2 + 78, '지표면이 뮤온 쪽으로 다가온다', 10.5, INK)
    b += T(ox + 156, 214, '대기의 두께가 짧아져(길이 수축)', 10.5, PURPLE, weight=700)
    b += T(ox + 156, 230, '수명 안에 지표면이 뮤온에 도달한다', 10.5, INK)
    b += T(ox + 156, 254, '(나) 뮤온과 함께 움직이는 관찰자가 볼 때', 11.5, INK, weight=700)
    return svg(640, 270, b)


# ── 4. 사회에 미친 영향 ──────────────────────────────────
def _sat(x, y, s=1.0):
    return (rect(x - 5 * s, y - 4 * s, 10 * s, 8 * s, '#c9ced8', INK, 1.5, 0.9)
            + rect(x - 19 * s, y - 3 * s, 12 * s, 6 * s, '#5a7fd0', INK, 0.5, 0.7)
            + rect(x + 7 * s, y - 3 * s, 12 * s, 6 * s, '#5a7fd0', INK, 0.5, 0.7))


def fig_gps():
    b = panel(4, 4, 632, 182)
    cid = _clip_id()
    b += f'<defs><clipPath id="{cid}"><rect x="5" y="5" width="300" height="180"/></clipPath></defs>'
    ex, ey, er, orb = 150, 330, 210, 300
    g = f'<circle cx="{ex}" cy="{ey}" r="{er}" fill="#cfe2f7" stroke="#4a6fb3" stroke-width="1.4"/>'
    g += '<path d="M60,170 Q90,148 120,158 Q150,140 190,152 Q220,148 240,170 Z" fill="#cfe8d0" stroke="none"/>'
    g += f'<circle cx="{ex}" cy="{ey}" r="{orb}" fill="none" stroke="{GRAY}" stroke-width="1" stroke-dasharray="5 4"/>'
    rx, ry = ex, ey - er
    sats = []
    for a in (-38, -8, 22):
        t = math.radians(a)
        sats.append((ex + orb * math.sin(t), ey - orb * math.cos(t)))
    for sx, sy in sats:
        g += line(sx, sy + 6, rx, ry - 6, RAY, 1.4, '5 4')
    for sx, sy in sats:
        g += _sat(sx, sy)
    g += rect(rx - 6, ry - 12, 12, 18, '#4a5163', INK, 2.5, 0.8) + rect(rx - 4, ry - 10, 8, 12, '#9fc1ef', 'none', 1, 0)
    b += f'<g clip-path="url(#{cid})">{g}</g>'
    b += T(rx + 12, ry - 2, '수신기', 10.5, INK, 'start', 700)
    b += T(sats[1][0] + 16, sats[1][1] + 20, 'GPS 위성', 10.5, INK, 'start', 700)
    b += T(160, 178, '지구', 10.5, '#4a6fb3', weight=700)

    def row(y, head, value, body, color):
        return (rect(318, y, 308, 46, '#fff', color, 6, 1.4)
                + T(330, y + 18, head, 11, color, 'start', 700) + T(616, y + 18, value, 11.5, color, 'end', 700)
                + T(330, y + 36, body, 10.5, MUTED, 'start'))
    b += row(10, '위성의 빠른 운동', '하루 약 7 μs 느려짐', '특수 상대성 이론: 움직이는 시계는 느리게 간다', ORANGE)
    b += row(62, '약한 중력(높은 곳)', '하루 약 45 μs 빨라짐', '일반 상대성 이론: 중력이 약하면 시계가 빨리 간다', BLUE)
    b += rect(318, 114, 308, 66, '#f6f8fb', INK, 6, 1.6)
    b += T(330, 134, '합: 위성 시계가 하루 약 38 μs 빨리 간다', 11.5, INK, 'start', 700)
    b += T(330, 153, '보정하지 않으면 위치 오차가 하루에 10 km 넘게', 10.5, INK, 'start')
    b += T(330, 169, '쌓인다 → 발사 전에 조금 느리게 가도록 맞춘다', 10.5, INK, 'start')
    return svg(640, 190, b)


# ── 예제·문제 그림 ───────────────────────────────────────
def fig_ex_rocket():
    b = ''
    b += ship(40, 40, 150, 40)
    b += obs(72, 74, OBS_A, '', 22) + T(64, 62, 'A', 11, OBS_A, 'end', 700)
    b += light(194, 60, 292, 60, 2.4, 9) + T(244, 52, '빛', 11, '#b07d10', weight=700)
    b += vel(70, 150, 18, '0.5' + I('c'), BLUE, 12)
    b += ground(10, 310, 120)
    b += obs(270, 120, OBS_B, 'B', 26, 'left')
    return svg(320, 132, b)


def fig_ex_clock():
    b = ''
    g, lo, hi = _lclock(26, 22, 40, 82)
    b += g + light(lo[0] - 4, lo[1], hi[0] - 4, hi[1] + 2, 2, 7) + light(hi[0] + 4, hi[1] + 2, lo[0] + 4, lo[1], 2, 7)
    b += T(46, 124, '(가) A가 본 경로', 10.5, INK, weight=700)
    d = 72
    xs = [104 + d * i for i in range(3)]
    pts = []
    for i, x in enumerate(xs):
        g, lo, hi = _lclock(x, 22, 40, 82, 0.45 if i < 2 else 1.0)
        b += g
        pts.append(lo if i != 1 else hi)
    b += light(pts[0][0], pts[0][1], pts[1][0], pts[1][1] + 2, 2, 7) + light(pts[1][0], pts[1][1] + 2, pts[2][0], pts[2][1], 2, 7)
    b += vel(130, 190, 12, I('v'), BLUE, 12)
    b += T(214, 124, '(나) B가 본 경로', 10.5, INK, weight=700)
    return svg(320, 132, b)


def fig_ex_trip():
    b = ''
    b += planet(36, 72, 26, P_FILL, P_LINE, 'P', label_dy=7)
    b += planet(286, 72, 26, Q_FILL, Q_LINE, 'Q', label_dy=7)
    b += obs(36, 46, OBS_B, 'B', 22)
    b += ship(98, 52, 110, 30)
    b += obs(122, 77, OBS_A, '', 18) + T(114, 68, 'A', 11, OBS_A, 'end', 700)
    b += vel(120, 190, 26, I('v'), BLUE, 12)
    return svg(320, 108, b)


def fig_q_perp():
    b = ''
    x, y, w, h = 40, 34, 190, 64
    b += ship(x, y, w, h, win=False)
    b += rect(x + 84, y + 8, 30, 5, MIRROR, INK, 1, 0.8) + T(x + 120, y + 15, 'M', 11, INK, 'start', 700)
    b += rect(x + 91, y + h - 15, 16, 8, '#4a5163', INK, 2, 0.8) + T(x + 113, y + h - 7, 'S', 11, INK, 'start', 700)
    b += light(x + 95, y + h - 15, x + 95, y + 15, 2, 7) + light(x + 103, y + 15, x + 103, y + h - 15, 2, 7)
    b += obs(x + 44, y + h - 6, OBS_A, 'A', 24)
    b += vel(x + w + 8, x + w + 70, y + h / 2, '0.6' + I('c'), BLUE, 12)
    b += ground(10, 310, 150)
    b += obs(280, 150, OBS_B, 'B', 26, 'left')
    return svg(320, 160, b)


def fig_q_two_ships():
    b = ''
    b += ship(30, 26, 130, 30) + T(24, 46, 'A', 12, OBS_A, 'end', 700)
    b += vel(176, 236, 41, '0.5' + I('c'), BLUE, 12)
    b += ship(30, 92, 130, 30) + T(24, 112, 'B', 12, OBS_A, 'end', 700)
    b += vel(176, 286, 107, '0.8' + I('c'), BLUE, 12)
    b += ground(10, 310, 160)
    b += obs(290, 160, OBS_B, 'C', 26, 'left')
    return svg(320, 172, b)


def fig_q_square():
    b = ''
    x, y, w, h = 40, 34, 190, 64
    b += ship(x, y, w, h, win=False)
    b += rect(x + 92, y + 14, 36, 36, '#fde3c8', ORANGE, 2, 1.4)
    b += obs(x + 50, y + h - 6, OBS_A, 'A', 24)
    b += vel(x + w + 8, x + w + 70, y + h / 2, I('v'), BLUE, 13)
    b += ground(10, 310, 150)
    b += obs(280, 150, OBS_B, 'B', 26, 'left')
    return svg(320, 160, b)


def fig_q_square_choices():
    """정사각형 판의 모양 고르기: ①~⑤ (A가 잰 모양, B가 잰 모양)"""
    s, n = 30, 18
    shapes = {'sq': (s, s), 'narrow': (n, s), 'flat': (s, n)}
    opts = [('sq', 'sq'), ('sq', 'narrow'), ('sq', 'flat'), ('narrow', 'sq'), ('narrow', 'narrow')]
    b = ''
    for i, (a, bb) in enumerate(opts):
        ox = 4 + i * 126
        b += rect(ox, 4, 118, 70, '#fff', '#d5dbe6', 6, 1)
        b += T(ox + 12, 22, '①②③④⑤'[i], 13, INK, 'start', 700)
        for j, (key, who) in enumerate(((a, 'A'), (bb, 'B'))):
            w, h = shapes[key]
            cx = ox + 46 + j * 44
            b += rect(cx - w / 2, 44 - h / 2, w, h, '#fde3c8', ORANGE, 2, 1.3)
            b += T(cx, 70, who, 10.5, OBS_A if who == 'A' else OBS_B, weight=700)
    return svg(636, 78, b)
