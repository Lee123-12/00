"""Ⅰ-4 일과 역학적 에너지: 그림

색 약속: 힘 = 빨강, 속도 = 파랑, 변위(이동 거리) = 보라
에너지 막대: 위치 에너지 = 초록 막대, 운동 에너지 = 주황 막대
"""
import math

from draw import *  # noqa: F401,F403

DARK = '#2b3350'
EP_FILL, EP_LINE = '#bfe0cc', GREEN      # 위치 에너지 막대
EK_FILL, EK_LINE = '#f9cf9f', ORANGE     # 운동 에너지 막대
WORK_FILL = '#e6ddf4'                     # 일(넓이)


# ── 공용 도구 ─────────────────────────────────────────────
def vdim(x, y1, y2, label, color=MUTED, side='right', size=11):
    """세로 치수선: 양 끝 화살표 + 옆 글자"""
    mid = (y1 + y2) / 2
    tx = x + 8 if side == 'right' else x - 8
    anchor = 'start' if side == 'right' else 'end'
    return (arrow(x, mid, x, y1, color, 1.1, 7) + arrow(x, mid, x, y2, color, 1.1, 7)
            + line(x - 5, y1, x + 5, y1, color, 1) + line(x - 5, y2, x + 5, y2, color, 1)
            + T(tx, mid + 4, label, size, color, anchor, 700))


def smooth(pts, color=INK, w=2.4, fill='none'):
    """x가 커지는 순서의 점들을 지나는 매끄러운 곡선.
    단조 3차 보간(Fritsch-Carlson)이라 꼭대기와 골짜기에서 수평이 되고, 점보다 더 솟거나 꺼지지 않는다."""
    n = len(pts)
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    d = [(ys[k + 1] - ys[k]) / (xs[k + 1] - xs[k]) for k in range(n - 1)]
    m = [d[0]] + [0 if d[k - 1] * d[k] <= 0 else (d[k - 1] + d[k]) / 2 for k in range(1, n - 1)] + [d[-1]]
    for k in range(n - 1):
        if d[k] == 0:
            m[k] = m[k + 1] = 0
            continue
        a, b = m[k] / d[k], m[k + 1] / d[k]
        if a * a + b * b > 9:
            t = 3 / math.hypot(a, b)
            m[k], m[k + 1] = t * a * d[k], t * b * d[k]
    path = f'M{xs[0]:.1f},{ys[0]:.1f}'
    for k in range(n - 1):
        h = (xs[k + 1] - xs[k]) / 3
        path += (f' C{xs[k] + h:.1f},{ys[k] + m[k] * h:.1f} {xs[k + 1] - h:.1f},{ys[k + 1] - m[k + 1] * h:.1f} '
                 f'{xs[k + 1]:.1f},{ys[k + 1]:.1f}')
    return f'<path d="{path}" fill="{fill}" stroke="{color}" stroke-width="{w}" stroke-linejoin="round"/>'


def coil(x1, x2, y, n=8, amp=8, color=INK):
    """가로 용수철"""
    pts = [(x1, y)]
    step = (x2 - x1) / (n * 2)
    for k in range(1, n * 2):
        pts.append((x1 + step * k, y + (amp if k % 2 else -amp)))
    pts.append((x2, y))
    p = ' '.join(f'{x:.1f},{yy:.1f}' for x, yy in pts)
    return f'<polyline points="{p}" fill="none" stroke="{color}" stroke-width="1.6"/>'


def vwall(x, y1, y2, w=14):
    hatch = ''.join(line(x, y, x + w, y + 10, GRAY, 1) for y in range(int(y1), int(y2) - 8, 12))
    return rect(x, y1, w, y2 - y1, '#e4e8f0', INK, 0, 1.2) + hatch


def ghost(x, y, w, h, fill=WOOD):
    return rect(x, y, w, h, fill, INK, 3, 1.2, ' opacity="0.35" stroke-dasharray="4 3"')


