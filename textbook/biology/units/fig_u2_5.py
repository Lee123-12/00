"""Ⅱ-5 병원체와 우리 몸의 방어 작용: 그림

색 약속: 병원체 = 세균 BACT 초록·바이러스 VIR 빨강(Ⅰ-1과 같음), 원생생물 PROT 하늘, 곰팡이 FUNG 황토.
선천 면역 INNATE 주황, 후천 면역 ADAPT 남색(분류 그림·정리 표).
면역 세포: 큰포식세포 MAC 살구, 비만 세포 MAST 분홍(히스타민 HIS 자홍 점), 보조 T 림프구 HT 파랑,
세포독성 T 림프구 CT 보라, B 림프구 BC 초록, 형질 세포 PC 진초록, 기억 세포 MC 청록, 미성숙 림프구 LYM 회색.
항원(병원체 표면 조각) AG 빨간 세모, 항체 AB 진초록 Y. 몸의 세포 = 세포질 CYTO·세포막 MEMB.
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_1 import BACT, BACT_D, NUC_ACID, VIR, VIR_D, _corona, _ecoli
from units.fig_u1_2 import _lw
from units.fig_u2_3 import SKIN, SKIN_D, _eye, _stomach
from units.fig_u2_4 import VES

PROT = ('#dcebf8', '#3c6e9e')              # 원생생물
FUNG = ('#f3e7c9', '#8a6a2f')              # 곰팡이
INNATE = ('#fdebd6', '#c0661c')            # 선천 면역
ADAPT = ('#e3e8fa', '#4257a8')             # 후천 면역
MAC = ('#fde3cf', '#c4682b')               # 큰포식세포
MAST = ('#f8dcea', '#a8467a')              # 비만 세포
HIS = '#c63f8c'                            # 히스타민
HT = ('#dbe6fa', '#3a64b5')                # 보조 T 림프구
CT = ('#e9def7', '#6b4aa8')                # 세포독성 T 림프구
BC = ('#dcf0dc', '#3f8f4f')                # B 림프구
PC = ('#c6e6cd', '#2c7440')                # 형질 세포
MC = ('#d4eef1', '#23808f')                # 기억 세포
LYM = ('#eef0f4', '#6b7385')               # 미성숙 림프구
AG = '#d64545'                             # 항원
AB = '#2c7440'                             # 항체
TISSUE = '#fdf7f1'                         # 조직
THEME = ('#f9e8e6', '#b4474e')             # 개념 지도


# ── 작은 그림 조각 ───────────────────────────────────────
def _tri(x, y, up=True, s=1.0):
    h = 4.2 * s if up else -4.2 * s
    return poly([(x - 2.6 * s, y), (x + 2.6 * s, y), (x, y - h)], AG)


def _germ(cx, cy, s=1.0, rot=0, ag=True):
    """병원체(막대 모양 세균) + 표면의 항원(빨간 세모)"""
    b = rect(-13, -6, 26, 12, BACT, BACT_D, 6, 1.2)
    if ag:
        b += _tri(-6, -6) + _tri(6, -6) + _tri(-3, 6, False) + _tri(8, 6, False)
    return group(b, cx, cy, s, rot)


def _vir(cx, cy, r=5.0):
    """작은 바이러스 입자"""
    b = ''
    for k in range(8):
        a = 2 * math.pi * k / 8
        b += line(cx + r * math.cos(a), cy + r * math.sin(a), cx + (r + 2.6) * math.cos(a), cy + (r + 2.6) * math.sin(a),
                  VIR_D, 1.0)
    return b + circle(cx, cy, r, '#f3b8b0', VIR_D, 1.0)


def _lym(cx, cy, c, r=14, mark=None):
    """림프구: 핵이 세포의 대부분을 차지한다. mark = 핵 위 글자(B, T)"""
    b = circle(cx, cy, r, c[0], c[1], 1.4)
    b += circle(cx + r * 0.06, cy + r * 0.04, r * 0.66, mix(c[1], '#ffffff', 0.62), c[1], 0.8)
    if mark:
        b += T(cx + r * 0.06, cy + r * 0.04 + r * 0.26, mark, r * 0.68, c[1], weight=700)
    return b


def _plasma(cx, cy, r=16):
    """형질 세포: 한쪽으로 치우친 핵 + 항체를 만드는 소포체 줄무늬"""
    b = ellipse(cx, cy, r * 1.18, r * 0.95, PC[0], PC[1], 1.4)
    b += circle(cx - r * 0.5, cy, r * 0.38, mix(PC[1], '#ffffff', 0.55), PC[1], 0.8)
    for k in range(3):
        rr = r * (0.42 + 0.2 * k)
        b += path(f'M{cx + r * 0.05:.1f},{cy - rr:.1f} Q{cx + r * 0.05 + rr * 0.9:.1f},{cy:.1f} {cx + r * 0.05:.1f},{cy + rr:.1f}',
                  'none', PC[1], 0.8)
    return b


def _ab(x, y, s=1.0, rot=0, c=AB):
    """항체(Y 모양). (x, y) = 꼬리 끝, rot = 돌림(도, 0이면 팔이 위)"""
    st = ' stroke-linecap="round" stroke-linejoin="round"'
    d = 'M0,0 L0,-6 M0,-6 L-4.5,-11 M0,-6 L4.5,-11'
    return group(path(d, 'none', c, 2.0, extra=st), x, y, s, rot)


def _mac(cx, cy, r=24, seed=2):
    """큰포식세포: 울퉁불퉁한 세포 + 콩팥 모양 핵"""
    b = blob(cx, cy, r, k=5, amp=0.15, seed=seed, fill=MAC[0], stroke=MAC[1], sw=1.4)
    b += ellipse(cx - r * 0.2, cy + r * 0.12, r * 0.34, r * 0.26, mix(MAC[1], '#ffffff', 0.6), MAC[1], 0.9, rot=-20)
    return b


def _mast(cx, cy, r=15, release=0):
    """비만 세포: 알갱이(히스타민)가 가득. release > 0 이면 아래쪽으로 내보내는 알갱이를 그린다."""
    b = circle(cx, cy, r, MAST[0], MAST[1], 1.4)
    b += circle(cx, cy, r * 0.32, mix(MAST[1], '#ffffff', 0.55), MAST[1], 0.8)
    for k in range(11):
        a = 2 * math.pi * k / 11 + 0.3
        rr = r * (0.58 + 0.16 * (k % 2))
        b += circle(cx + rr * math.cos(a), cy + rr * math.sin(a), 1.6, HIS, 'none', 0)
    for k in range(release):
        b += circle(cx - 8 + 6 * k + 2 * (k % 2), cy + r + 6 + 5 * (k % 2), 1.7, HIS, 'none', 0)
    return b


def _host(cx, cy, r=22, broken=False):
    """바이러스에 감염된 몸의 세포"""
    b = circle(cx, cy, r, CYTO, MEMB, 1.4, '4 3' if broken else None)
    b += circle(cx - r * 0.25, cy - r * 0.15, r * 0.3, NUC[0], NUC[1], 1.0)
    for dx, dy in ((0.35, -0.3), (0.3, 0.38), (-0.3, 0.42)):
        b += _vir(cx + dx * r, cy + dy * r, 2.6)
    if broken:
        for a in (20, 140, 260):
            t = math.radians(a)
            b += line(cx + (r + 3) * math.cos(t), cy + (r + 3) * math.sin(t),
                      cx + (r + 9) * math.cos(t), cy + (r + 9) * math.sin(t), MEMB, 1.1)
    return b


# ── 개념 지도 ─────────────────────────────────────────────
CMAP = [
    ('병원체', [['세균', '바이러스'], ['원생생물', '곰팡이']]),
    ('선천 면역', [['방어벽', '식세포 작용'], ['염증 반응']]),
    ('후천 면역', [['세포성 면역', '체액성 면역'], ['1차·2차 면역 반응']]),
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
    b += T(650, 113, '다음 단원에서는 항원 항체 반응을 이용하여 혈액형을 판정한다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 병원체의 종류 ─────────────────────────────────────────
def _hypha(x0, y0, x1, y1, c=FUNG[1]):
    return path(f'M{x0},{y0} Q{(x0 + x1) / 2},{(y0 + y1) / 2 - 4} {x1},{y1}', 'none', c, 2.2)


def fig_pathogens():
    b = ''
    cx = [81, 244, 406, 569]
    # 세균
    b += _ecoli(cx[0] - 12, 58, L=96, H=44, flag=False)
    b += path(f'M{cx[0] + 36},58 C{cx[0] + 44},48 {cx[0] + 50},68 {cx[0] + 58},56 C{cx[0] + 63},49 {cx[0] + 67},60 {cx[0] + 72},55',
              'none', BACT_D, 1.3)
    b += callout(cx[0] - 2, 58, cx[0] + 4, 100, '유전 물질(DNA)', 9.5)
    b += callout(cx[0] - 58, 46, cx[0] - 64, 18, '세포벽·세포막', 9.5, anchor='start')
    # 바이러스
    b += _corona(cx[1] - 18, 58, r=30)
    b += callout(cx[1] + 7, 50, cx[1] + 38, 26, '단백질 껍질', 9.5)
    b += callout(cx[1] - 10, 60, cx[1] + 38, 92, '유전 물질', 9.5)
    # 원생생물(아메바)
    pts = []
    for i in range(48):
        a = 2 * math.pi * i / 48
        rr = 40 * (1 + 0.16 * math.sin(4 * a + 1) + 0.08 * math.sin(7 * a + 2))
        pts.append((cx[2] - 6 + rr * math.cos(a) * 1.15, 58 + rr * math.sin(a) * 0.82))
    b += smooth(pts, PROT[0], PROT[1], 1.4)
    b += circle(cx[2] - 12, 56, 11, NUC[0], NUC[1], 1.3) + circle(cx[2] - 9, 53, 3.2, '#b9a3de', 'none', 0)
    b += circle(cx[2] + 18, 66, 6, '#eef5fc', PROT[1], 0.9) + circle(cx[2] + 6, 40, 4, '#eef5fc', PROT[1], 0.9)
    b += callout(cx[2] - 12, 66, cx[2] + 34, 102, '핵(핵막 있음)', 9.5)
    # 곰팡이: 균사 + 포자 주머니
    base = 92
    b += _hypha(cx[3] - 66, base, cx[3] - 20, base + 2) + _hypha(cx[3] - 22, base + 2, cx[3] + 30, base - 1)
    b += _hypha(cx[3] + 28, base - 1, cx[3] + 62, base + 3) + _hypha(cx[3] - 40, base + 1, cx[3] - 54, base + 9)
    for k, (x, top) in enumerate(((cx[3] - 40, 30), (cx[3] - 2, 20), (cx[3] + 36, 36))):
        b += path(f'M{x},{base + 1} Q{x + (3 if k % 2 else -3)},{(base + top) / 2} {x},{top + 12}', 'none', FUNG[1], 2.0)
        b += circle(x, top, 12, FUNG[0], FUNG[1], 1.3)
        for j in range(7):
            a = 2 * math.pi * j / 7 + k
            b += circle(x + 6.5 * math.cos(a), top + 6.5 * math.sin(a), 1.9, FUNG[1], 'none', 0)
    b += callout(cx[3] + 44, 30, cx[3] + 56, 12, '포자', 9.5)
    b += callout(cx[3] + 50, base + 1, cx[3] + 52, base + 16, '균사', 9.5)
    # 이름과 특징
    names = [('세균', BACT_D, '핵막이 없는 단세포 생물'), ('바이러스', VIR_D, '세포가 아닌 작은 입자'),
             ('원생생물', PROT[1], '핵막이 있는 단세포 생물'), ('곰팡이', FUNG[1], '핵막이 있고 균사로 자람')]
    for x, (n, c, sub) in zip(cx, names):
        b += T(x, 134, n, 12, c, weight=700) + T(x, 151, sub, 9.5, MUTED)
    for x in (162, 325, 487):
        b += line(x, 8, x, 150, '#e1e4ea', 1, '4 3')
    return svg(650, 156, b)


# ── 방어 작용의 구분 ──────────────────────────────────────
def fig_defense():
    b = ''
    b += node(0, 34, 86, 40, '방어 작용', '#fff', INK, INK, 11.5)
    rows = [(INNATE, '선천 면역', '종류를 가리지 않고 빠르게', ['방어벽', '식세포 작용', '염증 반응'], 6),
            (ADAPT, '후천 면역', '특정 항원을 구별하여', ['세포성 면역', '체액성 면역'], 62)]
    for c, name, sub, kids, y in rows:
        b += path(f'M86,54 C100,54 100,{y + 20} 114,{y + 20}', 'none', MUTED, 1.4)
        b += node(114, y, 156, 40, name, c[0], c[1], c[1], 11.5, sub=sub, subsize=9)
        x = 288
        b += arrow(270, y + 20, 286, y + 20, c[1], 1.4, 6)
        for kid in kids:
            w = _lw(kid, 10) + 22
            b += rect(f'{x:.1f}', y + 8, f'{w:.1f}', 24, '#fff', c[1], 12, 1.1) + T(x + w / 2, y + 24.5, kid, 10, INK)
            x += w + 8
    return svg(650, 106, group(b, 82, 0))


# ── 방어벽: 피부, 점막, 눈물, 위산 ─────────────────────────
def _skin_block(x, y, w):
    """피부 단면: 각질층(납작한 세포) + 아래 살아 있는 세포"""
    b = rect(x, y, w, 12, '#efd9bd', '#b9946a', 1, 1.0)
    for k in range(1, 3):
        b += line(x + 1, y + 4 * k, x + w - 1, y + 4 * k, '#c9a983', 0.7)
    b += rect(x, y + 12, w, 30, '#fbe9dd', SKIN_D, 1, 1.0)
    for k in range(int(w / 16)):
        b += ellipse(x + 8 + 16 * k, y + 20, 6.5, 4.5, '#fff4ec', '#d9b9a2', 0.8)
        b += ellipse(x + 16 + 16 * k, y + 33, 6.5, 4.5, '#fff4ec', '#d9b9a2', 0.8) if 16 + 16 * k < w - 6 else ''
    return b


def fig_barriers():
    b = ''
    cx = [81, 244, 406, 569]
    # (가) 피부
    x0 = cx[0] - 62
    b += _skin_block(x0, 50, 124)
    b += _germ(cx[0] - 30, 24, 0.9) + _germ(cx[0] + 16, 30, 0.9, 20)
    b += T(cx[0] - 30, 45, '×', 13, RED, weight=700) + T(cx[0] + 18, 48, '×', 13, RED, weight=700)
    b += callout(cx[0] + 46, 52, cx[0] + 50, 22, '각질층', 9.5, anchor='middle')
    # (나) 숨관가지의 점막
    x0 = cx[1] - 64
    b += rect(x0, 62, 128, 30, '#fbe2e2', '#c98b8b', 1, 1.0)
    for k in range(8):
        b += rect(x0 + 2 + 16 * k, 64, 12, 26, '#fff3f2', '#d9a3a3', 2, 0.8)
    for k in range(32):
        xx = x0 + 3 + 4 * k
        b += path(f'M{xx},62 q2,-6 -1,-12', 'none', '#b06a6a', 0.8)
    b += path(f'M{x0},46 Q{cx[1]},40 {x0 + 128},44 L{x0 + 128},50 Q{cx[1]},46 {x0},52Z', '#f4efb8', '#b6a43a', 1.0)
    b += circle(cx[1] - 30, 45, 3, '#8a7f6a', 'none', 0) + _germ(cx[1] + 8, 44, 0.6)
    b += arrow(x0 + 10, 32, x0 + 110, 32, '#b6a43a', 1.6, 7)
    b += T(cx[1], 26, '점액과 함께 밖으로', 9, '#8a7a24')
    b += callout(x0 + 116, 47, x0 + 124, 104, '점액', 9.5, anchor='middle')
    b += callout(x0 + 72, 56, x0 + 72, 104, '섬모', 9.5, anchor='middle')
    # (다) 눈물
    b += _eye(cx[2] - 24, 52, 4, 1.7)
    b += path(f'M{cx[2] - 2},66 q-5,8 0,12 q5,-4 0,-12Z', '#bfe0f5', '#4f8fc4', 1.0)
    b += path(f'M{cx[2] + 6},80 q-4,7 0,10 q4,-3 0,-10Z', '#bfe0f5', '#4f8fc4', 1.0)
    gx, gy = cx[2] + 40, 50
    b += rect(gx - 15, gy - 7, 30, 14, BACT, BACT_D, 7, 1.2, ' stroke-dasharray="3 2.5"')
    b += T(gx, gy + 28, '세포벽 분해', 9, BACT_D)
    b += arrow(cx[2] + 10, 76, gx - 10, gy + 10, '#4f8fc4', 1.4, 6)
    b += T(cx[2] + 26, 102, '라이소자임', 9.5, '#2f6fa3', weight=700)
    # (라) 위
    b += _stomach(cx[3] - 10, 58, 3.0)
    for dx, dy in ((-20, 56), (-4, 68), (10, 52), (-20, 80), (16, 70)):
        b += T(cx[3] + dx, dy, 'H⁺', 8.5, '#c44b2b', weight=700)
    b += group(rect(-13, -6, 26, 12, BACT, BACT_D, 6, 1.2, ' stroke-dasharray="3 2.5"'), cx[3] + 2, 88, 0.85, -15)
    b += callout(cx[3] + 22, 64, cx[3] + 50, 40, '위산', 9.5)
    names = [('피부', '각질층이 병원체의 침입을 막는다.'), ('숨관가지의 점막', '점액이 붙잡고 섬모가 내보낸다.'),
             ('눈물·침·콧물', '라이소자임이 세균을 분해한다.'), ('위', '강한 산성의 위산이 병원체를 죽인다.')]
    for x, (n, sub) in zip(cx, names):
        b += T(x, 126, n, 11, INNATE[1], weight=700) + T(x, 143, sub, 9, MUTED)
    for x in (162, 325, 487):
        b += line(x, 8, x, 142, '#e1e4ea', 1, '4 3')
    return svg(650, 150, b)


# ── 식세포 작용 ───────────────────────────────────────────
def _pod_cell(cx, cy, R, bumps=(), seed=0, c=MAC):
    """위족이 있는 세포 윤곽. bumps = (방향(라디안), 높이 비율, 폭)"""
    pts = []
    n = 90
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = R * (1 + 0.05 * math.sin(5 * a + seed))
        for a0, amp, wid in bumps:
            d = (a - a0 + math.pi) % (2 * math.pi) - math.pi
            rr += R * amp * math.exp(-(d / wid) ** 2)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return smooth(pts, c[0], c[1], 1.4)


def _mac_nuc(cx, cy, s=1.0):
    return ellipse(cx, cy, 9 * s, 7 * s, mix(MAC[1], '#ffffff', 0.6), MAC[1], 0.9, rot=-20)


def fig_phago():
    b = ''
    cs = [74, 239, 404, 569]
    y = 56
    a0 = -0.38
    # ① 다가가기
    x = cs[0] - 12
    b += _pod_cell(x, y, 28, [(a0, 0.42, 0.22)]) + _mac_nuc(x - 8, y + 6)
    b += _germ(x + 28 * 1.42 * math.cos(a0) + 18, y + 28 * 1.42 * math.sin(a0) - 6, 0.9, -20)
    # ② 감싸기
    x = cs[1] - 10
    b += _pod_cell(x, y, 28, [(a0 - 0.4, 0.78, 0.13), (a0 + 0.4, 0.78, 0.13)], seed=1) + _mac_nuc(x - 8, y + 6)
    b += _germ(x + 38 * math.cos(a0), y + 38 * math.sin(a0), 0.85, -22)
    # ③ 분해
    x = cs[2] - 4
    b += _pod_cell(x, y, 30, seed=2) + _mac_nuc(x - 12, y + 9)
    b += circle(x + 9, y - 6, 12, '#fff8f0', MAC[1], 1.0)
    b += group(rect(-13, -6, 26, 12, BACT, BACT_D, 6, 1.0, ' stroke-dasharray="3 2"'), x + 9, y - 6, 0.6, -20)
    for dx, dy in ((26, 6), (20, -24), (-4, -18)):
        b += circle(x + dx, y + dy, 3.6, '#e7def5', PURPLE, 0.9)
    b += callout(x + 20, y - 24, x + 44, y - 40, '분해 효소', 9, MUTED)
    # ④ 항원 제시
    x = cs[3] - 8
    b += _pod_cell(x, y, 30, seed=3) + _mac_nuc(x - 10, y + 8)
    for k, a in enumerate((-1.25, -0.75, -0.25)):
        px, py = x + 30.5 * math.cos(a), y + 30.5 * math.sin(a)
        rot = math.degrees(a) + 90
        b += group(poly([(-2.8, 0), (2.8, 0), (0, -4.6)], AG), px, py, 1, rot)
    for dx, dy in ((40, 18), (46, 30), (36, 34)):
        b += circle(x + dx, y + dy, 1.8, '#a3a8b4', 'none', 0)
    b += callout(x + 26, y - 18, x + 46, y - 38, '항원 조각', 9, AG)
    for k in range(3):
        b += arrow(cs[k] + 62, y, cs[k] + 92, y, MUTED, 1.6, 7)
    caps = [('① 다가간다', '위족을 뻗는다.'), ('② 감싸서 삼킨다', '세포막으로 병원체를 감싼다.'),
            ('③ 분해한다', '식포 속에서 효소로 분해한다.'), ('④ 조각을 제시한다', '일부 조각을 세포 표면에 내놓는다.')]
    for x, (t1, t2) in zip(cs, caps):
        b += T(x, 112, t1, 10.5, MAC[1], weight=700) + T(x, 127, t2, 9, MUTED)
    return svg(650, 132, b)


# ── 염증 반응 ─────────────────────────────────────────────
def _wound_panel(x0, stage):
    """염증 반응 한 단계(폭 200). stage = 1, 2, 3"""
    b = rect(x0, 26, 200, 80, TISSUE, '#eadfd3', 2, 0.8)
    b += rect(x0, 16, 200, 10, '#efd9bd', '#b9946a', 1, 1.0) + line(x0 + 1, 21, x0 + 199, 21, '#c9a983', 0.7)
    vt, vh = (96, 30) if stage == 2 else (100, 22)
    b += rect(x0, vt, 200, vh, VES[0], VES[1], vh / 2, 1.3, ' stroke-dasharray="14 5"' if stage == 2 else '')
    for k in range(5):
        b += ellipse(x0 + 22 + 40 * k, vt + vh / 2, 7, 4.5, '#e9a3a0', '#c0453b', 0.8)
    b += poly([(x0 + 56, 0), (x0 + 66, 0), (x0 + 63, 58)], '#a77a4f', '#7a5634', 1)
    if stage < 3:
        for gx, gy, r in ((x0 + 80, 50, 15), (x0 + 46, 66, -25), (x0 + 88, 72, 40)):
            b += _germ(gx, gy, 0.75, r)
    if stage == 1:
        b += _mast(x0 + 140, 58, 15, release=0)
        for k, (dx, dy) in enumerate(((-6, 22), (2, 26), (-2, 31), (6, 33), (-8, 36))):
            b += circle(x0 + 140 + dx, 58 + dy, 1.7, HIS, 'none', 0)
        b += T(x0 + 160, 40, '비만 세포', 9, MAST[1], 'start', 700)
        b += T(x0 + 152, 92, '히스타민', 9, HIS, 'start', 700)
    if stage == 2:
        for gx in (x0 + 70, x0 + 120):
            b += blob(gx, vt + 2, 8, k=5, amp=0.15, seed=int(gx) % 5, fill=MAC[0], stroke=MAC[1], sw=1.2)
            b += arrow(gx + 2, vt - 9, gx - 6, vt - 30, MAC[1], 1.4, 6)
        b += blob(x0 + 160, vt + vh / 2, 8, k=5, amp=0.15, seed=3, fill=MAC[0], stroke=MAC[1], sw=1.2)
        b += T(x0 + 150, 52, '백혈구가', 9, MAC[1], weight=700) + T(x0 + 150, 64, '모여든다', 9, MAC[1], weight=700)
    if stage == 3:
        for mx, my, sd in ((x0 + 92, 56, 1), (x0 + 38, 66, 2)):
            b += blob(mx, my, 14, k=5, amp=0.15, seed=sd, fill=MAC[0], stroke=MAC[1], sw=1.3)
            b += circle(mx + 3, my - 2, 6, '#fff8f0', MAC[1], 0.8)
            b += group(rect(-13, -6, 26, 12, BACT, BACT_D, 6, 1.0, ' stroke-dasharray="3 2"'), mx + 3, my - 2, 0.34)
        b += callout(x0 + 104, 50, x0 + 150, 44, '큰포식세포', 9, MAC[1])
    return b


def fig_inflam():
    b = ''
    xs = [0, 225, 450]
    for k, x0 in enumerate(xs):
        b += _wound_panel(x0, k + 1)
    for x0 in xs[:2]:
        b += arrow(x0 + 203, 66, x0 + 222, 66, MUTED, 1.6, 7)
    caps = [('① 비만 세포가 히스타민 분비', '상처로 병원체가 들어온다.'),
            ('② 모세 혈관 확장, 투과성 증가', '백혈구가 혈관 밖으로 나온다.'),
            ('③ 식세포 작용으로 병원체 제거', '시간이 지나면 조직이 회복된다.')]
    for x0, (t1, t2) in zip(xs, caps):
        b += T(x0 + 100, 148, t1, 10.5, INNATE[1], weight=700) + T(x0 + 100, 163, t2, 9, MUTED)
    return svg(650, 168, b)


# ── 림프구의 생성과 성숙 ──────────────────────────────────
def _bone(cx, cy, L=96):
    b = ''
    for sx in (-1, 1):
        for sy in (-1, 1):
            b += circle(cx + sx * (L / 2 - 6), cy + sy * 7, 9.5, '#f4ead6', '#a88b5d', 1.2)
    b += rect(cx - L / 2 + 6, cy - 8, L - 12, 16, '#f4ead6', 'none', 0, 0)
    b += line(cx - L / 2 + 8, cy - 8, cx + L / 2 - 8, cy - 8, '#a88b5d', 1.2)
    b += line(cx - L / 2 + 8, cy + 8, cx + L / 2 - 8, cy + 8, '#a88b5d', 1.2)
    b += rect(cx - L / 2 + 16, cy - 4, L - 32, 8, '#ec9a8f', '#c86a5e', 4, 0.8)
    return b


def _thymus(cx, cy, s=1.0):
    b = ellipse(-7, 0, 8.5, 14, '#f7d9d0', '#b06a58', 1.2, rot=10)
    b += ellipse(7, 0, 8.5, 14, '#f7d9d0', '#b06a58', 1.2, rot=-10)
    return group(b, cx, cy, s)


def fig_lympho():
    b = ''
    b += _bone(58, 64, 100) + T(58, 92, '골수', 10.5, '#a05a4f', weight=700)
    b += T(58, 106, '(뼈 속)', 9, MUTED)
    b += arrow(112, 64, 140, 64, MUTED, 1.6, 7)
    b += _lym(160, 64, LYM, 14) + T(160, 92, '림프구', 10, INK, weight=700) + T(160, 106, '만들어짐', 9, MUTED)
    # B 림프구: 골수에서 성숙
    b += path('M176,56 C210,30 240,26 288,26', 'none', BC[1], 1.6) + arrow(286, 26, 296, 26, BC[1], 1.6, 7)
    b += T(226, 22, '골수에서 성숙', 9, BC[1])
    b += _lym(314, 26, BC, 15, 'B') + T(336, 24, 'B 림프구', 11, BC[1], 'start', 700)
    b += T(336, 38, '형질 세포·기억 세포로 분화(체액성 면역)', 9, MUTED, 'start')
    # T 림프구: 가슴샘에서 성숙
    b += path('M176,72 C196,92 210,98 226,98', 'none', HT[1], 1.6) + arrow(224, 98, 234, 98, HT[1], 1.6, 7)
    b += _thymus(250, 98) + T(250, 124, '가슴샘', 9.5, '#a05a4f', weight=700)
    b += arrow(266, 98, 294, 98, HT[1], 1.6, 7) + T(280, 92, '성숙', 9, HT[1])
    b += _lym(314, 98, LYM, 15, 'T') + T(336, 96, 'T 림프구', 11, HT[1], 'start', 700)
    b += T(336, 110, '가슴샘에서 성숙', 9, MUTED, 'start')
    b += path('M416,94 C436,94 440,80 456,80', 'none', HT[1], 1.4) + arrow(454, 80, 462, 80, HT[1], 1.4, 6)
    b += path('M416,102 C436,102 440,116 456,116', 'none', CT[1], 1.4) + arrow(454, 116, 462, 116, CT[1], 1.4, 6)
    b += _lym(476, 80, HT, 11, 'T') + T(492, 84, '보조 T 림프구', 10, HT[1], 'start', 700)
    b += _lym(476, 116, CT, 11, 'T') + T(492, 120, '세포독성 T 림프구', 10, CT[1], 'start', 700)
    return svg(650, 130, b)


# ── 후천 면역의 과정 ──────────────────────────────────────
def _present(cx, cy, R=24, seed=4):
    """항원 조각을 제시한 큰포식세포"""
    b = _pod_cell(cx, cy, R, seed=seed) + _mac_nuc(cx - 6, cy + 5, 0.9)
    for a in (-0.55, 0.0, 0.55):
        px, py = cx + (R + 0.5) * math.cos(a), cy + (R + 0.5) * math.sin(a)
        b += group(poly([(-2.8, 0), (2.8, 0), (0, -4.6)], AG), px, py, 1, math.degrees(a) + 90)
    return b


def fig_adaptive():
    b = ''
    # 두 갈래 바탕
    b += rect(0, 116, 316, 196, mix(CT[0], '#ffffff', 0.45), CT[1], 8, 1.0, ' stroke-dasharray="5 3"')
    b += rect(334, 116, 316, 196, mix(BC[0], '#ffffff', 0.45), BC[1], 8, 1.0, ' stroke-dasharray="5 3"')
    b += T(12, 136, '세포성 면역', 12, CT[1], 'start', 700)
    b += T(638, 136, '체액성 면역', 12, BC[1], 'end', 700)
    # 위: 병원체 → 큰포식세포 → 보조 T 림프구
    b += _germ(40, 42, 1.15) + T(40, 76, '병원체(항원)', 9.5, INK, weight=700)
    b += arrow(62, 42, 106, 42, MUTED, 1.6, 7) + T(84, 34, '삼킴', 9, MUTED)
    b += _present(136, 42) + T(136, 84, '큰포식세포', 10, MAC[1], weight=700)
    b += T(136, 97, '항원 조각 제시', 9, MUTED)
    b += arrow(168, 42, 300, 42, MAC[1], 1.8, 8) + T(234, 34, '항원 조각을 보여 준다', 9, MAC[1])
    b += _lym(322, 42, HT, 17, 'T') + T(346, 38, '보조 T 림프구', 10.5, HT[1], 'start', 700)
    b += T(346, 52, '항원을 인식하여 활성화된다.', 9, MUTED, 'start')
    # 보조 T 림프구 → 두 갈래
    b += path('M306,54 C250,96 166,112 148,140', 'none', HT[1], 1.6) + arrow(149, 137, 143, 146, HT[1], 1.6, 7)
    b += path('M338,56 C380,92 400,112 404,140', 'none', HT[1], 1.6) + arrow(404, 136, 405, 146, HT[1], 1.6, 7)
    b += T(222, 108, '증식을 돕는다', 9, HT[1], 'start') + T(386, 96, '증식·분화를 돕는다', 9, HT[1], 'start')
    # 세포성 면역
    b += _lym(140, 164, CT, 16, 'T') + T(164, 160, '세포독성 T 림프구', 10.5, CT[1], 'start', 700)
    b += T(164, 174, '감염된 세포를 찾아간다.', 9, MUTED, 'start')
    b += arrow(140, 182, 140, 222, CT[1], 1.8, 8)
    b += _host(140, 256, 24, broken=True) + _lym(172, 236, CT, 10)
    b += T(186, 258, '감염된 세포를 파괴', 10, CT[1], 'start', 700)
    b += T(186, 272, '숨은 병원체까지 없앤다.', 9, MUTED, 'start')
    # 체액성 면역
    b += _lym(406, 164, BC, 16, 'B') + T(386, 168, 'B 림프구', 10.5, BC[1], 'end', 700)
    b += arrow(424, 164, 500, 164, BC[1], 1.8, 8) + T(462, 156, '분화', 9, BC[1])
    b += _plasma(524, 164, 17) + T(524, 194, '형질 세포', 10.5, PC[1], weight=700)
    b += T(524, 207, '항체를 만들어 분비', 9, MUTED)
    for k, (x, y, r) in enumerate(((556, 150, 60), (572, 166, 75), (560, 180, 95))):
        b += _ab(x, y, 1.0, r)
    b += arrow(406, 182, 406, 226, MC[1], 1.8, 8)
    b += _lym(406, 244, MC, 14) + T(426, 240, '기억 세포', 10.5, MC[1], 'start', 700)
    b += T(426, 254, '몸속에 오래 남는다(4절).', 9, MUTED, 'start')
    gx, gy = 606, 232
    b += _germ(gx, gy, 1.0)
    for x, y, r in ((gx - 6, gy - 13, 180), (gx + 6, gy - 13, 180), (gx - 3, gy + 13, 0), (gx + 8, gy + 13, 0)):
        b += _ab(x, y - (6 if r == 180 else -6) * 0 + (-4 if r == 180 else 4), 0.9, r)
    b += arrow(590, 190, 600, 210, AB, 1.4, 6)
    b += T(606, 270, '항원 항체 반응', 10, AB, weight=700)
    b += T(606, 283, '큰포식세포가 제거', 9, MUTED)
    return svg(650, 316, b)


# ── 1차 면역 반응과 2차 면역 반응 ─────────────────────────
RESP1 = ((0, 0), (5, 0.0), (8, 0.04), (11, 0.14), (14, 0.21), (17, 0.19), (22, 0.11), (28, 0.065), (34, 0.05))
RESP2 = ((34, 0.05), (35.5, 0.08), (37, 0.3), (39, 0.7), (41, 0.9), (44, 0.97), (48, 0.88), (54, 0.74), (60, 0.64))


def _graph_xy(x0, y0, w, h, t, v, tmax=60, vmax=1.15):
    return x0 + t / tmax * w, y0 + h - v / vmax * h


def fig_response():
    b = ''
    x0, y0, w, h = 46, 26, 318, 116
    b += arrow(x0, y0 + h, x0 + w + 16, y0 + h, INK, 1.2, 7) + arrow(x0, y0 + h, x0, y0 - 8, INK, 1.2, 7)
    b += T(x0 - 4, y0 - 14, '혈중 항체 농도(상댓값)', 9, MUTED, 'start')
    b += T(x0 + w + 16, y0 + h + 26, '시간(일)', 9, MUTED, 'end')
    for t in range(0, 61, 10):
        x, _ = _graph_xy(x0, y0, w, h, t, 0)
        b += line(x, y0 + h, x, y0 + h + 3, INK, 0.9) + T(x, y0 + h + 14, str(t), 8.5, MUTED)
    for t, lab in ((0, '항원 X 첫 침입'), (34, '항원 X 다시 침입')):
        x, _ = _graph_xy(x0, y0, w, h, t, 0)
        b += line(x, y0 + h, x, y0 + 4, MUTED, 1, '3 3') + T(x + 4, y0 + 12, lab, 9, INK, 'start', 700)
    P1 = [_graph_xy(x0, y0, w, h, t, v) for t, v in RESP1]
    P2 = [_graph_xy(x0, y0, w, h, t, v) for t, v in RESP2]
    b += smooth(P1, 'none', AB, 2.4, closed=False) + smooth(P2, 'none', AB, 2.4, closed=False)
    x, y = _graph_xy(x0, y0, w, h, 14, 0.21)
    b += T(x + 2, y - 26, '1차 면역 반응', 10, AB, weight=700) + T(x + 2, y - 13, '늦게, 적게', 9, MUTED)
    x, y = _graph_xy(x0, y0, w, h, 50, 0.42)
    b += T(x, y, '2차 면역 반응', 10, AB, weight=700) + T(x, y + 13, '빠르게, 많이', 9, MUTED)
    b += T((x0 + x0 + w) / 2, 196, '(가) 같은 항원이 두 번 들어왔을 때의 항체 농도', 9.5, INK, weight=700)
    # (나) 기억 세포의 작용
    X = 398
    b += T(X, 22, '첫 침입', 10, INK, 'start', 700)
    b += node(X, 32, 70, 28, 'B 림프구', BC[0], BC[1], BC[1], 10)
    b += arrow(X + 70, 46, X + 96, 46, PC[1], 1.5, 6)
    b += node(X + 96, 32, 70, 28, '형질 세포', PC[0], PC[1], PC[1], 10)
    b += arrow(X + 166, 46, X + 184, 46, PC[1], 1.5, 6)
    b += _ab(X + 196, 54) + _ab(X + 210, 54)
    b += path(f'M{X + 60},60 C{X + 76},78 {X + 84},80 {X + 94},80', 'none', MC[1], 1.5) + arrow(X + 92, 80, X + 96, 80, MC[1], 1.5, 6)
    b += node(X + 96, 66, 70, 28, '기억 세포', MC[0], MC[1], MC[1], 10)
    b += path(f'M{X + 131},94 C{X + 131},112 {X + 74},106 {X + 66},126', 'none', MC[1], 1.3, '4 3')
    b += arrow(X + 67, 123, X + 63, 133, MC[1], 1.3, 6)
    b += T(X + 137, 113, '몸속에 남는다', 9, MC[1], 'start')
    b += T(X, 126, '다시 침입', 10, INK, 'start', 700)
    b += node(X, 136, 70, 28, '기억 세포', MC[0], MC[1], MC[1], 10)
    b += arrow(X + 70, 150, X + 96, 150, PC[1], 2.4, 8)
    b += node(X + 96, 136, 70, 28, '형질 세포', PC[0], PC[1], PC[1], 10)
    b += arrow(X + 166, 150, X + 184, 150, PC[1], 1.5, 6)
    for k in range(4):
        b += _ab(X + 194 + 12 * k, 158 - 6 * (k % 2))
    b += T(X + 83, 178, '빠르게 분화', 9, PC[1])
    b += T(X + 125, 196, '(나) 기억 세포의 작용', 9.5, INK, weight=700)
    return svg(650, 202, b)


# ── 문제 그림 ─────────────────────────────────────────────
def fig_q_inflam():
    b = rect(0, 24, 300, 78, TISSUE, '#eadfd3', 2, 0.8)
    b += rect(0, 14, 300, 10, '#efd9bd', '#b9946a', 1, 1.0)
    b += rect(0, 100, 300, 26, VES[0], VES[1], 13, 1.3, ' stroke-dasharray="14 5"')
    for k in range(6):
        b += ellipse(22 + 50 * k, 113, 7, 4.5, '#e9a3a0', '#c0453b', 0.8)
    b += poly([(116, 0), (126, 0), (123, 58)], '#a77a4f', '#7a5634', 1)
    for gx, gy, r in ((140, 50, 15), (104, 70, -25)):
        b += _germ(gx, gy, 0.75, r)
    # A: 비만 세포와 ㉠
    b += _mast(222, 52, 14)
    for dx, dy in ((-6, 22), (2, 26), (-2, 31), (6, 33), (-8, 37)):
        b += circle(222 + dx, 52 + dy, 1.7, HIS, 'none', 0)
    b += T(246, 46, 'A', 12, INK, 'start', 700) + T(236, 90, '㉠', 11, INK, 'start', 700)
    # B: 큰포식세포
    b += blob(56, 58, 15, k=5, amp=0.15, seed=1, fill=MAC[0], stroke=MAC[1], sw=1.3)
    b += circle(60, 55, 6.5, '#fff8f0', MAC[1], 0.8)
    b += group(rect(-13, -6, 26, 12, BACT, BACT_D, 6, 1.0), 60, 55, 0.36)
    b += T(30, 42, 'B', 12, INK, 'end', 700)
    b += blob(170, 100, 8, k=5, amp=0.15, seed=3, fill=MAC[0], stroke=MAC[1], sw=1.2)
    b += callout(260, 113, 284, 134, '모세 혈관', 9, MUTED, 'end')
    return svg(300, 140, b)


def fig_q_flow():
    b = ''
    b += blob(26, 40, 17, k=5, amp=0.15, seed=4, fill=MAC[0], stroke=MAC[1], sw=1.3)
    b += _mac_nuc(22, 44, 0.7) + T(26, 76, '큰포식세포', 9, INK)
    for k, (x, lab) in enumerate(((104, '㉠'), (182, '㉡'), (260, '㉢'))):
        b += arrow(x - 56 if k else 46, 40, x - 18, 40, MUTED, 1.4, 6)
        b += circle(x, 40, 16, '#f1f2f5', '#6b7385', 1.3) + T(x, 45, lab, 12, INK, weight=700)
    b += _ab(290, 38) + _ab(300, 50) + T(296, 68, '항체', 9, AB, 'middle', 700)
    b += arrow(182, 57, 182, 92, MUTED, 1.4, 6)
    b += circle(182, 108, 14, '#f1f2f5', '#6b7385', 1.3) + T(202, 112, '기억 세포', 9.5, INK, 'start', 700)
    return svg(320, 126, b)


QX = ((0, 0), (6, 0.0), (9, 0.04), (12, 0.14), (15, 0.2), (18, 0.18), (23, 0.1), (30, 0.06))
QX2 = ((30, 0.06), (31.5, 0.1), (33, 0.36), (35, 0.74), (37, 0.92), (40, 0.98), (45, 0.86), (50, 0.76))
QY = ((30, 0), (36, 0.0), (39, 0.05), (42, 0.15), (45, 0.21), (48, 0.19), (50, 0.17))


def fig_q_graph():
    b = ''
    x0, y0, w, h = 30, 22, 262, 86
    b += arrow(x0, y0 + h, x0 + w + 10, y0 + h, INK, 1.1, 6) + arrow(x0, y0 + h, x0, y0 - 8, INK, 1.1, 6)
    b += T(x0 - 2, y0 - 12, '혈중 항체 농도', 8.5, MUTED, 'start')

    def xy(t, v):
        return x0 + t / 50 * w, y0 + h - v / 1.1 * h
    for t, sub in ((0, '0'), (30, '1')):
        x, _ = xy(t, 0)
        b += line(x, y0 + h, x, y0 + 2, MUTED, 1, '3 3') + T(x, y0 + h + 14, sb('t', sub), 10, INK)
    b += T(xy(0, 0)[0] + 4, y0 + 8, 'X 주사', 8.5, INK, 'start', 700)
    b += T(xy(30, 0)[0] + 4, y0 + 8, 'X, Y 주사', 8.5, INK, 'start', 700)
    xa, xb = xy(0, 0)[0], xy(30, 0)[0]
    b += T((xa + xb) / 2, y0 + h + 14, '구간 Ⅰ', 9, INK, weight=700)
    b += smooth([xy(t, v) for t, v in QX], 'none', AB, 2.0, closed=False)
    b += smooth([xy(t, v) for t, v in QX2], 'none', AB, 2.0, closed=False)
    b += smooth([xy(t, v) for t, v in QY], 'none', '#c2571c', 2.0, closed=False, dash='5 3')
    b += T(x0 + w + 10, y0 + h + 14, '시간', 8.5, MUTED, 'end')
    ly = y0 + h + 32
    b += line(60, ly - 3, 84, ly - 3, AB, 2.0) + T(88, ly, 'X에 대한 항체', 8.5, INK, 'start')
    b += line(170, ly - 3, 194, ly - 3, '#c2571c', 2.0, '5 3') + T(198, ly, 'Y에 대한 항체', 8.5, INK, 'start')
    return svg(310, 146, b)
