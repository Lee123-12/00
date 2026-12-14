"""Ⅰ-2 뉴턴 운동 법칙과 등가속도 운동: 그림"""
from draw import *  # noqa: F401,F403


def concept_map():
    def node(x, y, title, sub, color):
        return (rect(x, y, 150, 58, '#fff', color, 9, 2)
                + T(x + 75, y + 25, title, 12.5, color, weight=700) + T(x + 75, y + 45, sub, 10.5, MUTED))
    b = T(50, 46, '어떻게', 11.5, MUTED, weight=700) + T(50, 63, '움직이나?', 11.5, MUTED, weight=700)
    b += T(50, 152, '왜 그렇게', 11.5, MUTED, weight=700) + T(50, 169, '움직이나?', 11.5, MUTED, weight=700)
    row1 = [('① 운동의 표현', '변위 · 속도 · 가속도'), ('② 운동 그래프', '기울기와 넓이'), ('③ 등가속도 운동', '세 가지 식')]
    row2 = [('Ⅰ-1 복습: 알짜힘', '힘의 합성 · 평형'), ('④ 뉴턴 운동 법칙', '관성 · F = ma'), ('⑤ 운동 법칙의 적용', '여러 물체 · 교통안전')]
    for i, (t, s) in enumerate(row1):
        b += node(105 + 180 * i, 22, t, s, BLUE)
    for i, (t, s) in enumerate(row2):
        b += node(105 + 180 * i, 128, t, s, RED)
    for i in range(2):
        b += arrow(257 + 180 * i, 51, 283 + 180 * i, 51, MUTED, 1.8, 9)
        b += arrow(257 + 180 * i, 157, 283 + 180 * i, 157, MUTED, 1.8, 9)
    b += arrow(540, 82, 540, 126, MUTED, 1.8, 9) + T(548, 108, '계산 도구', 10.5, MUTED, 'start')
    return svg(640, 192, b)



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


# ── 4. 뉴턴 운동 법칙 ───────────────────────────────────────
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