def bars(x, y, ep, ek, scale, h=18, labels=True):
    """위치 에너지(초록)와 운동 에너지(주황)를 이어 붙인 가로 막대"""
    b = ''
    if ep:
        b += rect(x, y - h / 2, ep * scale, h, EP_FILL, EP_LINE, 0, 1.1)
        if labels and ep * scale >= 40:
            b += T(x + ep * scale / 2, y + 4, f'{ep} J', 10.5, '#1d5e3a', weight=700)
    if ek:
        b += rect(x + ep * scale, y - h / 2, ek * scale, h, EK_FILL, EK_LINE, 0, 1.1)
        if labels and ek * scale >= 40:
            b += T(x + ep * scale + ek * scale / 2, y + 4, f'{ek} J', 10.5, '#8a4a0b', weight=700)
    return b


def legend_bars(x, y):
    return (rect(x, y - 8, 16, 11, EP_FILL, EP_LINE, 0, 1) + T(x + 22, y + 2, '위치 에너지', 10.5, INK, 'start')
            + rect(x + 100, y - 8, 16, 11, EK_FILL, EK_LINE, 0, 1) + T(x + 122, y + 2, '운동 에너지', 10.5, INK, 'start'))


def cart(x, g, w, name, fill, h=26):
    return (rect(x, g - h - 10, w, h, fill, INK, 3, 1.3)
            + circle(x + 11, g - 5, 5, INK, INK, 1) + circle(x + w - 11, g - 5, 5, INK, INK, 1)
            + T(x + w / 2, g - 10 - h / 2 + 4, name, 11.5, INK, weight=700))


# ── 개념 지도 ─────────────────────────────────────────────
def concept_map():
    def node(x, y, title, sub, color):
        return (rect(x, y, 152, 58, '#fff', color, 9, 2)
                + T(x + 76, y + 25, title, 12.5, color, weight=700) + T(x + 76, y + 45, sub, 10.5, MUTED))
    b = node(16, 67, '① 일', I('W') + ' = ' + I('F') + I('s'), PURPLE)
    b += node(244, 18, '② 운동 에너지', '알짜힘이 한 일 = 변화량', ORANGE)
    b += node(244, 116, '③ 위치 에너지', '중력 ' + I('mgh') + ' · 탄성 ½' + I('kx') + '²', GREEN)
    b += node(472, 67, '④ 역학적 에너지 보존', '운동 + 위치 = 일정', INK)
    b += arrow(170, 86, 242, 52, MUTED, 1.8, 9) + arrow(170, 106, 242, 140, MUTED, 1.8, 9)
    b += arrow(398, 47, 470, 86, MUTED, 1.8, 9) + arrow(398, 145, 470, 106, MUTED, 1.8, 9)
    return svg(640, 192, b)


# ── 1. 일 ─────────────────────────────────────────────────
def fig_work_def():
    g = 120
    b = floor(20, 470, g)
    b += ghost(60, g - 44, 60, 44) + arrow(120, g - 22, 176, g - 22, RED, 2.6, opacity=0.35)
    b += rect(300, g - 44, 60, 44, WOOD) + arrow(360, g - 22, 416, g - 22, RED, 2.6) + T(388, g - 32, I('F'), 14, RED, weight=700)
    b += arrow(90, 50, 330, 50, PURPLE, 2.4, 10) + T(210, 40, I('s') + ' (힘의 방향으로 이동한 거리)', 11.5, PURPLE, weight=700)
    b += line(90, 56, 90, 74, PURPLE, 1, '3 2') + line(330, 56, 330, 74, PURPLE, 1, '3 2')
    return svg(490, 140, b)


