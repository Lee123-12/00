"""Ⅲ-2 빛의 굴절과 볼록렌즈: 그림

색 약속: 광선 = 노랑(흰빛) 또는 광선마다 빨강 ①·파랑 ②·초록 ③, 허상을 찾는 연장선 = 같은 색 점선,
법선 = 회색 점선, 각 = 보라 호, 물체 = 검정 화살표, 실상 = 주황 화살표, 허상 = 주황 점선 화살표,
물 = 연한 파랑, 유리·렌즈 = 연한 청회색
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u2_1 import panel
from units.fig_u3_1 import RAY, pl

R1, R2, R3 = '#d64545', '#3a6fd8', '#2e9e5b'     # 광선 ①, ②, ③
WATER = '#e2f0fb'
GLASS = '#e8eef6'
LENS = '#d7e7f5'
LENS_LINE = '#6f93b8'
IMG = ORANGE
PR = '#f2a7c3'                                    # 감광제
W_FRONT = '#4f7ec2'                               # 파면
_clip_n = [0]


def _clip_id():
    """책 전체에서 겹치지 않는 clipPath 이름."""
    _clip_n[0] += 1
    return f'u32c{_clip_n[0]}'


# ── 공용 도구 ─────────────────────────────────────────────
def ray_seg(x1, y1, x2, y2, color=RAY, w=2.0, mid=True, dash=None, at=0.5):
    """광선 한 토막. mid=True이면 at 위치에 화살촉을 단다."""
    b = line(x1, y1, x2, y2, color, w, dash)
    if mid:
        L = math.hypot(x2 - x1, y2 - y1)
        if L > 24:
            ux, uy = (x2 - x1) / L, (y2 - y1) / L
            mx, my = x1 + (x2 - x1) * at, y1 + (y2 - y1) * at
            b += arrow(mx - ux * 7, my - uy * 7, mx + ux * 5, my + uy * 5, color, w, 9)
    return b


def angle_arc(cx, cy, r, a0, a1, label, color=PURPLE, lx=None, ly=None, size=12):
    """각 표시 호. 각도는 화면 기준(0° = 오른쪽, 시계 방향으로 증가)."""
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    sweep = 1 if a1 > a0 else 0
    b = f'<path d="M{x0:.1f},{y0:.1f} A{r},{r} 0 0 {sweep} {x1:.1f},{y1:.1f}" fill="none" stroke="{color}" stroke-width="1.4"/>'
    if label:
        am = math.radians((a0 + a1) / 2)
        tx = cx + (r + 11) * math.cos(am) if lx is None else lx
        ty = cy + (r + 11) * math.sin(am) + 4 if ly is None else ly
        b += T(tx, ty, label, size, color, weight=700)
    return b


def lens(cx, cy, h, w=13, cover=None):
    """볼록렌즈. cover='lower'이면 아래쪽 절반을 종이로 가린다."""
    t, bt = cy - h / 2, cy + h / 2
    b = (f'<path d="M{cx},{t:.1f} Q{cx + w},{cy} {cx},{bt:.1f} Q{cx - w},{cy} {cx},{t:.1f} Z" '
         f'fill="{LENS}" stroke="{LENS_LINE}" stroke-width="1.4"/>')
    b += line(cx, t, cx, bt, LENS_LINE, 0.8, '2 3')
    if cover == 'lower':
        b += rect(cx - 9, cy + 1, 18, h / 2 + 4, '#c9c2b2', INK, 1, 1.1)
    return b


def optic_axis(x1, x2, cy):
    return line(x1, cy, x2, cy, GRAY, 1, '6 4')


def focus_marks(cx, cy, f, two=True, size=10.5):
    b = ''
    for s in (-1, 1):
        b += circle(cx + s * f, cy, 2.6, INK, 'none', 0) + T(cx + s * f, cy + 15, 'F', size, INK, weight=700, halo=True)
        if two:
            b += circle(cx + s * 2 * f, cy, 2.6, MUTED, 'none', 0)
            b += T(cx + s * 2 * f, cy + 15, '2F', size, MUTED, weight=700, halo=True)
    return b


def up_arrow(x, cy, h, color=INK, w=3, dash=None):
    """광축 위의 x에서 높이 h인 화살표(h < 0이면 아래로, 거꾸로 선 상)."""
    if abs(h) < 1:
        return ''
    head = min(9, abs(h) * 0.5)
    tip = cy - h
    base = tip + (head if h > 0 else -head)
    b = line(x, cy, x, base, color, w, dash)
    b += poly([(x, tip), (x - head * 0.55, base), (x + head * 0.55, base)], color)
    return b


def image_of(a, f, ho):
    """얇은 렌즈의 상(그림을 정확히 그리기 위한 계산). a = 물체 거리, 반환 (b, hi). b < 0이면 허상."""
    if abs(a - f) < 1e-9:
        return None, None
    b = a * f / (a - f)
    return b, -ho * b / a


def trace(cx, cy, f, a, ho, x_left, x_right, rays=(1, 2, 3), labels=True, w=1.8, extend=True):
    """물체(렌즈 왼쪽 a, 높이 ho)에서 나온 대표 광선과 상을 그린다."""
    xo, yo = cx - a, cy - ho
    b_img, hi = image_of(a, f, ho)
    out = ''
    if 1 in rays:   # ① 광축에 나란히 → 뒤쪽 초점을 지난다
        out += ray_seg(xo, yo, cx, yo, R1, w)
        dx, dy = f, ho                      # (cx, yo) → (cx + f, cy)
        k = (x_right - cx) / dx
        out += ray_seg(cx, yo, cx + dx * k, yo + dy * k, R1, w, at=0.35)
        if b_img is not None and b_img < 0 and extend:
            out += line(cx, yo, cx + b_img, cy - hi, R1, 1.3, '5 4')
    if 2 in rays:   # ② 렌즈 중심 → 곧게
        k = (x_right - xo) / a
        out += ray_seg(xo, yo, xo + a * k, yo + ho * k, R2, w, at=0.3)
        if b_img is not None and b_img < 0 and extend:
            out += line(xo, yo, cx + b_img, cy - hi, R2, 1.3, '5 4')
    if 3 in rays and b_img is not None and a > f:   # ③ 앞쪽 초점을 지나 → 광축에 나란히
        y_l = cy + ho * f / (a - f)
        out += ray_seg(xo, yo, cx, y_l, R3, w, at=0.45)
        out += ray_seg(cx, y_l, x_right, y_l, R3, w, at=0.4)
    if labels:
        for n, (col, dy) in enumerate(((R1, -8), (R2, 14), (R3, 30)), 1):
            if n in rays and not (n == 3 and (b_img is None or a <= f)):
                out += T(xo + 14, yo + dy, '①②③'[n - 1], 11, col, weight=700)
    return out, b_img, hi


def lens_case(ox, oy, w, h, f, a, ho, cap, cy_off=0.42, rays=(1, 2, 3), cover=None, obj_label=True,
              show_img=True):
    """볼록렌즈 상 작도 한 칸. show_img=False이면 상을 그리지 않는다(문제 그림)."""
    cx, cy = ox + w / 2, oy + h * cy_off
    b = panel(ox, oy, w, h)
    b += optic_axis(ox + 6, ox + w - 6, cy)
    b += lens(cx, cy, min(h * 0.78, 2.6 * ho + 30), cover=cover)
    b += focus_marks(cx, cy, f)
    rs, bi, hi = trace(cx, cy, f, a, ho, ox + 6, ox + w - 6, rays=rays, labels=False)
    cid = _clip_id()
    b += (f'<clipPath id="{cid}"><rect x="{ox + 2}" y="{oy + 2}" width="{w - 4}" height="{h - 4}"/></clipPath>'
          f'<g clip-path="url(#{cid})">{rs}</g>')
    b += up_arrow(cx - a, cy, ho, INK)
    if obj_label:
        b += T(cx - a - 6, cy - ho / 2 + 4, '물체', 10, INK, 'end', 700)
    if bi is not None and show_img:
        b += up_arrow(cx + bi, cy, hi, IMG, 3, None if bi > 0 else '4 3')
    if cap:
        b += T(ox + w / 2, oy + h + 16, cap, 11.5, INK, weight=700)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node_(x, title, subt, color):
        return (rect(x, 14, 142, 58, '#fff', color, 9, 2)
                + T(x + 71, 39, title, 12.5, color, weight=700) + T(x + 71, 59, subt, 10.5, MUTED))
    b = node_(4, '① 빛의 굴절', '굴절 법칙, 굴절률', BLUE)
    b += node_(170, '② 볼록렌즈', '초점, 광선 추적', PURPLE)
    b += node_(336, '③ 상의 종류', '실상·허상, 물체 위치', ORANGE)
    b += node_(502, '④ 광학 기술', '포토리소그래피', GREEN)
    for x in (146, 312, 478):
        b += arrow(x + 1, 43, x + 23, 43, MUTED, 1.8, 8)
    return svg(648, 86, b)


# ── 1. 빛의 굴절 ──────────────────────────────────────────
def _refr_panel(ox, top_n, bot_n, from_top, ang_top, cap):
    """경계에서의 굴절 한 칸. ang_top = 위 매질에서 광선이 법선과 이루는 각(도)."""
    b = panel(ox, 4, 312, 196)
    yb = 104
    b += f'<rect x="{ox + 2}" y="{yb}" width="308" height="94" fill="{WATER}"/>'
    b += line(ox + 2, yb, ox + 310, yb, '#7fa7c9', 1.4)
    b += T(ox + 300, 26, '공기', 11, MUTED, 'end', 700) + T(ox + 300, yb + 84, '물', 11, '#3d6f99', 'end', 700)
    cx = ox + 156
    b += line(cx, 22, cx, 190, GRAY, 1.1, '5 4') + T(cx + 4, 20, '법선', 10, MUTED, 'start')
    st = math.sin(math.radians(ang_top))
    ang_bot = math.degrees(math.asin(st * top_n / bot_n))
    L = 96
    pt = (cx - L * math.sin(math.radians(ang_top)), yb - L * math.cos(math.radians(ang_top)))
    pb = (cx - L * math.sin(math.radians(ang_bot)), yb + L * math.cos(math.radians(ang_bot)))
    qt = (cx + L * math.sin(math.radians(ang_top)), yb - L * math.cos(math.radians(ang_top)))
    qb = (cx + L * math.sin(math.radians(ang_bot)), yb + L * math.cos(math.radians(ang_bot)))
    if from_top:
        b += ray_seg(pt[0], pt[1], cx, yb, RAY, 2.4)
        b += ray_seg(cx, yb, qb[0], qb[1], RAY, 2.4)
        b += f'<g opacity="0.35">{ray_seg(cx, yb, qt[0], qt[1], RAY, 1.6)}</g>'
        b += angle_arc(cx, yb, 34, -90 - ang_top, -90, I('i'), PURPLE)
        b += angle_arc(cx, yb, 34, 90 - ang_bot, 90, I('r'), PURPLE)
        b += T(pt[0] - 2, pt[1] - 6, '입사 광선', 10, '#a37512', 'middle', 700)
        b += T(qb[0] + 4, qb[1] - 4, '굴절 광선', 10, '#a37512', 'start', 700)
        b += T(qt[0] - 8, qt[1] - 6, '반사 광선', 10, MUTED, 'middle')
    else:
        b += ray_seg(pb[0], pb[1], cx, yb, RAY, 2.4)
        b += ray_seg(cx, yb, qt[0], qt[1], RAY, 2.4)
        b += angle_arc(cx, yb, 34, 90, 90 + ang_bot, I('i'), PURPLE)
        b += angle_arc(cx, yb, 34, -90, -90 + ang_top, I('r'), PURPLE)
        b += T(pb[0] - 4, pb[1] + 14, '입사 광선', 10, '#a37512', 'middle', 700)
        b += T(qt[0] + 4, qt[1] + 2, '굴절 광선', 10, '#a37512', 'start', 700)
    b += T(ox + 156, 220, cap, 11.5, INK, weight=700)
    return b


def fig_refraction():
    b = _refr_panel(4, 1.0, 1.33, True, 50, '(가) 공기 → 물: 법선 쪽으로 꺾인다')
    b += _refr_panel(324, 1.0, 1.33, False, 50, '(나) 물 → 공기: 법선에서 멀어진다')
    return svg(640, 226, b)


def fig_wavefront():
    b = panel(4, 4, 404, 206)
    yb = 106
    b += f'<rect x="6" y="{yb}" width="400" height="102" fill="{GLASS}"/>'
    b += line(6, yb, 406, yb, '#7fa7c9', 1.4)
    b += T(20, 24, '매질 1(공기)', 10.5, MUTED, 'start', 700) + T(20, yb + 92, '매질 2(유리)', 10.5, '#4f6b88', 'start', 700)
    i, n = math.radians(50), 1.5
    r = math.asin(math.sin(i) / n)
    lam1 = 30
    lam2 = lam1 / n
    step = lam1 / math.sin(i)
    body = ''
    for k in range(-6, 14):
        xk = 60 + k * step
        body += line(xk, yb, xk + 140 * math.cos(i), yb - 140 * math.sin(i), W_FRONT, 1.6)
        body += line(xk, yb, xk - 140 * math.cos(r), yb + 140 * math.sin(r), W_FRONT, 1.6)
    b += (f'<clipPath id="u32wf"><rect x="6" y="6" width="400" height="202"/></clipPath>'
          f'<g clip-path="url(#u32wf)">{body}</g>')
    # 진행 방향
    px, py = 150, yb
    b += arrow(px - 70 * math.sin(i), py - 70 * math.cos(i), px - 6 * math.sin(i), py - 6 * math.cos(i), RED, 2.4, 9)
    b += arrow(px, py, px + 70 * math.sin(r), py + 70 * math.cos(r), RED, 2.4, 9)
    b += line(px, yb - 60, px, yb + 60, GRAY, 1, '4 3')
    # 파장 표시
    b += T(330, 60, '파면 사이 = 파장', 10.5, MUTED, 'middle', halo=True)
    b += T(330, 78, f'{sb("λ", "1")}: 길다', 11, INK, 'middle', 700, halo=True)
    b += T(330, 160, f'{sb("λ", "2")}: 짧다', 11, INK, 'middle', 700, halo=True)
    # 오른쪽 설명
    tx = 420
    b += rect(tx, 4, 216, 206, '#fff', '#d5dbe6', 6, 1)
    lines = [('속력', f'{sb("v", "1")} > {sb("v", "2")}', '유리에서 느려진다'),
             ('파장', f'{sb("λ", "1")} > {sb("λ", "2")}', '파면 간격이 좁아진다'),
             ('진동수', f'{sb("f", "1")} = {sb("f", "2")}', '빛을 낸 광원이 정한다'),
             ('방향', '법선 쪽으로', '먼저 닿은 쪽이 먼저 느려진다')]
    for k, (a_, b_, c_) in enumerate(lines):
        y = 34 + 46 * k
        b += T(tx + 12, y, a_, 11.5, BLUE, 'start', 700) + T(tx + 70, y, b_, 12, INK, 'start', 700)
        b += T(tx + 12, y + 18, c_, 10.5, MUTED, 'start')
    return svg(640, 214, b)


def fig_apparent():
    # (가) 물속 동전
    b = panel(4, 4, 312, 180)
    ys = 80
    b += f'<rect x="6" y="{ys}" width="308" height="102" fill="{WATER}"/>'
    b += line(6, ys, 314, ys, '#7fa7c9', 1.4)
    b += T(300, 24, '공기', 11, MUTED, 'end', 700) + T(300, ys + 92, '물', 11, '#3d6f99', 'end', 700)
    coin = (110, 168)
    sx = 170
    ang_w = math.atan2(sx - coin[0], coin[1] - ys)
    ang_a = math.asin(min(0.99, 1.33 * math.sin(ang_w)))
    L = 80
    ex, ey = sx + L * math.sin(ang_a), ys - L * math.cos(ang_a)
    b += line(sx, ys - 54, sx, ys + 54, GRAY, 1, '4 3')
    b += ray_seg(coin[0], coin[1], sx, ys, RAY, 2.4)
    b += ray_seg(sx, ys, ex, ey, RAY, 2.4)
    # 눈으로 들어온 광선을 거꾸로 늘인 선: 동전 바로 위에서 만난다
    t = (sx - coin[0]) / math.sin(ang_a)
    ax_, ay_ = coin[0], ys + t * math.cos(ang_a)
    b += line(sx, ys, ax_, ay_, MUTED, 1.4, '5 4')
    b += f'<ellipse cx="{coin[0]}" cy="{coin[1]}" rx="15" ry="5" fill="#d9a441" stroke="{INK}" stroke-width="1"/>'
    b += (f'<ellipse cx="{ax_:.1f}" cy="{ay_:.1f}" rx="15" ry="5" fill="#d9a441" opacity="0.5" '
          f'stroke="{INK}" stroke-width="1" stroke-dasharray="3 2"/>')
    b += T(coin[0] - 20, coin[1] + 4, '실제 동전', 10.5, INK, 'end', 700)
    b += T(ax_ - 20, ay_ + 4, '보이는 동전', 10.5, MUTED, 'end', 700)
    # 눈
    b += f'<ellipse cx="{ex + 10:.1f}" cy="{ey - 7:.1f}" rx="12" ry="7" fill="#fff" stroke="{INK}" stroke-width="1.2"/>'
    b += circle(ex + 8, ey - 7, 3.4, INK, 'none', 0)
    b += T(160, 202, '(가) 물속 동전이 떠올라 보인다', 11.5, INK, weight=700)
    # (나) 컵 속 빨대
    b += panel(324, 4, 312, 180)
    gx1, gx2, gt, gb = 350, 502, 28, 172
    wl = 96
    k = (wl - gt) / (gb - gt) * 6
    b += poly([(gx1 + k, wl), (gx2 - k, wl), (gx2 - 6, gb), (gx1 + 6, gb)], WATER)
    b += line(gx1 + k, wl, gx2 - k, wl, '#7fa7c9', 1.4)
    b += f'<path d="M{gx1},{gt} L{gx1 + 6},{gb} L{gx2 - 6},{gb} L{gx2},{gt}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    # 빨대: 물 밖은 그대로, 물속 부분은 떠올라 덜 기울어 보인다
    top, hit = (530, 16), (440, wl)
    dx, dy = hit[0] - top[0], hit[1] - top[1]
    real_end = (386, wl + dy / dx * (386 - hit[0]))
    b += line(*top, *hit, '#c0392b', 7)
    b += line(*hit, *real_end, '#c0392b', 2.2, '5 4')
    b += line(*hit, 382, 128, '#c0392b', 7)
    lx = 520
    b += line(lx, 100, lx + 20, 100, '#c0392b', 7) + T(lx + 26, 104, '보이는 빨대', 10, INK, 'start', 700)
    b += line(lx, 120, lx + 20, 120, '#c0392b', 2.2, '5 4') + T(lx + 26, 124, '실제 빨대', 10, INK, 'start', 700)
    b += T(574, 150, '물속 부분이 떠올라', 10, MUTED, 'middle') + T(574, 165, '꺾여 보인다', 10, MUTED, 'middle')
    b += T(480, 202, '(나) 컵 속 빨대가 꺾여 보인다', 11.5, INK, weight=700)
    return svg(640, 208, b)


# ── 2. 볼록렌즈 ───────────────────────────────────────────
def fig_convex_focus():
    b = ''
    # (가) 평행 광선이 초점에 모인다
    b += panel(4, 4, 210, 176)
    cx, cy, f = 100, 90, 70
    b += optic_axis(10, 208, cy) + lens(cx, cy, 120)
    for y in (-44, -22, 0, 22, 44):
        b += ray_seg(14, cy + y, cx, cy + y, RAY, 1.8)
        k = (204 - cx) / f
        b += ray_seg(cx, cy + y, cx + f * k, cy + y - y * k, RAY, 1.8, at=0.4)
    b += circle(cx + f, cy, 3, INK, 'none', 0) + T(cx + f, cy + 16, 'F', 11, INK, weight=700)
    b += dim(cx, cx + f, cy + 64, '초점 거리 ' + I('f'), MUTED)
    b += T(109, 198, '(가) 나란한 빛이 초점에 모인다', 11, INK, weight=700)
    # (나) 초점에서 나온 빛
    b += panel(218, 4, 210, 176)
    cx2 = 324
    b += optic_axis(224, 422, cy) + lens(cx2, cy, 120)
    for y in (-44, -22, 0, 22, 44):
        b += ray_seg(cx2 - f, cy, cx2, cy + y, RAY, 1.8, at=0.6)
        b += ray_seg(cx2, cy + y, 418, cy + y, RAY, 1.8)
    b += circle(cx2 - f, cy, 3, INK, 'none', 0) + T(cx2 - f, cy + 16, 'F', 11, INK, weight=700)
    b += T(323, 198, '(나) 초점에서 나온 빛은 나란해진다', 11, INK, weight=700)
    # (다) 프리즘을 쌓은 것과 같다
    b += panel(432, 4, 204, 176)
    px = 534
    b += poly([(px, 22), (px + 14, 64), (px - 14, 64)], GLASS, LENS_LINE, 1.2)
    b += poly([(px - 14, 72), (px + 14, 72), (px + 14, 108), (px - 14, 108)], GLASS, LENS_LINE, 1.2)
    b += poly([(px - 14, 116), (px + 14, 116), (px, 158)], GLASS, LENS_LINE, 1.2)
    for y, dy in ((40, 28), (90, 0), (140, -28)):
        b += ray_seg(440, y, px - 6, y, RAY, 1.8)
        b += ray_seg(px + 6, y, 626, y + dy * 2.6, RAY, 1.8, at=0.6)
    b += T(534, 198, '(다) 프리즘을 쌓은 것과 같다', 11, INK, weight=700)
    return svg(640, 204, b)


def fig_three_rays():
    cx, cy, f = 320, 104, 80
    b = panel(4, 4, 632, 206)
    b += optic_axis(10, 630, cy) + lens(cx, cy, 170)
    b += focus_marks(cx, cy, f)
    rs, bi, hi = trace(cx, cy, f, 200, 52, 10, 630, labels=False, w=2.2)
    cid = _clip_id()
    b += (f'<clipPath id="{cid}"><rect x="6" y="6" width="628" height="202"/></clipPath>'
          f'<g clip-path="url(#{cid})">{rs}</g>')
    b += up_arrow(cx - 200, cy, 52, INK) + T(cx - 206, cy - 26, '물체', 11, INK, 'end', 700)
    b += up_arrow(cx + bi, cy, hi, IMG) + T(cx + bi, cy + 58, '상(실상)', 11, IMG, weight=700)
    for (x, y, t, col) in ((150, cy - 60, '①', R1), (262, cy - 24, '②', R2), (176, cy - 8, '③', R3)):
        b += T(x, y, t, 13, col, weight=700)
    b += T(20, 162, '① 광축에 나란히 들어온 빛 → 뒤쪽 초점을 지난다', 10.5, R1, 'start', 700)
    b += T(20, 180, '② 렌즈 중심을 지나는 빛 → 곧게 지나간다', 10.5, R2, 'start', 700)
    b += T(20, 198, '③ 앞쪽 초점을 지나 들어온 빛 → 광축에 나란히 나간다', 10.5, R3, 'start', 700)
    return svg(640, 214, b)


def fig_cases():
    b = ''
    f, ho = 44, 22
    cases = ((4, 4, 2.6, '(가) 물체가 2F 밖: 작고 거꾸로 선 실상'),
             (324, 4, 1.5, '(나) 물체가 F와 2F 사이: 크고 거꾸로 선 실상'),
             (4, 186, 1.0, '(다) 물체가 F에: 상이 생기지 않는다'),
             (324, 186, 0.6, '(라) 물체가 F 안쪽: 크고 바로 선 허상'))
    for ox, oy, k, cap in cases:
        rays = (1, 2) if k <= 1.0 else (1, 2, 3)
        b += lens_case(ox, oy, 312, 150, f, k * f, ho, cap, cy_off=0.4 if k != 0.6 else 0.6, rays=rays)
    return svg(640, 360, b)


# ── 4. 광학 기술과 포토리소그래피 ─────────────────────────
def _pattern(x, y, s, color, rot=False):
    """비대칭 회로 무늬(뒤집힘을 알아보도록 F 꼴). s = 한 칸 크기."""
    cells = [(0, 0, 1, 5), (1, 0, 3, 1), (1, 2, 2, 1)]
    b = ''
    for cx_, cy_, w_, h_ in cells:
        if rot:
            cx_, cy_ = 4 - cx_ - w_, 5 - cy_ - h_
        b += f'<rect x="{x + cx_ * s:.1f}" y="{y + cy_ * s:.1f}" width="{w_ * s:.1f}" height="{h_ * s:.1f}" fill="{color}"/>'
    return b


def fig_litho():
    b = panel(4, 4, 632, 164)
    cy = 92
    # 광원
    b += rect(14, cy - 26, 34, 52, '#4a5163', INK, 4, 1.2)
    b += T(31, cy + 42, '광원', 10.5, MUTED) + T(31, cy + 56, '(자외선)', 9.5, MUTED)
    for y in (-18, 0, 18):
        b += arrow(50, cy + y, 78, cy + y, '#7b4fb3', 1.6, 7)
    # 마스크(물체)와 렌즈, 웨이퍼: 물체가 2F 밖 → 작고 거꾸로 선 실상
    mx, cx, f, ho = 96, 290, 38, 40
    a = cx - mx
    bi, hi = image_of(a, f, ho)
    wx = cx + bi
    b += optic_axis(86, wx + 14, cy) + lens(cx, cy, 112)
    for k_, name in ((1, 'F'), (2, '2F')):
        b += circle(cx - k_ * f, cy, 2.6, INK if k_ == 1 else MUTED, 'none', 0)
        b += T(cx - k_ * f, cy + 15, name, 9.5, INK if k_ == 1 else MUTED, weight=700)
    rs, _, _ = trace(cx, cy, f, a, ho, mx, wx, labels=False, w=1.5)
    b += rs
    b += rect(mx - 3, cy - 50, 6, 100, '#cfd6e2', INK, 1, 1.1)
    b += up_arrow(mx, cy, ho, '#30384a', 3)
    b += T(mx, cy - 56, '마스크', 10.5, INK, weight=700)
    b += T(cx, cy - 62, '축소 투영 렌즈', 10.5, INK, weight=700)
    b += rect(wx + 2, cy - 30, 8, 60, '#9aa3b2', INK, 1, 1.1) + rect(wx, cy - 30, 3, 60, PR, 'none', 0, 0)
    b += up_arrow(wx - 1, cy, hi, IMG, 2.4)
    b += T(wx + 6, cy - 38, '웨이퍼', 10.5, INK, weight=700)
    # 설명
    tx = 394
    notes = (('마스크 무늬 = 물체', INK), ('물체가 2F 밖에 있으므로', MUTED), ('웨이퍼에 작고 거꾸로 선', MUTED),
             ('실상이 맺힌다(4~5배 축소)', MUTED), ('칩마다 웨이퍼를 옮기며 반복', INK))
    for k, (t_, col) in enumerate(notes):
        b += T(tx, 40 + 22 * k + (8 if k == 4 else 0), t_, 10.5, col, 'start', 700 if col == INK else 400)
    b += T(320, 186, '(가) 노광 장치의 원리(옆에서 본 모습)', 11.5, INK, weight=700)
    # (나) 정면에서 본 마스크와 웨이퍼
    b += panel(4, 198, 312, 120)
    b += rect(40, 210, 96, 96, '#eef1f6', INK, 2, 1.1) + _pattern(66, 222, 14, '#30384a')
    b += T(226, 244, '마스크', 11, INK, weight=700) + T(226, 262, '(무늬가 크다)', 10, MUTED)
    b += panel(324, 198, 312, 120)
    wcx, wcy, wr = 420, 258, 52
    b += circle(wcx, wcy, wr, '#c9ced8', INK, 1.2)
    for i in range(-2, 2):
        for j in range(-2, 2):
            x0, y0 = wcx + i * 24 + 2, wcy + j * 24 + 2
            if math.hypot(x0 + 10 - wcx, y0 + 10 - wcy) < wr - 12:
                b += rect(x0, y0, 20, 20, PR, '#8a6d7d', 1, 0.6) + _pattern(x0 + 4, y0 + 2.5, 3, '#30384a', rot=True)
    b += arrow(290, 258, 352, 258, MUTED, 2, 10)
    b += T(560, 240, '웨이퍼', 11, INK, weight=700) + T(560, 258, '(칩마다 작게,', 10, MUTED)
    b += T(560, 272, '거꾸로 맺힌 무늬)', 10, MUTED)
    b += T(320, 336, '(나) 정면에서 본 마스크와 웨이퍼', 11.5, INK, weight=700)
    return svg(640, 342, b)


def fig_litho_steps():
    steps = ('① 막 입히기', '② 감광제 바르기', '③ 노광', '④ 현상', '⑤ 식각', '⑥ 감광제 제거')
    b = ''
    for k, name in enumerate(steps):
        ox = 4 + k * 106
        b += panel(ox, 4, 102, 120)
        x1, x2, base = ox + 10, ox + 92, 98
        b += rect(x1, base, x2 - x1, 16, '#9aa3b2', 'none', 0, 0)       # 웨이퍼
        holes = (ox + 34, ox + 58)                                        # 무늬가 새겨질 곳
        if k <= 4:
            if k < 4:
                b += rect(x1, base - 7, x2 - x1, 7, '#7fb59a', 'none', 0, 0)   # 산화막
            else:
                for xa, xb in ((x1, holes[0]), (holes[1], x2)):
                    b += rect(xa, base - 7, xb - xa, 7, '#7fb59a', 'none', 0, 0)
        else:
            for xa, xb in ((x1, holes[0]), (holes[1], x2)):
                b += rect(xa, base - 7, xb - xa, 7, '#7fb59a', 'none', 0, 0)
        if k in (1, 2):
            b += rect(x1, base - 17, x2 - x1, 10, PR, 'none', 0, 0)
            if k == 2:
                b += rect(holes[0], base - 17, holes[1] - holes[0], 10, '#b77fd1', 'none', 0, 0)
        if k in (3, 4):
            for xa, xb in ((x1, holes[0]), (holes[1], x2)):
                b += rect(xa, base - 17, xb - xa, 10, PR, 'none', 0, 0)
        if k == 2:
            b += rect(x1, 30, holes[0] - x1, 6, '#30384a', 'none', 0, 0) + rect(holes[1], 30, x2 - holes[1], 6, '#30384a', 'none', 0, 0)
            for x in (holes[0] + 6, (holes[0] + holes[1]) / 2, holes[1] - 6):
                b += arrow(x, 16, x, 76, '#7b4fb3', 1.4, 6)
            b += T(x2, 28, '마스크', 9, MUTED, 'end')
        b += T(ox + 51, 142, name, 11, INK, weight=700)
    leg = [('#9aa3b2', '웨이퍼'), ('#7fb59a', '산화막'), (PR, '감광제'), ('#b77fd1', '빛을 받은 감광제')]
    x = 120
    for col, name in leg:
        b += rect(x, 154, 14, 10, col, 'none', 0, 0) + T(x + 18, 163, name, 10, MUTED, 'start')
        x += 30 + 11 * len(name)
    return svg(640, 170, b)


# ── 탐구, 예제, 문제 그림 ─────────────────────────────────
def fig_kit():
    b = floor(8, 292, 98)
    b += line(14, 90, 286, 90, '#9aa3b2', 6)
    # 물체(빛을 내는 화살표 모양 광원)
    b += rect(28, 34, 22, 50, '#4a5163', INK, 2, 1) + up_arrow(39, 68, 26, '#ffd34d', 4)
    b += T(39, 26, '물체(광원)', 10, MUTED)
    # 렌즈
    b += lens(140, 56, 56) + rect(136, 84, 8, 6, '#9aa3b2', INK, 1, 1)
    b += T(140, 22, '볼록렌즈', 10, MUTED)
    # 스크린
    b += rect(250, 14, 8, 74, '#fff', INK, 1, 1.2) + up_arrow(254, 62, -18, IMG, 3)
    b += T(226, 24, '스크린', 10, MUTED)
    b += dim(39, 140, 114, I('a'), MUTED, below=True) + dim(140, 254, 114, I('b'), MUTED, below=True)
    return svg(300, 136, b)


def fig_ex_snell():
    b = ''
    yb, cx = 96, 120
    b += f'<rect x="4" y="{yb}" width="232" height="86" fill="{GLASS}"/>'
    b += line(4, yb, 236, yb, '#7fa7c9', 1.4)
    b += T(228, 24, '공기', 10.5, MUTED, 'end', 700) + T(228, yb + 76, '물질 X', 10.5, '#4f6b88', 'end', 700)
    b += line(cx, 14, cx, 180, GRAY, 1, '5 4')
    i, r = math.radians(53), math.radians(37)
    L = 88
    b += ray_seg(cx - L * math.sin(i), yb - L * math.cos(i), cx, yb, RAY, 2.4)
    b += ray_seg(cx, yb, cx + L * math.sin(r), yb + L * math.cos(r), RAY, 2.4)
    b += angle_arc(cx, yb, 30, -143, -90, '53°', PURPLE, cx - 18, yb - 38, 11)
    b += angle_arc(cx, yb, 30, 53, 90, '37°', PURPLE, cx + 14, yb + 47, 11)
    return svg(240, 186, b)


def fig_ex_lens():
    b = lens_case(2, 2, 296, 150, 44, 1.5 * 44, 20, '', cy_off=0.36, rays=(), show_img=False)
    return svg(300, 156, b)


def fig_q_layers():
    b = ''
    tops, bots = (4, 60, 120), (60, 120, 172)
    for t, bt, col, name in zip(tops, bots, ('#ffffff', '#dfeaf6', '#f4efe2'), ('A', 'B', 'C')):
        b += f'<rect x="4" y="{t}" width="232" height="{bt - t}" fill="{col}"/>'
        b += T(226, t + 20, name, 13, INK, 'end', 700)
    for y in (60, 120):
        b += line(4, y, 236, y, '#7fa7c9', 1.4)
    angs = (45, 30, 60)
    pts = [(24, 4)]
    for t, bt, ang in zip(tops, bots, angs):
        x0, y0 = pts[-1]
        pts.append((x0 + (bt - y0) * math.tan(math.radians(ang)), bt))
    for k in range(3):
        b += ray_seg(*pts[k], *pts[k + 1], RAY, 2.2)
    for k, y in enumerate((60, 120)):
        b += line(pts[k + 1][0], y - 30, pts[k + 1][0], y + 30, GRAY, 1, '4 3')
    xk = pts[1][0]
    b += angle_arc(xk, 60, 22, -135, -90, '45°', PURPLE, xk - 15, 27, 10)
    b += angle_arc(xk, 60, 30, 60, 90, '30°', PURPLE, xk + 11, 106, 10)
    xk = pts[2][0]
    b += angle_arc(xk, 120, 22, 30, 90, '60°', PURPLE, xk + 22, 154, 10)
    return svg(240, 176, b)


def fig_q_lens():
    b = lens_case(2, 2, 296, 150, 44, 2 * 44, 22, '', cy_off=0.38, rays=(), show_img=False)
    return svg(300, 156, b)


def fig_q_positions():
    cx, cy, f = 320, 52, 70
    b = optic_axis(20, 620, cy) + lens(cx, cy, 80) + focus_marks(cx, cy, f)
    for x, name in ((cx - 2.6 * f, 'A'), (cx - 1.5 * f, 'B'), (cx - 0.5 * f, 'C')):
        b += up_arrow(x, cy, 22, INK, 2.6) + T(x, cy - 28, name, 12, RED, weight=700)
    return svg(640, 76, b)


def fig_q_half():
    cx, cy, f = 130, 62, 44
    bi, _ = image_of(2.6 * f, f, 24)
    b = optic_axis(6, 294, cy) + lens(cx, cy, 90, cover='lower') + focus_marks(cx, cy, f)
    b += up_arrow(cx - 2.6 * f, cy, 24, INK, 2.6) + T(cx - 2.6 * f, cy - 30, '물체', 10, INK, weight=700)
    sx = cx + bi
    b += rect(sx - 3, 18, 6, 88, '#fff', INK, 1, 1.1) + T(sx, 12, '스크린', 10, MUTED)
    b += T(cx + 16, cy + 44, '종이', 10, MUTED, 'start')
    return svg(300, 116, b)
