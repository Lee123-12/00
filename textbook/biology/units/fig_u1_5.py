"""Ⅰ-5 물질대사와 건강: 그림

색 약속: 에너지 섭취 IN_E 초록, 에너지 소비 OUT_E 주황(책 전체: 에너지 = 주황).
질환: 당뇨병 DM 보라, 고혈압 HTN 빨강, 고지질혈증 HLD 노랑(지방). 예방 PREV 청록. 억제 화살표 = 빨강(−).
지방 방울 FAT (Ⅰ-3과 같은 색).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_4 import _runner

IN_E = ('#e2f2e6', '#2f8a57')              # 에너지 섭취
OUT_E = ('#fde6cf', '#c46a1c')             # 에너지 소비
DM = ('#ece6fa', '#6f52b3')                # 당뇨병
HTN = ('#fde5e2', '#c0453b')               # 고혈압
HLD = ('#fff3c4', '#b8941f')               # 고지질혈증
PREV = ('#e3f3f1', '#2a8577')              # 예방
FAT = ('#fff3c4', '#d9b860')               # 지방 방울
RED = '#c0453b'                            # 억제 화살표
WALL = ('#f4c6bd', '#c0453b')              # 혈관 벽
RBC = '#d64541'                            # 적혈구


# ── 개념 지도 ────────────────────────────────────────────
def concept_map():
    b = node(0, 22, 128, 54, '에너지 섭취 > 소비', IN_E[0], IN_E[1], INK, 11, sub='에너지가 남는다.', subsize=9)
    b += node(158, 22, 112, 54, '체지방 증가', FAT[0], FAT[1], INK, 11.5, sub='비만', subsize=9.5)
    b += rect(300, 0, 150, 112, '#f7f3fc', '#8a7ab8', 8, 1.4) + T(375, 20, '대사성 질환', 12, '#5a4a8f', weight=700)
    for k, (nm, c) in enumerate((('당뇨병', DM), ('고혈압', HTN), ('고지질혈증', HLD))):
        b += rect(318, 32 + k * 26, 114, 21, c[0], c[1], 10, 1.1) + T(375, 47 + k * 26, nm, 10.5, c[1], weight=700)
    b += node(480, 28, 170, 56, '합병증', '#f3f5f9', '#6b7486', INK, 11.5, sub='심장병, 뇌졸중, 콩팥 질환', subsize=9)
    b += arrow(128, 49, 156, 49, GRAY, 1.6) + arrow(270, 49, 298, 49, GRAY, 1.6) + arrow(450, 56, 478, 56, GRAY, 1.6)
    b += node(0, 104, 286, 40, '예방하는 생활 습관', PREV[0], PREV[1], PREV[1], 11,
              sub='식사 조절, 규칙적인 운동, 충분한 수면, 정기 검진', subsize=9)
    for x in (143, 284):
        b += arrow(x, 102, x, 54, RED, 1.6) + T(x + 6, 86, '−', 14, RED, 'start', 700)
    return svg(650, 146, b)


# ── 1일 대사량의 구성 ─────────────────────────────────────
def fig_daily():
    x0, x1, y, h = 20, 630, 34, 32
    W = x1 - x0
    segs = (('기초 대사량', 0.65, '약 60~75 %', '#d9792b', '#fff'),
            ('활동 대사량', 0.25, '약 15~30 %', '#f0a95c', INK),
            ('소화·흡수', 0.10, '약 5~10 %', '#f8d3a4', INK))
    b = line(x0, y - 12, x1, y - 12, MUTED, 1.1) + line(x0, y - 12, x0, y - 5, MUTED, 1.1) + line(x1, y - 12, x1, y - 5, MUTED, 1.1)
    b += T((x0 + x1) / 2, y - 18, '1일 대사량 = 하루 동안 생명 활동에 쓰는 에너지의 총량', 10.5, INK, weight=700, halo=True)
    x = x0
    for k, (nm, r, rg, c, tc) in enumerate(segs):
        w = W * r
        b += rect(x, y, w - 2, h, c, 'none', 3, 0)
        b += T(x + (w - 2) / 2, y + h / 2 + 4.5, nm, 11 if k < 2 else 9.5, tc, weight=700)
        b += T(x + (w - 2) / 2, y + h + 17, rg, 10, OUT_E[1], weight=700)
        x += w
    b += T(x1, y + h + 33, '(비율은 나이, 성별, 활동량에 따라 다르다.)', 9, MUTED, 'end')
    b += T(x0, y + h + 33, '소화·흡수 = 음식물을 소화하고 흡수하는 데 쓰는 에너지', 9, MUTED, 'start')
    return svg(650, 103, b)


# ── 에너지 섭취와 소비의 균형 (저울) ─────────────────────────
def _scale(cx, tilt, nl, nr):
    """저울. tilt > 0이면 오른쪽(소비)이 내려간다. nl, nr = 왼쪽(섭취)·오른쪽(소비) 블록 수"""
    py, L, hang, pw = 46, 64, 38, 28
    b = rect(cx - 30, 120, 60, 8, '#dfe3ea', '#9aa3b2', 2, 1) + line(cx, py, cx, 120, '#9aa3b2', 3)
    ends = ((cx - L, py - tilt, nl, IN_E, '섭취'), (cx + L, py + tilt, nr, OUT_E, '소비'))
    b += line(ends[0][0], ends[0][1], ends[1][0], ends[1][1], '#6b7486', 3.5)
    b += circle(cx, py, 4, '#6b7486', 'none', 0)
    for (ex, ey, n, c, nm) in ends:
        b += line(ex, ey, ex - pw, ey + hang, '#9aa3b2', 1) + line(ex, ey, ex + pw, ey + hang, '#9aa3b2', 1)
        b += path(f'M{ex - pw - 4},{ey + hang} Q{ex},{ey + hang + 12} {ex + pw + 4},{ey + hang}Z', '#eef0f4', '#9aa3b2', 1.1)
        row = 0
        k = 0
        while k < n:
            m = min(2, n - k)
            for j in range(m):
                bx = ex - 19 + j * 20 if m == 2 else ex - 9
                b += rect(bx, ey + hang - 14 - row * 14, 18, 13, c[0], c[1], 2.5, 1.1)
            k += m
            row += 1
        b += T(ex, ey + hang + 24, nm, 10.5, c[1], weight=700)
    return b


def fig_balance():
    b = ''
    panels = ((108, 12, 2, 4, '(가) 섭취 < 소비', '저장된 지방을 분해하여 쓴다.', '→ 체중이 줄어든다.'),
              (325, 0, 3, 3, '(나) 섭취 = 소비', '에너지 균형 상태이다.', '→ 체중이 유지된다.'),
              (542, -12, 4, 2, '(다) 섭취 > 소비', '남는 에너지를 지방으로 저장한다.', '→ 체중이 늘어난다.'))
    for cx, tilt, nl, nr, title, t1, t2 in panels:
        b += T(cx, 14, title, 11.5, INK, weight=700)
        b += _scale(cx, tilt, nl, nr)
        b += T(cx, 143, t1, 10, INK) + T(cx, 158, t2, 10, INK, weight=700)
    b += line(216, 6, 216, 158, '#e3e7ee', 1) + line(433, 6, 433, 158, '#e3e7ee', 1)
    return svg(650, 162, b)


# ── 대표적인 대사성 질환 ────────────────────────────────────
def _hexa(x, y, r, c):
    pts = ' '.join(f'{x + r * math.cos(math.radians(60 * k + 30)):.1f},{y + r * math.sin(math.radians(60 * k + 30)):.1f}'
                   for k in range(6))
    return f'<polygon points="{pts}" fill="{c[0]}" stroke="{c[1]}" stroke-width="1"/>'


def _vessel(x, y, w, h):
    """가로로 놓인 혈관 한 토막 (벽 두께 6)"""
    b = rect(x, y, w, h, WALL[0], 'none', 0, 0)
    b += rect(x, y + 6, w, h - 12, '#fdf1ee', 'none', 0, 0)
    b += line(x, y, x + w, y, WALL[1], 1.2) + line(x, y + h, x + w, y + h, WALL[1], 1.2)
    b += line(x, y + 6, x + w, y + 6, '#e09a8e', 0.8) + line(x, y + h - 6, x + w, y + h - 6, '#e09a8e', 0.8)
    return b


def _gauge(cx, cy, r):
    """혈압계 바늘판: 초록 → 노랑 → 빨강, 바늘은 빨강 구간"""
    b = ''
    for a0, a1, c in ((180, 252, '#7cbf8e'), (252, 300, '#f2c14e'), (300, 360, '#e0645a')):
        (x0, y0), (x1, y1) = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in (a0, a1)]
        b += path(f'M{x0:.1f},{y0:.1f} A{r},{r} 0 0 1 {x1:.1f},{y1:.1f}', 'none', c, 7)
    a = math.radians(330)
    b += line(cx, cy, cx + (r - 8) * math.cos(a), cy + (r - 8) * math.sin(a), INK, 2.2) + circle(cx, cy, 4, INK, 'none', 0)
    b += T(cx, cy + 16, 'mmHg', 9, MUTED)
    return b


def fig_diseases():
    cards = ((0, DM, '당뇨병', ('혈액 속 포도당 농도(혈당)가', '높은 상태가 계속된다. 오줌에', '포도당이 섞여 나오기도 한다.'),
              '공복 혈당 126 mg/dL 이상'),
             (222, HTN, '고혈압', ('혈관 벽이 받는 압력(혈압)이', '정상보다 높은 상태가 계속된다.', '심장과 혈관에 부담을 준다.'),
              '140/90 mmHg 이상'),
             (444, HLD, '고지질혈증', ('혈액 속 콜레스테롤이나 중성', '지방이 지나치게 많은 상태이다.', '동맥 경화의 원인이 된다.'),
              '예: 총콜레스테롤 240 mg/dL 이상'))
    b = ''
    for x, c, nm, lines, crit in cards:
        b += rect(x, 0, 206, 196, c[0], c[1], 8, 1.4) + T(x + 103, 24, nm, 13, c[1], weight=700)
        b += rect(x + 18, 36, 170, 70, '#ffffff', 'none', 6, 0)
        for k, t in enumerate(lines):
            b += T(x + 103, 124 + k * 16, t, 9.5, INK)
        b += T(x + 103, 182, crit, 9.5, c[1], weight=700)
    # 당뇨병: 혈관 속 포도당이 많다
    b += _vessel(32, 46, 142, 50)
    for k, (dx, dy) in enumerate(((10, 14), (34, 26), (58, 12), (82, 28), (106, 16), (126, 30), (20, 32), (70, 22), (118, 12))):
        b += _hexa(32 + dx, 46 + dy + 3, 5.5, DM)
    for dx in (46, 96):
        b += ellipse(32 + dx, 46 + 25, 7, 4.5, RBC, '#a83232', 0.8)
    # 고혈압: 바늘판
    b += _gauge(222 + 103, 92, 40)
    # 고지질혈증: 혈관 속 지방 방울과 벽에 쌓인 지방
    b += _vessel(476, 46, 142, 50)
    b += path('M520,52 Q546,70 572,52Z', FAT[0], FAT[1], 1.1)
    for (dx, dy, r) in ((14, 24, 5), (36, 30, 4), (94, 22, 5), (116, 32, 4.5), (128, 18, 4)):
        b += circle(476 + dx, 46 + dy, r, FAT[0], FAT[1], 1)
    b += ellipse(476 + 64, 46 + 32, 7, 4.5, RBC, '#a83232', 0.8)
    return svg(650, 198, b)


# ── 동맥 경화가 진행되는 과정 ─────────────────────────────────
def _artery(x0, plaque, clot=False):
    """혈관 세로 단면 한 토막. plaque = 지방 덩어리 높이(0이면 정상)"""
    x1 = x0 + 180
    b = rect(x0, 34, 180, 12, WALL[0], WALL[1], 0, 1.1) + rect(x0, 104, 180, 12, WALL[0], WALL[1], 0, 1.1)
    b += rect(x0, 46, 180, 58, '#fff8f6', 'none', 0, 0)
    if plaque:
        mx = x0 + 90
        b += path(f'M{mx - 60},46 C{mx - 30},{46 + plaque * 1.1} {mx + 30},{46 + plaque * 1.1} {mx + 60},46Z', FAT[0], FAT[1], 1.2)
        p2 = plaque * 0.6
        b += path(f'M{mx - 50},104 C{mx - 25},{104 - p2 * 1.1} {mx + 25},{104 - p2 * 1.1} {mx + 50},104Z', FAT[0], FAT[1], 1.2)
    # 적혈구: 지방이 쌓인 곳을 피해 지나간다
    rows = {0: ((60, 75, 90),) * 5, 18: ((60, 75, 90), (72, 84), (72, 84), (72, 84), (60, 75, 90)),
            26: ((62, 88), (75,), (), (75,), (62, 88))}[plaque]
    for k, ys in enumerate(rows):
        for y in ys:
            b += ellipse(x0 + 18 + k * 36, y, 7, 4, RBC, '#a83232', 0.8)
    if clot:
        b += path(f'M{x0 + 80},68 C{x0 + 86},62 {x0 + 100},64 {x0 + 102},72 C{x0 + 104},82 {x0 + 90},86 {x0 + 80},80Z',
                  '#8e2b2b', '#5e1a1a', 1)
    b += arrow(x0 - 8, 75, x0 + 6, 75, BLUE, 1.4) if x0 == 10 else ''
    return b


def fig_artery():
    b = ''
    panels = ((10, 0, False, '(가) 정상 동맥', ('혈액이 막힘없이 흐른다.',)),
              (235, 18, False, '(나) 혈관 벽에 지방이 쌓인다', ('혈관이 좁아지고', '탄력이 줄어든다(동맥 경화).')),
              (460, 26, True, '(다) 혈전이 혈관을 막는다', ('혈전(피 덩어리)이 심장이나 뇌의', '혈관을 막으면 심근 경색, 뇌졸중이 생긴다.')))
    for x0, pl, clot, title, lines in panels:
        b += T(x0 + 90, 16, title, 11, INK, weight=700)
        b += _artery(x0, pl, clot)
        for k, t in enumerate(lines):
            b += T(x0 + 90, 136 + k * 15, t, 9.8, INK)
    b += arrow(196, 75, 228, 75, GRAY, 1.6) + arrow(421, 75, 453, 75, GRAY, 1.6)
    return svg(650, 160, b)


# ── 조사 과정 ─────────────────────────────────────────────
def fig_process():
    steps = (('① 질문 정하기', '무엇이 궁금한가?'), ('② 방법 고안', '어떻게 알아볼까?'), ('③ 자료 수집', '출처를 함께 기록'),
             ('④ 정리·분석', '표와 그래프로'), ('⑤ 결론·발표', '예방 방안 제안'))
    b = ''
    for k, (t, s) in enumerate(steps):
        x = k * 134
        b += node(x, 4, 114, 56, t, '#f3f5f9', '#6b7486', INK, 11, sub=s, subsize=9)
        if k < 4:
            b += arrow(x + 115, 32, x + 133, 32, GRAY, 1.6)
    return svg(650, 64, b)


# ── 탐구: 설문 조사 결과 (가상의 자료) ──────────────────────
SURVEY = (('아침 식사를 자주 거른다.', 12), ('단 음료를 거의 매일 마신다.', 16),
          ('하루 운동 시간이 30분 미만이다.', 20), ('하루 수면 시간이 7시간 미만이다.', 18))


def fig_survey():
    x0, W, top, gap, bh = 218, 360, 34, 28, 18
    b = T(x0, 14, '“그렇다”고 답한 학생의 비율 (가상의 자료, 조사 대상 30명)', 10, INK, 'start', 700)
    for p in (25, 50, 75, 100):
        x = x0 + W * p / 100
        b += line(x, top - 6, x, top + 4 * gap - 6, '#e3e7ee', 1) + T(x, top + 4 * gap + 8, f'{p} %', 8.5, MUTED)
    b += line(x0, top - 6, x0, top + 4 * gap - 6, '#9aa3b2', 1.2) + T(x0, top + 4 * gap + 8, '0', 8.5, MUTED)
    for k, (t, n) in enumerate(SURVEY):
        y = top + k * gap
        w = W * n / 30
        b += T(x0 - 8, y + bh / 2 + 4, t, 9.8, INK, 'end')
        b += path(f'M{x0},{y} L{x0 + w - 4:.1f},{y} Q{x0 + w:.1f},{y} {x0 + w:.1f},{y + 4} L{x0 + w:.1f},{y + bh - 4} '
                  f'Q{x0 + w:.1f},{y + bh} {x0 + w - 4:.1f},{y + bh} L{x0},{y + bh}Z', '#7a9fd6', 'none', 0)
        b += T(x0 + w + 6, y + bh / 2 + 4, f'{round(100 * n / 30)} % ({n}명)', 9.5, INK, 'start')
    return svg(650, top + 4 * gap + 14, b)


# ── 예방하는 생활 습관 ──────────────────────────────────────
def _icon_plate(x, y):
    b = circle(x, y, 17, '#ffffff', '#9aa3b2', 1.2)
    b += path(f'M{x},{y} L{x},{y - 13} A13,13 0 0 1 {x + 12.4:.1f},{y + 4:.1f}Z', '#cfe8c6', 'none', 0)
    b += path(f'M{x},{y} L{x + 12.4:.1f},{y + 4:.1f} A13,13 0 0 1 {x - 9:.1f},{y + 9.4:.1f}Z', '#f6dcb0', 'none', 0)
    b += path(f'M{x},{y} L{x - 9:.1f},{y + 9.4:.1f} A13,13 0 0 1 {x},{y - 13}Z', '#f6c9c4', 'none', 0)
    return b + line(x + 22, y - 14, x + 22, y + 14, '#9aa3b2', 1.6)


def _icon_moon(x, y):
    b = circle(x, y, 14, '#f2c14e', 'none', 0) + circle(x + 7, y - 5, 12, '#ffffff', 'none', 0)
    return b + T(x + 14, y - 8, 'z', 10, '#6b7486', 'start', 700) + T(x + 20, y - 15, 'z', 8, '#6b7486', 'start', 700)


def _icon_nosmoke(x, y):
    b = rect(x - 14, y - 3, 24, 6, '#ffffff', '#9aa3b2', 1, 1) + rect(x + 10, y - 3, 5, 6, '#f2a35e', 'none', 0, 0)
    return b + circle(x, y, 16, 'none', RED, 2.2) + line(x - 11, y + 11, x + 11, y - 11, RED, 2.2)


def _icon_smile(x, y):
    b = circle(x, y, 15, '#fff3c4', '#d9b860', 1.2) + circle(x - 5, y - 4, 1.8, INK, 'none', 0) + circle(x + 5, y - 4, 1.8, INK, 'none', 0)
    return b + path(f'M{x - 7},{y + 4} Q{x},{y + 11} {x + 7},{y + 4}', 'none', INK, 1.4)


def _icon_check(x, y):
    b = rect(x - 12, y - 16, 24, 32, '#ffffff', '#9aa3b2', 3, 1.2) + rect(x - 5, y - 19, 10, 6, '#c9d0dc', 'none', 2, 0)
    for k in range(3):
        yy = y - 6 + k * 8
        b += path(f'M{x - 8},{yy} l2.5,2.5 l4,-5', 'none', PREV[1], 1.5) + line(x + 1, yy, x + 8, yy, '#c9d0dc', 1.2)
    return b


def fig_habits():
    cards = (('균형 잡힌 식사', ('알맞은 양을 먹고', '당, 소금, 기름을 줄인다.'), _icon_plate),
             ('규칙적인 운동', ('유산소 운동과 근력 운동', '근육이 늘면 기초 대사량 증가'), None),
             ('충분한 수면', ('잠이 부족하면 식욕이 늘고', '혈당 조절이 나빠진다.'), _icon_moon),
             ('금연과 절주', ('흡연과 지나친 음주는', '혈관을 손상시킨다.'), _icon_nosmoke),
             ('스트레스 관리', ('스트레스는 과식과', '혈압 상승으로 이어진다.'), _icon_smile),
             ('정기 건강 검진', ('증상이 없을 때 혈압, 혈당,', '혈중 지질을 확인한다.'), _icon_check))
    b = ''
    for k, (title, lines, icon) in enumerate(cards):
        x, y = (k % 3) * 222, (k // 3) * 96
        b += rect(x, y, 206, 86, PREV[0], PREV[1], 8, 1.2)
        b += circle(x + 30, y + 43, 22, '#ffffff', 'none', 0)
        b += icon(x + 30, y + 43) if icon else _runner(x + 31, y + 49, 0.42)
        b += T(x + 62, y + 28, title, 11, PREV[1], 'start', 700)
        for j, t in enumerate(lines):
            b += T(x + 62, y + 48 + j * 16, t, 9.3, INK, 'start')
    return svg(650, 182, b)


# ── 문제용 그림 (폭 ≤ 340) ─────────────────────────────────
def fig_q_energy():
    """A~C의 하루 에너지 섭취량과 소비량 (막대 두 개씩)"""
    data = (('A', 2000, 2400), ('B', 2500, 2500), ('C', 3000, 2400))
    x0, y0, H = 52, 150, 120          # 축 원점, 3000 kcal = H
    b = ''
    for v in (1000, 2000, 3000):
        y = y0 - H * v / 3000
        b += line(x0, y, 320, y, '#e3e7ee', 1) + T(x0 - 6, y + 3.5, f'{v}', 8.5, MUTED, 'end')
    b += line(x0, y0, 320, y0, '#9aa3b2', 1.2) + T(x0 - 6, y0 + 3.5, '0', 8.5, MUTED, 'end')
    b += T(14, 22, '(kcal)', 8.5, MUTED, 'start')
    for k, (nm, a, c) in enumerate(data):
        gx = x0 + 28 + k * 92
        for j, (v, col) in enumerate(((a, IN_E), (c, OUT_E))):
            h = H * v / 3000
            bx = gx + j * 26
            b += path(f'M{bx},{y0} L{bx},{y0 - h + 3:.1f} Q{bx},{y0 - h:.1f} {bx + 3},{y0 - h:.1f} L{bx + 21},{y0 - h:.1f} '
                      f'Q{bx + 24},{y0 - h:.1f} {bx + 24},{y0 - h + 3:.1f} L{bx + 24},{y0}Z', col[0], col[1], 1.1)
        b += T(gx + 25, y0 + 16, nm, 11, INK, weight=700)
    b += rect(180, 2, 11, 9, IN_E[0], IN_E[1], 1.5, 1) + T(195, 10.5, '섭취량', 9, INK, 'start')
    b += rect(246, 2, 11, 9, OUT_E[0], OUT_E[1], 1.5, 1) + T(261, 10.5, '소비량', 9, INK, 'start')
    return svg(330, 172, b)