def fig_work_sign():
    b = ''
    g = 140
    titles = [('(가) 힘과 이동 방향이 같다', '일 > 0'), ('(나) 힘과 이동 방향이 반대', '일 < 0'), ('(다) 힘과 이동 방향이 수직', '일 = 0')]
    for i, (title, res) in enumerate(titles):
        ox = i * 214
        b += floor(ox + 14, ox + 200, g)
        if i < 2:
            b += rect(ox + 70, g - 40, 54, 40, WOOD)
            b += arrow(ox + 70, g + 26, ox + 160, g + 26, PURPLE, 2.2, 9) + T(ox + 166, g + 30, '이동', 10.5, PURPLE, 'start', 700)
        if i == 0:
            b += arrow(ox + 124, g - 20, ox + 184, g - 20, RED, 2.6) + T(ox + 154, g - 30, '끄는 힘', 10.5, RED, weight=700)
        if i == 1:
            b += arrow(ox + 70, g - 6, ox + 22, g - 6, RED, 2.6) + T(ox + 46, g - 16, '마찰력', 10.5, RED, weight=700)
        if i == 2:
            cx = ox + 84
            b += (line(cx - 6, g, cx, g - 24, DARK, 3) + line(cx + 6, g, cx, g - 24, DARK, 3) + line(cx, g - 24, cx, g - 48, DARK, 3.4)
                  + circle(cx, g - 57, 8, DARK, DARK, 1) + line(cx, g - 44, cx + 20, g - 34, DARK, 2.6))
            b += rect(cx + 12, g - 34, 30, 24, '#8d6e63', INK, 4, 1.2)
            b += arrow(cx + 27, g - 36, cx + 27, g - 86, RED, 2.6) + T(cx + 35, g - 72, '드는 힘', 10.5, RED, 'start', 700)
            b += arrow(ox + 60, g + 26, ox + 150, g + 26, PURPLE, 2.2, 9) + T(ox + 156, g + 30, '이동', 10.5, PURPLE, 'start', 700)
        b += T(ox + 107, 196, title, 11.5, INK, weight=700) + T(ox + 107, 214, res, 12, PURPLE, weight=700)
    return svg(640, 222, b)


def fig_fs_area():
    g1 = Graph(310, 200, (0, 1.25), (0, 1.15), '이동 거리 ' + I('s'), '힘 ' + I('F'))
    g1.fill([(0, 0), (0, 0.7), (0.9, 0.7), (0.9, 0)], WORK_FILL).plot([(0, 0.7), (0.9, 0.7)], RED)
    g1.ytick(0.7, I('F')).xtick(0.9, I('s'))
    g1.note(0.45, 0.38, '넓이 = ' + I('F') + ' × ' + I('s'), 12, INK, weight=700).note(0.45, 0.22, '= 힘이 한 일', 12, INK, weight=700)
    g2 = Graph(310, 200, (0, 1.25), (0, 1.15), '이동 거리 ' + I('s'), '힘 ' + I('F'), ox=330)
    g2.fill([(0, 0), (0.9, 0.9), (0.9, 0)], WORK_FILL).plot([(0, 0), (0.9, 0.9)], RED).guide(0.9, 0.9, True, False)
    g2.xtick(0.9, I('s')).note(0.6, 0.22, '넓이 = 힘이 한 일', 12, INK, weight=700)
    b = g1.render() + g2.render()
    b += T(155, 222, '(가) 힘이 일정할 때', 11.5, INK, weight=700)
    b += T(485, 222, '(나) 힘이 변할 때', 11.5, INK, weight=700)
    return svg(640, 230, b)


def fig_ex2_fs():
    g = Graph(320, 196, (0, 4.8), (0, 12.5), '이동 거리(m)', '힘(N)')
    g.plot([(0, 10), (2, 10), (4, 0)], RED).guide(2, 10, True, False)
    for s in (1, 2, 3, 4):
        g.xtick(s)
    g.ytick(10)
    return svg(320, 196, g.render())


# ── 2. 운동 에너지 ─────────────────────────────────────────
def fig_work_ke():
    g = 112
    b = floor(16, 476, g)
    b += cart(40, g, 70, '', LBLUE) + arrow(110, g - 23, 160, g - 23, RED, 2.6) + T(135, g - 33, I('F'), 14, RED, weight=700)
    b += cart(330, g, 70, '', LBLUE) + arrow(400, g - 23, 450, g - 23, RED, 2.6) + T(425, g - 33, I('F'), 14, RED, weight=700)
    b += arrow(75, 46, 105, 46, BLUE, 2.4, 9) + T(111, 50, '처음 속력 ' + sb('v', '0'), 11, BLUE, 'start', 700)
    b += arrow(365, 46, 435, 46, BLUE, 2.4, 9) + T(365, 34, '나중 속력 ' + I('v'), 11, BLUE, 'start', 700)
    b += arrow(75, 136, 365, 136, PURPLE, 2.2, 9) + T(220, 152, '이동 거리 ' + I('s'), 11, PURPLE, weight=700)
    return svg(490, 160, b)


def fig_ke_bars():
    b = T(70, 18, '물체', 11, MUTED, weight=700) + T(200, 18, '속력', 11, MUTED, weight=700) + T(420, 18, '운동 에너지', 11, ORANGE, weight=700)
    b += line(16, 26, 630, 26, '#c9d6f2', 1)
    for k, (n, lab) in enumerate([(1, I('E')), (2, '4' + I('E')), (3, '9' + I('E'))]):
        y = 62 + 54 * k
        b += car(28, y - 12, LBLUE)
        b += arrow(140, y, 140 + 30 * n, y, BLUE, 2.4, 9) + T(146 + 30 * n, y + 4, ('' if n == 1 else str(n)) + I('v'), 12, BLUE, 'start', 700)
        b += rect(300, y - 10, 34 * n * n, 20, EK_FILL, EK_LINE, 0, 1.1) + T(306 + 34 * n * n, y + 5, lab, 12, '#8a4a0b', 'start', 700)
    b += T(325, 214, '질량이 같을 때 속력이 2배, 3배가 되면 운동 에너지는 4배, 9배가 된다.', 11, MUTED)
    return svg(650, 222, b)


# ── 3. 위치 에너지 ─────────────────────────────────────────
def fig_lift():
    b = ''
    g = 206
    # (가) 들어 올리기
    b += floor(20, 300, g)
    b += ghost(120, g - 40, 56, 40) + rect(120, 70, 56, 40, WOOD) + T(148, 95, I('m'), 13, INK, weight=700)
    b += arrow(148, 70, 148, 26, RED, 2.6) + T(158, 40, I('F') + ' = ' + I('mg'), 12, RED, 'start', 700)
    b += arrow(148, 110, 148, 146, RED, 2.6) + T(158, 140, '무게 ' + I('mg'), 11, RED, 'start', 700)
    b += vdim(86, 110, g, I('h'), PURPLE, 'left', 13)
    b += T(160, 232, '(가) 천천히 ' + I('h') + '만큼 들어 올리며 한 일 = ' + I('mgh'), 11.5, INK, weight=700)
    # (나) 기준면
    ox = 330
    b += rect(ox + 50, 128, 150, 10, '#c8ad8a', INK, 1, 1.2) + rect(ox + 64, 138, 10, g - 138, '#c8ad8a', INK, 1, 1)
    b += rect(ox + 176, 138, 10, g - 138, '#c8ad8a', INK, 1, 1) + line(ox + 20, g, ox + 300, g, INK, 1.6)
    b += circle(ox + 125, 52, 11, '#f28b82', INK, 1.3)
    b += line(ox + 140, 52, ox + 262, 52, GRAY, 1, '4 3') + line(ox + 200, 128, ox + 262, 128, GRAY, 1, '4 3')
    b += vdim(ox + 256, 52, 128, sb('h', '1'), PURPLE, 'right', 13) + vdim(ox + 256, 128, g, sb('h', '2'), PURPLE, 'right', 13)
    b += T(ox + 20, 124, '기준면 ①', 10.5, BLUE, 'start', 700) + T(ox + 20, g - 6, '기준면 ②', 10.5, BLUE, 'start', 700)
    b += T(ox + 160, 232, '(나) 기준면 ①: ' + I('mg') + sb('h', '1') + ',  기준면 ②: ' + I('mg') + '(' + sb('h', '1') + ' + ' + sb('h', '2') + ')',
           11.5, INK, weight=700)
    return svg(650, 242, b)


# ── 4. 탄성 위치 에너지 ─────────────────────────────────────
def fig_spring_area():
    b = ''
    # (가) 늘어난 용수철
    y = 96
    b += vwall(16, 50, 140) + line(30, 140, 300, 140, INK, 1.4)
    b += coil(30, 190, y, 9, 9) + rect(190, y - 22, 44, 44, LBLUE, INK, 3, 1.3)
    b += line(150, 40, 150, 140, GRAY, 1.2, '5 4') + T(150, 34, '원래 길이', 10.5, MUTED, weight=700)
    b += dim(150, 190, 160, I('x'), PURPLE, below=True, size=12)
    b += arrow(234, y, 290, y, RED, 2.6) + T(262, y - 10, I('F') + ' = ' + I('kx'), 12, RED, weight=700)
    b += T(160, 214, '(가) 용수철을 ' + I('x') + '만큼 늘인다', 11.5, INK, weight=700)
    # (나) F-x 그래프
    g = Graph(310, 200, (0, 1.25), (0, 1.15), '늘어난 길이 ' + I('x'), '힘 ' + I('F'), ox=330)
    g.fill([(0, 0), (0.9, 0.9), (0.9, 0)], WORK_FILL).plot([(0, 0), (0.9, 0.9)], RED).guide(0.9, 0.9)
    g.xtick(0.9, I('x')).ytick(0.9, I('kx'))
    g.note(0.62, 0.3, '넓이 = ½' + I('kx') + '²', 12, INK, weight=700)
    b += g.render() + T(485, 214, '(나) 한 일 = 탄성 위치 에너지', 11.5, INK, weight=700)
    return svg(640, 222, b)


# ── 5. 역학적 에너지 보존 ──────────────────────────────────
def fig_fall_bars():
    g = 236
    k = 9.2                       # 1 m = 9.2 px
    b = line(40, g, 170, g, INK, 1.6) + T(105, g + 16, '지면', 10.5, MUTED)
    b += line(90, g - 20 * k, 90, g, GRAY, 1, '3 3')
    rows = [(20, 200, 0, '0'), (15, 150, 50, '10 m/s'), (10, 100, 100, '약 14 m/s'), (0, 0, 200, '20 m/s')]
    for h, ep, ek, v in rows:
        y = g - h * k if h else g - 10
        b += circle(90, y, 9, '#f28b82', INK, 1.2)
        b += T(70, y + 4, f'{h} m', 10.5, INK, 'end', 700)
        b += T(104, y + 4, v, 10.5, BLUE, 'start', 700)
        b += bars(220, y, ep, ek, 1.5)
    b += legend_bars(220, 18)
    b += T(532, 60, '합 = 200 J', 12, INK, 'start', 700) + T(532, 76, '(항상 같다)', 10.5, MUTED, 'start')
    return svg(640, 252, b)


def track_points():
    return [(20, 54), (60, 54), (180, 196), (300, 112), (420, 168), (560, 84), (620, 84)]


def fig_coaster():
    pts = track_points()
    b = line(10, 210, 630, 210, INK, 1.4)
    b += smooth(pts, '#6d4c41', 3.2)
    b += line(10, 43, 630, 43, BLUE, 1.2, '6 4') + T(626, 36, '출발 높이', 10.5, BLUE, 'end', 700)
    b += circle(60, 44, 9, '#f28b82', INK, 1.2)
    b += T(60, 24, 'A (정지 출발)', 11, INK, weight=700)
    for x, y, s in ((180, 172, 'B'), (300, 96, 'C'), (420, 152, 'D'), (560, 68, 'E')):
        b += T(x, y, s, 11.5, INK, weight=700)
    b += T(180, 232, '가장 낮은 B에서 가장 빠르다', 10.5, ORANGE, weight=700)
    b += T(420, 232, 'D가 C보다 낮으므로 D에서 더 빠르다', 10.5, ORANGE, weight=700)
    return svg(640, 240, b)


def fig_pendulum_spring():
    b = ''
    # (가) 진자
    px, py, L = 160, 22, 128
    b += line(110, py, 210, py, INK, 1.6) + ''.join(line(x, py, x + 8, py - 8, GRAY, 1) for x in range(112, 206, 12))
    a = math.radians(36)
    ax, ay = px - L * math.sin(a), py + L * math.cos(a)
    bx, by = px + L * math.sin(a), py + L * math.cos(a)
    b += (f'<path d="M{ax:.1f},{ay:.1f} A{L},{L} 0 0 0 {bx:.1f},{by:.1f}" fill="none" stroke="{GRAY}" '
          f'stroke-width="1.2" stroke-dasharray="4 3"/>')
    for x, y, op in ((ax, ay, 0.45), (bx, by, 0.45), (px, py + L, 1)):
        b += f'<g opacity="{op}">' + line(px, py, x, y, INK, 1.3) + circle(x, y, 11, '#f28b82', INK, 1.2) + '</g>'
    b += T(ax - 16, ay + 4, 'A', 12, INK, 'end', 700) + T(bx + 16, by + 4, 'B', 12, INK, 'start', 700) + T(px, py + L + 28, 'O', 12, INK, weight=700)
    b += line(px - 70, py + L + 11, px + 70, py + L + 11, GRAY, 1, '2 3')
    b += T(160, 206, '(가) 진자: A, B에서 운동 에너지 0,', 11, INK, weight=700) + T(160, 222, 'O에서 운동 에너지 최대', 11, INK, weight=700)
    # (나) 용수철 진자
    ox, y = 330, 110
    b += vwall(ox + 10, 70, 140) + line(ox + 24, 140, ox + 310, 140, INK, 1.4)
    b += coil(ox + 24, ox + 150, 118, 9, 8) + rect(ox + 150, 96, 44, 44, LBLUE, INK, 3, 1.3)
    b += ghost(ox + 96, 96, 44, 44, LBLUE) + ghost(ox + 204, 96, 44, 44, LBLUE)
    for x, s in ((ox + 118, '-' + I('A')), (ox + 172, 'O'), (ox + 226, '+' + I('A'))):
        b += line(x, 140, x, 148, INK, 1) + T(x, 162, s.replace('-', '−'), 12, INK, weight=700)
    b += arrow(ox + 160, 80, ox + 196, 80, BLUE, 2.2, 9) + arrow(ox + 184, 80, ox + 148, 80, BLUE, 2.2, 9)
    b += T(ox + 172, 68, 'O에서 가장 빠르다', 10.5, BLUE, weight=700)
    b += T(ox + 160, 206, '(나) 용수철 진자: 양 끝에서 탄성 위치 에너지 최대,', 11, INK, weight=700)
    b += T(ox + 160, 222, 'O(원래 길이)에서 운동 에너지 최대', 11, INK, weight=700)
    return svg(640, 230, b)


def fig_ex9_track():
    pts = [(14, 42), (44, 42), (140, 150), (230, 92), (300, 92)]
    b = line(6, 158, 314, 158, INK, 1.4) + smooth(pts, '#6d4c41', 3)
    b += circle(44, 32, 8, '#f28b82', INK, 1.2)
    b += T(44, 20, 'A', 12, INK, weight=700) + T(140, 140, 'B', 12, INK, weight=700) + T(262, 80, 'C', 12, INK, weight=700)
    b += vdim(22, 42, 158, '5 m', MUTED, 'right', 11) + vdim(290, 92, 158, '3.2 m', MUTED, 'left', 11)
    return svg(320, 166, b)


def fig_ex10_spring():
    g = 110
    b = vwall(14, 50, g) + line(28, g, 306, g, INK, 1.4)
    b += coil(28, 110, 88, 7, 9) + rect(110, 66, 46, 44, LBLUE, INK, 3, 1.3) + T(133, 93, '1 kg', 11, INK, weight=700)
    b += line(150, 50, 150, g, GRAY, 1.1, '5 4') + T(150, 44, '원래 길이', 10, MUTED, weight=700)
    b += dim(110, 150, 128, '0.1 m', PURPLE, below=True, size=11)
    b += T(70, 62, I('k') + ' = 400 N/m', 11, INK, weight=700)
    b += T(240, 92, '마찰 없음', 10, MUTED)
    return svg(320, 150, b)


# ── 단원 마무리 ───────────────────────────────────────────
def fig_q3_fs():
    g = Graph(320, 196, (0, 4.8), (0, 24), '이동 거리(m)', '힘(N)')
    g.plot([(0, 0), (4, 20)], RED).guide(4, 20)
    for s in (1, 2, 3, 4):
        g.xtick(s)
    g.ytick(20)
    return svg(320, 196, g.render())


def fig_q5_pendulum():
    px, py, L = 150, 18, 120
    b = line(100, py, 200, py, INK, 1.6) + ''.join(line(x, py, x + 8, py - 8, GRAY, 1) for x in range(102, 196, 12))
    a = math.radians(38)
    ax, ay = px - L * math.sin(a), py + L * math.cos(a)
    bx, by = px + L * math.sin(a), py + L * math.cos(a)
    b += (f'<path d="M{ax:.1f},{ay:.1f} A{L},{L} 0 0 0 {bx:.1f},{by:.1f}" fill="none" stroke="{GRAY}" '
          f'stroke-width="1.2" stroke-dasharray="4 3"/>')
    for x, y, op in ((ax, ay, 1), (bx, by, 0.45), (px, py + L, 0.45)):
        b += f'<g opacity="{op}">' + line(px, py, x, y, INK, 1.3) + circle(x, y, 10, '#f28b82', INK, 1.2) + '</g>'
    b += T(ax - 14, ay + 4, 'A', 12, INK, 'end', 700) + T(bx + 14, by + 4, 'B', 12, INK, 'start', 700) + T(px, py + L + 26, 'O', 12, INK, weight=700)
    return svg(300, 172, b)


def fig_q6_slides():
    b = line(10, 170, 470, 170, INK, 1.4)
    # (가) 가파른 미끄럼틀
    b += poly([(60, 40), (130, 170), (60, 170)], '#e9e2d6', INK, 1.2) + line(60, 40, 130, 170, '#6d4c41', 3)
    b += circle(64, 32, 7, '#f28b82', INK, 1.2) + T(95, 192, '(가)', 12, INK, weight=700)
    # (나) 완만한 미끄럼틀
    b += poly([(220, 40), (440, 170), (220, 170)], '#e9e2d6', INK, 1.2) + line(220, 40, 440, 170, '#6d4c41', 3)
    b += circle(224, 32, 7, '#f28b82', INK, 1.2) + T(330, 192, '(나)', 12, INK, weight=700)
    b += vdim(40, 40, 170, I('h'), MUTED, 'left', 13) + vdim(200, 40, 170, I('h'), MUTED, 'left', 13)
    return svg(480, 200, b)


def fig_q7_coaster():
    pts = [(20, 42), (60, 42), (190, 196), (330, 112), (470, 165), (600, 25), (630, 25)]
    b = line(10, 200, 630, 200, INK, 1.4) + smooth(pts, '#6d4c41', 3)
    b += circle(60, 32, 8, '#f28b82', INK, 1.2)
    for x, y, s in ((60, 18, 'A (45 m)'), (190, 178, 'B (0 m)'), (330, 98, 'C (25 m)'), (462, 144, 'D (10 m)'), (598, 13, 'E (50 m)')):
        b += T(x, y, s, 11.5, INK, weight=700)
    return svg(640, 210, b)


def fig_q8_launch():
    g = 150
    b = line(10, g, 200, g, INK, 1.4) + vwall(10, 96, g)
    b += coil(24, 70, 130, 6, 8) + rect(70, 112, 34, 38, LBLUE, INK, 3, 1.3) + T(87, 105, '0.5 kg', 10.5, INK, weight=700)
    b += line(110, 86, 110, g, GRAY, 1.1, '5 4') + T(113, 82, '원래 길이', 10, MUTED, 'start', 700)
    b += dim(70, 110, 166, '0.2 m', PURPLE, below=True, size=10.5)
    b += T(12, 84, I('k') + ' = 200 N/m', 10.5, INK, 'start', 700)
    b += smooth([(200, g), (270, 144), (330, 100), (366, 40)], '#6d4c41', 3)
    b += T(330, 168, '마찰 없는 곡면', 10, MUTED)
    return svg(400, 190, b)
