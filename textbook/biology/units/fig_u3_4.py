"""Ⅲ-4 생물의 분류 체계: 그림

색 약속: 역마다 한 색 — 세균역 DOM['bac'] 파랑, 고균역 DOM['arc'] 주황, 진핵생물역 DOM['euk'] 보라.
진핵생물역의 계 — 원생생물계 KING['pro'] 분홍, 식물계 KING['pla'] 초록, 균계 KING['fun'] 갈색, 동물계 KING['ani'] 빨강.
분류 단계는 한 색(파랑)의 밝기로 나타낸다(큰 단계일수록 밝다). 계통수의 분기점은 보라 번호, 새 형질이 생긴 가지는 주황 눈금.
그림 도구: _equine(말·당나귀·노새), _dog, _tree(직각 계통수), _tick(형질 눈금), _cell_bac·_cell_arc·_cell_euk(세 역의 세포),
_shark, _lizard, _moss, _fern, _mold, _yeast2, _jelly, _kbox(분류 열쇠 상자).
"""
import math

from draw import *  # noqa: F401,F403
from units.fig_u1_1 import _amoeba, _frog, _paramecium
from units.fig_u1_2 import _fish, _lw
from units.fig_u1_6 import _alga, _mushroom, _rabbit
from units.fig_u1_7 import _bee, _pine
from units.fig_u2_7 import _mouse
from units.fig_u3_1 import THEME

DOM = {'bac': ('#dcebfb', '#2f6db0'), 'arc': ('#fde6c8', '#b8691a'), 'euk': ('#ece4f7', '#6a4ca3')}
KING = {'pro': ('#fbe1ec', '#b0477a'), 'pla': ('#ddf1d2', '#3f7a2a'), 'fun': ('#efe3d3', '#8a5f32'),
        'ani': ('#fde0d8', '#c0503a')}
RANK = ('#eef3fb', '#28488f')            # 분류 단계: 밝은 파랑 → 진한 파랑
TICK = '#d9822b'                         # 새 형질 눈금
NODE = PURPLE                            # 분기점 번호
PANEL = '#f5f7fa'
OK_C, NO_C = '#2f7d32', '#c0392b'


def _it(s):
    return f'<tspan font-style="italic">{s}</tspan>'


def _num(x, y, n, c=NODE, r=6.5):
    """분기점 번호(원 안의 숫자)"""
    return circle(x, y, r, '#fff', c, 1.3) + T(x, y + 3.3, str(n), 8.5, c, weight=700)


# ── 개념 지도 ────────────────────────────────────────────
CMAP = [
    ('분류의 기초', [['분류 단계', '종'], ['학명', '이명법']]),
    ('계통수', [['분기점', '공통 조상'], ['유연관계']]),
    ('3역 분류 체계', [['세균역', '고균역', '진핵생물역'], ['원생생물계·식물계·균계·동물계']]),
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
    b += T(650, 113, '각 계에 속하는 동물과 식물의 분류(문 수준)는 Ⅲ-5에서 다룬다.', 8.5, MUTED, 'end')
    return svg(650, 117, b)


# ── 그림 1: 분류 단계 (호랑이) ─────────────────────────────
RANKS = [('역', '진핵생물역', '+ 소나무, 버섯, 아메바 …'),
         ('계', '동물계', '+ 나비, 지렁이, 해파리 …'),
         ('문', '척삭동물문', '+ 고등어, 개구리, 참새 …'),
         ('강', '포유강', '+ 쥐, 고래, 사람 …'),
         ('목', '식육목', '+ 늑대, 곰 …'),
         ('과', '고양이과', '+ 고양이, 스라소니 …'),
         ('속', '표범속', '+ 사자, 표범 …'),
         ('종', '호랑이', '')]


def fig_ranks():
    b = T(20, 12, '단계', 9, MUTED, weight=700) + T(240, 12, '호랑이가 속한 분류군', 9, MUTED, weight=700)
    b += T(420, 12, '같은 분류군에 함께 드는 생물(예)', 9, MUTED, 'start', 700)
    cx, top, step = 240, 20, 27
    for i, (rk, name, ex) in enumerate(RANKS):
        y = top + i * step
        t = 0.06 + i * 0.1
        w = 330 - i * 34
        fill = mix(RANK[0], RANK[1], t)
        col = '#fff' if t > 0.5 else INK
        b += circle(20, y + 11.5, 10, '#fff', RANK[1], 1.2) + T(20, y + 15.5, rk, 11, RANK[1], weight=700)
        b += rect(cx - w / 2, y, w, 23, fill, mix(RANK[0], RANK[1], t + 0.25), 4, 1)
        b += T(cx, y + 16, name, 10.5, col, weight=700)
        if ex:
            b += line(cx + w / 2 + 4, y + 11.5, 414, y + 11.5, '#c9d3e3', 1, '2 2')
            b += T(420, y + 15.5, ex, 9.5, INK, 'start')
        else:
            b += line(cx + w / 2 + 4, y + 11.5, 414, y + 11.5, '#c9d3e3', 1, '2 2')
            b += T(420, y + 15.5, f'학명 {_it("Panthera tigris")}', 9.5, INK, 'start')
    yb = top + 8 * step + 8
    b += arrow(40, 26, 40, yb - 12, RANK[1], 1.6, 7)
    b += T(52, yb - 2, '아래 단계로 갈수록 한 분류군에 드는 생물은 적어지고, 그 생물들의 공통 특징은 많아진다(유연관계가 가깝다).',
           9, RANK[1], 'start', 700)
    return svg(650, yb + 4, b)


# ── 그림 2: 종의 판단 ─────────────────────────────────────
HORSE = ('#b98250', '#5e3b1d')
DONKEY = ('#b3ada6', '#5c5650')
MULE = ('#a2835f', '#4f3c2a')


def _equine(x, y, s=1.0, c=HORSE, ear=5, mane=True):
    """옆에서 본 말·당나귀·노새(오른쪽을 봄). (x, y) = 발 아래 가운데, ear = 귀 길이"""
    f, d = c
    b = ''
    for lx, sh in ((-17, -1), (-11, 1), (12, -1), (18, 1)):                      # 다리
        b += line(lx, -24, lx + sh, 0, d, 3.4) + line(lx, -24, lx + sh, -1, f, 2)
    b += path('M-25,-36 Q-36,-30 -33,-14', 'none', d, 2.6)                       # 꼬리
    b += ellipse(0, -32, 27, 11.5, f, d, 1.2)                                     # 몸통
    b += poly([(14, -40), (22, -28), (36, -55), (27, -62)], f, d, 1.2)            # 목
    b += ellipse(39, -55, 11.5, 5.6, f, d, 1.2, 32)                               # 머리
    b += poly([(28, -61), (26 + ear * 0.2, -61 - ear), (32, -62)], f, d, 1.0)     # 귀
    b += circle(36, -58, 1.2, INK, 'none', 0)
    if mane:
        b += path('M15,-42 Q22,-55 27,-63', 'none', d, 3.0)
    return group(b, x, y, s)


def _dog(x, y, s=1.0, kind='jindo'):
    """옆에서 본 개(오른쪽을 봄). kind = 'jindo'(뾰족한 귀, 말린 꼬리) / 'poodle'(곱슬 털) / 'pup'"""
    if kind == 'poodle':
        f, d = '#8a7a6c', '#3f362e'
    elif kind == 'pup':
        f, d = '#d9c3a2', '#6b5338'
    else:
        f, d = '#f4ead6', '#8a7350'
    b = ''
    for lx in (-11, -6, 8, 13):
        b += line(lx, -10, lx, 0, d, 3.2) + line(lx, -10, lx, -1, f, 1.8)
    if kind == 'poodle':
        for cx_, cy_ in ((-10, -17), (-2, -19), (6, -18), (13, -16), (-14, -12), (2, -13)):
            b += circle(cx_, cy_, 5.5, f, d, 0.8)
        b += circle(-20, -24, 4, f, d, 0.8) + line(-15, -17, -19, -22, d, 1.5)
        b += circle(19, -27, 6.5, f, d, 1.0) + ellipse(26, -25, 4.5, 3, f, d, 0.9)
        b += ellipse(16, -23, 3.2, 5.5, f, d, 0.8)
        for k in (-11, -6, 8, 13):
            b += circle(k, -2, 2.4, f, d, 0.7)
    else:
        b += ellipse(0, -16, 17, 7.5, f, d, 1.1)
        if kind == 'jindo':
            b += path('M-16,-18 C-26,-24 -24,-34 -15,-30 C-12,-28 -14,-24 -17,-23', 'none', d, 2.6)
            b += path('M-16,-18 C-26,-24 -24,-34 -15,-30', 'none', f, 1.2)
        else:
            b += path('M-16,-18 Q-22,-22 -21,-27', 'none', d, 2.2)
        b += circle(17, -26, 7, f, d, 1.1) + ellipse(24.5, -24, 5, 3.2, f, d, 1.0)
        if kind == 'jindo':
            b += poly([(12, -31), (13, -40), (18, -32)], f, d, 1.0)
        else:
            b += ellipse(13, -27, 2.6, 5, mix(f, d, 0.3), d, 0.8, 15)
    b += circle(19, -28, 1.1, INK, 'none', 0) + circle(29, -24.5, 1.3, INK, 'none', 0)
    return group(b, x, y, s)


def _verdict(x, y, ok, text):
    c = OK_C if ok else NO_C
    mark = '○' if ok else '×'
    return circle(x, y - 4, 7.5, '#fff', c, 1.4) + T(x, y, mark, 10, c, weight=700) + T(x + 12, y, text, 9.5, c, 'start', 700)


def fig_species():
    b = ''
    for k, (title, ok) in enumerate((('(가) 말과 당나귀', False), ('(나) 진돗개와 푸들', True))):
        x0 = k * 330
        b += rect(x0, 0, 320, 142, PANEL, '#dfe4ec', 8, 1)
        b += T(x0 + 12, 18, title, 11, PURPLE, 'start', 700)
        gy = 86
        if k == 0:
            b += _equine(x0 + 44, gy, 0.82, HORSE, 5) + _equine(x0 + 146, gy, 0.82, DONKEY, 12, mane=False)
            b += _equine(x0 + 266, gy, 0.82, MULE, 10)
            names = (('말', 44), ('당나귀', 146), ('노새', 266))
        else:
            b += _dog(x0 + 44, gy, 1.1, 'jindo') + _dog(x0 + 136, gy, 1.1, 'poodle') + _dog(x0 + 262, gy, 0.9, 'pup')
            names = (('진돗개', 44), ('푸들', 136), ('새끼', 262))
        b += T(x0 + 98, 56, '×', 16, INK, weight=700)
        b += arrow(x0 + 194, 58, x0 + 226, 58, MUTED, 1.8, 7)
        for nm, nx in names:
            b += T(x0 + nx, gy + 15, nm, 10, INK, weight=700)
        if k == 0:
            b += _verdict(x0 + 22, 128, False, '노새는 생식 능력이 없다 → 말과 당나귀는 다른 종')
        else:
            b += _verdict(x0 + 22, 128, True, '새끼는 자라서 자손을 낳는다 → 같은 종')
    return svg(650, 144, b)


# ── 그림 3: 학명의 구성 ───────────────────────────────────
def _ginkgo_leaf(x, y, s=1.0):
    """은행잎(부채꼴). (x, y) = 잎자루 끝"""
    b = line(0, 0, 0, -12, '#7a8f3a', 1.6)
    b += path('M0,-12 L-15,-30 Q0,-40 15,-30 Z', '#f2d36b', '#a8841a', 1.1)
    b += path('M0,-31 L0,-36', 'none', '#a8841a', 1.0)
    for a in (-30, -15, 15, 30):
        r = math.radians(a - 90)
        b += line(0, -13, 14 * math.cos(r), -13 + 14 * math.sin(r), '#c9a336', 0.6)
    return group(b, x, y, s)


def fig_sciname():
    b = ''
    # 왼쪽: 나라마다 다른 이름
    names = [('은행나무', '한국어'), ('ginkgo', '영어'), ('イチョウ', '일본어'), ('银杏', '중국어')]
    for i, (nm, lang) in enumerate(names):
        y = 18 + i * 26
        b += rect(0, y - 13, 96, 21, '#fff', '#c9d3e3', 10, 1) + T(48, y + 2, nm, 10, INK, weight=700)
        b += T(102, y + 1, lang, 8, MUTED, 'start')
        b += line(132, y - 3, 160, 52, '#b8c3d6', 1.2)
    b += _ginkgo_leaf(176, 70, 1.0)
    b += arrow(196, 52, 222, 52, PURPLE, 1.8, 7)
    # 오른쪽: 학명
    x0 = 232
    b += rect(x0, 18, 418, 84, '#fff', PURPLE, 8, 1.4)
    b += T(x0 + 12, 12, '학명(세계 어디서나 같은 이름)', 9, PURPLE, 'start', 700)
    parts = [('Ginkgo', 58, '속명', '첫 글자는 대문자'), ('biloba', 118, '종소명', '소문자'), ('L.', 46, '명명자', '생략할 수 있다')]
    xs = x0 + 28
    for word, w, lab, sub in parts:
        style = 'italic' if word != 'L.' else 'normal'
        b += (f'<text x="{xs + w / 2:.1f}" y="48" font-size="22" text-anchor="middle" fill="{INK}" '
              f'font-family="Liberation Serif, DejaVu Serif, serif" font-style="{style}">{word}</text>')
        b += path(f'M{xs + 3},{56} L{xs + 3},{61} L{xs + w - 3},{61} L{xs + w - 3},{56}', 'none', PURPLE, 1.2)
        b += T(xs + w / 2, 75, lab, 9.5, PURPLE, weight=700) + T(xs + w / 2, 91, sub, 8.5, MUTED)
        xs += w + 26
    b += T(x0 + 360, 40, '종명 =', 9, INK, 'start', 700) + T(x0 + 360, 53, '속명 + 종소명', 9, INK, 'start', 700)
    b += T(x0 + 360, 66, '(기울여 쓴다)', 8.5, MUTED, 'start')
    return svg(650, 104, b)


# ── 그림 4: 계통수 읽기 (사람과 유인원) ──────────────────────
def _tree(x_root, x_tip, ys, nodes, names, color=INK, w=1.8, num=True, label_x=None, size=10):
    """직각 계통수. ys = 가지 끝 y 목록(위→아래), nodes = [(분기 x, (i, j) 묶을 가지 범위(포함), 번호)] 안쪽부터.
    반환: (svg 조각, {번호: (x, y)})"""
    b = ''
    # 각 구간의 현재 x, y
    seg = {i: (x_tip, y) for i, y in enumerate(ys)}
    groups = {i: [i] for i in range(len(ys))}
    pos = {}
    for nx, (i, j), n in nodes:
        members = [k for k in range(i, j + 1)]
        heads = sorted({min(groups[k]) for k in members})
        y_top, y_bot = 1e9, -1e9
        for h in heads:
            hx, hy = seg[h]
            b += line(nx, hy, hx, hy, color, w)
            y_top, y_bot = min(y_top, hy), max(y_bot, hy)
        b += line(nx, y_top, nx, y_bot, color, w)
        ny = (y_top + y_bot) / 2
        merged = sorted(set(sum((groups[h] for h in heads), [])))
        for k in merged:
            groups[k] = merged
        seg[merged[0]] = (nx, ny)
        pos[n] = (nx, ny)
    hx, hy = seg[0]
    b += line(x_root, hy, hx, hy, color, w)
    pos['root'] = (x_root, hy)
    lx = label_x if label_x is not None else x_tip + 6
    for i, (y, nm) in enumerate(zip(ys, names)):
        if nm:
            b += T(lx, y + 3.5, nm, size, INK, 'start', 700)
    if num:
        for n, (nx, ny) in pos.items():
            if n != 'root':
                b += _num(nx, ny, n)
    return b, pos


def fig_tree_read():
    b = rect(0, 0, 400, 196, PANEL, '#dfe4ec', 8, 1)
    b += T(12, 18, '(가) 사람과 유인원의 계통수', 11, PURPLE, 'start', 700)
    ys = [44, 78, 112, 146]
    t, pos = _tree(30, 250, ys, [(196, (0, 1), 1), (142, (0, 2), 2), (88, (0, 3), 3)],
                   ['사람', '침팬지', '고릴라', '오랑우탄'])
    b += t
    # 이름표
    b += T(256, 28, '가지 끝: 현재의 종', 8.5, MUTED, 'start')
    b += T(196, 96, '분기점', 9, NODE, weight=700) + T(196, 107, '= 공통 조상', 8.5, NODE)
    b += T(34, 108, '뿌리', 9, MUTED, 'start')
    b += arrow(30, 176, 250, 176, MUTED, 1.4, 7) + T(30, 190, '과거', 8.5, MUTED, 'start') + T(250, 190, '현재', 8.5, MUTED, 'end')
    b += T(330, 70, '사람과 침팬지:', 8.5, INK, 'start', 700) + T(330, 82, '①에서 갈라짐', 8.5, INK, 'start')
    b += T(330, 104, '사람과 고릴라:', 8.5, INK, 'start', 700) + T(330, 116, '②에서 갈라짐', 8.5, INK, 'start')
    b += T(330, 140, '→ 사람은 고릴라', 8.5, NODE, 'start', 700) + T(330, 152, '보다 침팬지와', 8.5, NODE, 'start', 700)
    b += T(330, 164, '가깝다', 8.5, NODE, 'start', 700)
    # (나) 가지를 돌린 계통수
    x0 = 410
    b += rect(x0, 0, 240, 196, PANEL, '#dfe4ec', 8, 1)
    b += T(x0 + 12, 18, '(나) 가지를 돌려 그린 같은 계통수', 10, PURPLE, 'start', 700)
    t2, _ = _tree(x0 + 22, x0 + 160, ys, [(x0 + 124, (1, 2), 1), (x0 + 88, (0, 2), 2), (x0 + 52, (0, 3), 3)],
                  ['고릴라', '침팬지', '사람', '오랑우탄'])
    b += t2
    b += T(x0 + 120, 172, '가지 끝의 순서는 달라도', 8.5, MUTED) + T(x0 + 120, 184, '유연관계는 (가)와 같다.', 8.5, MUTED)
    return svg(650, 198, b)


# ── 그림 5: 공통 형질로 계통수 만들기 ─────────────────────────
def _shark(x, y, s=1.0):
    """상어(오른쪽을 봄)"""
    c, d = '#a9b6c4', '#4e5d6c'
    b = path('M-22,0 Q-8,-9 12,-5 Q20,-3 24,1 Q18,6 4,6 Q-10,6 -22,0Z', c, d, 1.1)
    b += poly([(-4, -7), (2, -16), (6, -6)], c, d, 1.0)
    b += poly([(-21, 0), (-30, -9), (-27, 1), (-30, 8)], c, d, 1.0)
    b += poly([(4, 5), (0, 11), (9, 5)], c, d, 0.9)
    b += circle(15, -1.5, 1.2, INK, 'none', 0)
    for k in range(3):
        b += line(9 - k * 2.4, -3, 9 - k * 2.4, 3, d, 0.6)
    return group(b, x, y, s)


def _lizard(x, y, s=1.0):
    """도마뱀(위에서 본 모습, 오른쪽을 봄)"""
    c, d = '#a7c37a', '#557a2f'
    b = path('M-30,2 Q-18,-2 -8,-1', 'none', d, 3.4) + path('M-30,2 Q-18,-2 -8,-1', 'none', c, 1.8)
    b += ellipse(2, 0, 12, 5, c, d, 1.1) + ellipse(17, -0.5, 6, 4, c, d, 1.1)
    for lx, a in ((-4, 1), (8, 1)):
        b += path(f'M{lx},-4 L{lx + 3 * a},-10 L{lx + 6 * a},-11', 'none', d, 1.4)
        b += path(f'M{lx},4 L{lx + 3 * a},10 L{lx + 6 * a},11', 'none', d, 1.4)
    b += circle(19, -2.5, 0.9, INK, 'none', 0)
    return group(b, x, y, s)


ANIMALS5 = ['상어', '연어', '개구리', '도마뱀', '쥐']
TRAITS5 = ['척추', '단단한 뼈', '네 다리', '양막', '털']
HAS5 = [[1, 0, 0, 0, 0], [1, 1, 0, 0, 0], [1, 1, 1, 0, 0], [1, 1, 1, 1, 0], [1, 1, 1, 1, 1]]
CIRC = '①②③④⑤⑥⑦⑧'


def _tick(x, y, n, c=TICK):
    """새 형질이 생긴 가지 표시: 짧은 세로 막대 + 원 번호"""
    return line(x, y - 6, x, y + 6, c, 2.6) + circle(x, y - 13, 6.2, '#fff', c, 1.2) + T(x, y - 9.8, str(n), 8, c, weight=700)


def fig_cladogram():
    b = rect(0, 0, 300, 196, PANEL, '#dfe4ec', 8, 1)
    b += T(12, 18, '(가) 동물이 가진 형질', 11, PURPLE, 'start', 700)
    x0, cw, y0, rh = 14, 54, 30, 25
    nw = 58
    b += rect(x0, y0, nw + cw * 5 - 46, 32, '#e8edf5', 'none', 0, 0)
    xs = [x0 + nw + i * (cw - 9.2) for i in range(5)]
    for i, tr in enumerate(TRAITS5):
        cx = xs[i] + (cw - 9.2) / 2
        b += T(cx, y0 + 13, CIRC[i], 9, TICK, weight=700) + T(cx, y0 + 26, tr, 8.5, INK, weight=700)
    for r, (an, row) in enumerate(zip(ANIMALS5, HAS5)):
        y = y0 + 32 + r * rh
        if r % 2:
            b += rect(x0, y, nw + cw * 5 - 46, rh, '#ffffff', 'none', 0, 0)
        b += T(x0 + nw / 2, y + 16.5, an, 9.5, INK, weight=700)
        for i, v in enumerate(row):
            cx = xs[i] + (cw - 9.2) / 2
            b += T(cx, y + 17, '○' if v else '×', 11, OK_C if v else MUTED, weight=700)
    b += line(x0, y0 + 32, x0 + nw + cw * 5 - 46, y0 + 32, '#9aa7bb', 1)
    # (나) 계통수
    X = 310
    b += rect(X, 0, 340, 196, PANEL, '#dfe4ec', 8, 1)
    b += T(X + 12, 18, '(나) 공통 형질로 묶은 계통수', 11, PURPLE, 'start', 700)
    ys = [40, 72, 104, 136, 168]
    t, pos = _tree(X + 16, X + 236, ys, [(X + 176, (3, 4), 4), (X + 136, (2, 4), 3), (X + 96, (1, 4), 2), (X + 56, (0, 4), 1)],
                   ANIMALS5, num=False, label_x=X + 278, size=9.5)
    b += t
    rx, ry = pos['root']
    b += _tick(X + 34, ry, 1)
    b += _tick((pos[1][0] + pos[2][0]) / 2, pos[2][1], 2)
    b += _tick((pos[2][0] + pos[3][0]) / 2, pos[3][1], 3)
    b += _tick((pos[3][0] + pos[4][0]) / 2, pos[4][1], 4)
    b += _tick(X + 210, ys[4], 5)
    icons = [_shark(X + 258, ys[0], 0.62), _fish(X + 258, ys[1], 0.75, '#f2a07a', '#b0603a'),
             _frog(X + 258, ys[2] + 3, 0.5), _lizard(X + 258, ys[3], 0.62), _mouse(X + 256, ys[4] + 6, 0.6)]
    b += ''.join(icons)
    return svg(650, 198, b)


# ── 그림 6: 5계 → 3역 6계 ─────────────────────────────────
def fig_systems():
    b = T(0, 12, '5계 분류 체계 (휘태커, 1969)', 10, INK, 'start', 700)
    b += T(650, 12, '기준: 핵막의 유무, 세포 수, 양분을 얻는 방법', 8.5, MUTED, 'end')
    b += T(0, 150, '3역 6계 분류 체계 (우즈, 1990)', 10, INK, 'start', 700)
    b += T(650, 150, '기준: 리보솜 RNA의 염기 서열 등', 8.5, MUTED, 'end')
    # 아래 줄: 역 상자와 계
    doms = [('bac', '세균역', 4, 100, [('진정세균계', 52)]), ('arc', '고균역', 110, 92, [('고균계', 156)]),
            ('euk', '진핵생물역', 212, 438, [('원생생물계', 268), ('식물계', 372), ('균계', 476), ('동물계', 580)])]
    for key, nm, x, w, ks in doms:
        f, d = DOM[key]
        b += rect(x, 76, w, 58, f, d, 7, 1.3) + T(x + w / 2, 90, nm, 10, d, weight=700)
        for kn, cx in ks:
            kw = 92 if len(kn) > 3 else 80
            b += rect(cx - kw / 2, 98, kw, 26, '#fff', d, 13, 1.1) + T(cx, 115, kn, 9.5, INK, weight=700)
    # 위 줄: 5계
    five = [('원핵생물계', 104, 120), ('원생생물계', 268, 92), ('식물계', 372, 80), ('균계', 476, 80), ('동물계', 580, 80)]
    for nm, cx, w in five:
        b += rect(cx - w / 2, 22, w, 26, '#f1f3f6', '#8a94a6', 13, 1.1) + T(cx, 39, nm, 9.5, INK, weight=700)
    for nm, cx, w in five[1:]:
        b += arrow(cx, 50, cx, 96, '#9aa3b0', 1.4, 6)
    b += arrow(88, 50, 56, 74, DOM['bac'][1], 1.6, 6) + arrow(120, 50, 152, 74, DOM['arc'][1], 1.6, 6)
    b += T(166, 64, '원핵생물을 두 역으로 나눔', 8.5, MUTED, 'start')
    return svg(650, 156, b)


# ── 그림 7: 3역의 계통수와 세포 ───────────────────────────
PEP = '#2f6db0'


def _dna_loop(cx, cy, rx, ry, histone=0):
    b = ellipse(cx, cy, rx, ry, 'none', '#7a4fb0', 1.4)
    for k in range(histone):
        a = 2 * math.pi * k / histone + 0.4
        b += circle(cx + rx * math.cos(a), cy + ry * math.sin(a), 2.2, '#f4cf55', '#a8841a', 0.7)
    return b


def _cell_bac(x, y):
    b = rect(x - 44, y - 17, 88, 34, '#eaf3fd', PEP, 17, 3.2)
    b += rect(x - 40, y - 13, 80, 26, CYTO, MEMB, 13, 1)
    b += _dna_loop(x - 4, y, 16, 7)
    for px, py in ((22, -6), (26, 4), (-28, 5), (-26, -5), (14, 8)):
        b += circle(x + px, y + py, 1.3, RIBO, 'none', 0)
    return b


def _cell_arc(x, y):
    b = rect(x - 44, y - 17, 88, 34, '#fdf1e1', DOM['arc'][1], 17, 2.2, extra='stroke-dasharray="5 2"')
    b += rect(x - 40, y - 13, 80, 26, CYTO, MEMB, 13, 1)
    b += _dna_loop(x - 4, y, 16, 7, histone=5)
    for px, py in ((24, -5), (26, 5), (-28, 4)):
        b += circle(x + px, y + py, 1.3, RIBO, 'none', 0)
    return b


def _cell_euk(x, y):
    b = ellipse(x, y, 50, 24, CYTO, MEMB, 1.4)
    b += ellipse(x - 12, y, 17, 13, NUC[0], NUC[1], 2.4) + ellipse(x - 12, y, 15, 11, NUC[0], '#fff', 0.8)
    b += path(f'M{x - 22},{y - 3} Q{x - 16},{y - 8} {x - 10},{y - 2} T{x - 2},{y + 1}', 'none', '#7a4fb0', 1.4)
    for k in range(4):
        b += circle(x - 20 + k * 5.5, y - 4 + (k % 2) * 3.5, 1.9, '#f4cf55', '#a8841a', 0.6)
    b += mito(x + 26, y - 6, 20, 9, -15)
    b += circle(x + 28, y + 11, 1.3, RIBO, 'none', 0) + circle(x + 16, y + 14, 1.3, RIBO, 'none', 0)
    return b


def fig_domains():
    b = ''
    ys = [34, 96, 158]
    t, pos = _tree(10, 132, ys, [(78, (1, 2), 2), (40, (0, 2), 1)], ['', '', ''], color=INK, num=False)
    b += t
    b += T(10, pos['root'][1] - 8, '공통 조상', 8.5, MUTED, 'start')
    b += _cell_bac(186, ys[0]) + _cell_arc(186, ys[1]) + _cell_euk(186, ys[2])
    info = [('bac', '세균역', '대장균, 젖산균, 남세균 등', '세포벽에 펩티도글리칸이 있다.'),
            ('arc', '고균역', '메테인 생성균, 극호염균, 극호열균 등', '극한 환경에 사는 것이 많다.'),
            ('euk', '진핵생물역', '원생생물계, 식물계, 균계, 동물계', '핵막으로 싸인 핵이 있다.')]
    for (key, nm, ex, ft), y in zip(info, ys):
        d = DOM[key][1]
        b += T(250, y - 6, nm, 11, d, 'start', 700) + T(318, y - 6, ex, 9, INK, 'start')
        b += T(250, y + 10, ft, 9, MUTED, 'start')
    # 범례
    lx, ly = 470, 186
    b += rect(250, 178, 14, 9, '#eaf3fd', PEP, 3, 2.4) + T(268, 186, '펩티도글리칸 세포벽', 8.5, INK, 'start')
    b += circle(372, 182, 2.4, '#f4cf55', '#a8841a', 0.7) + T(378, 186, '히스톤 단백질', 8.5, INK, 'start')
    b += ellipse(lx, ly - 4, 7, 4, 'none', '#7a4fb0', 1.3) + T(lx + 10, ly, 'DNA', 8.5, INK, 'start')
    b += T(10, 198, '고균역은 세균역보다 진핵생물역과 더 최근에 갈라졌다.', 8.5, NODE, 'start', 700)
    return svg(650, 202, b)


# ── 그림 8: 진핵생물역의 네 계 ────────────────────────────
def _moss(x, y, s=1.0):
    """이끼 한 무더기. (x, y) = 땅"""
    c, d = KING['pla']
    b = ''
    for k, dx in enumerate((-10, -5, 0, 5, 10)):
        h = 10 + (k % 2) * 4
        b += line(dx, 0, dx + (k - 2) * 0.8, -h, d, 1.4)
        for j in range(3):
            yy = -h * (0.35 + j * 0.25)
            b += line(dx, yy, dx - 3, yy - 2.5, d, 1) + line(dx, yy, dx + 3, yy - 2.5, d, 1)
    b += line(-14, 0, 14, 0, '#8a6a3a', 1.6)
    return group(b, x, y, s)


def _fern(x, y, s=1.0):
    """고사리 잎 하나. (x, y) = 밑동"""
    c, d = '#8cc96f', '#3f7a33'
    b = path('M0,0 Q2,-22 -2,-44 Q-6,-50 -10,-48', 'none', d, 1.6)
    for k in range(8):
        t = k / 8
        px, py = 2 * (1 - t) * t * 2 + (-2) * t * t, -44 * t - 3
        L = 13 * (1 - t * 0.75)
        b += ellipse(px - L / 2 - 1, py, L / 2, 2.6, c, d, 0.6, -18)
        b += ellipse(px + L / 2 + 1, py, L / 2, 2.6, c, d, 0.6, 18)
    return group(b, x, y, s)


def _mold(x, y, s=1.0):
    """푸른곰팡이: 균사 + 끝이 붓 모양인 포자 사슬. (x, y) = 밑"""
    d = '#3f6f8a'
    b = path('M-16,0 Q-6,-3 4,0 T18,-1', 'none', '#9aa3b0', 1.3)
    for bx, h in ((-8, 22), (4, 28), (14, 19)):
        b += line(bx, 0, bx, -h, '#9aa3b0', 1.2)
        for a in (-35, 0, 35):
            r = math.radians(a - 90)
            for j in range(3):
                b += circle(bx + (4 + j * 3) * math.cos(r), -h + (4 + j * 3) * math.sin(r), 1.6, '#7fb2c9', d, 0.5)
    return group(b, x, y, s)


def _yeast2(x, y, s=1.0):
    c, d = '#f3e2b8', '#a8841a'
    b = ellipse(-4, 0, 10, 8, c, d, 1.1) + ellipse(9, -6, 5, 4, c, d, 1.0, -30)
    b += ellipse(-6, 0, 3.4, 2.8, NUC[0], NUC[1], 0.8)
    b += ellipse(4, 12, 7, 5.5, c, d, 1.0, 15)
    return group(b, x, y, s)


def _jelly(x, y, s=1.0):
    """해파리. (x, y) = 갓 가운데"""
    c, d = '#e7d4f5', '#8a5fb0'
    b = path('M-14,0 C-14,-16 14,-16 14,0 Q7,3 0,1 Q-7,3 -14,0Z', c, d, 1.2)
    for k, dx in enumerate((-9, -4, 1, 6, 10)):
        b += path(f'M{dx},1 q{3 if k % 2 else -3},6 0,12 t0,10', 'none', d, 1.0)
    return group(b, x, y, s)


def fig_kingdoms():
    b = ''
    panels = [('pro', '원생생물계', '대부분 단세포', [('아메바', 'am'), ('짚신벌레', 'pa'), ('미역', 'al')]),
              ('pla', '식물계', '광합성 · 셀룰로스 세포벽', [('이끼', 'mo'), ('고사리', 'fe'), ('소나무', 'pi')]),
              ('fun', '균계', '흡수 · 키틴 세포벽', [('버섯', 'mu'), ('푸른곰팡이', 'ml'), ('효모', 'ye')]),
              ('ani', '동물계', '섭취 · 세포벽 없음', [('해파리', 'je'), ('벌', 'be'), ('토끼', 'ra')])]
    for k, (key, nm, ft, orgs) in enumerate(panels):
        x0 = k * 164
        f, d = KING[key]
        b += rect(x0, 0, 158, 124, f, d, 8, 1.2)
        b += T(x0 + 79, 17, nm, 11, d, weight=700)
        for j, (on, ic) in enumerate(orgs):
            cx, gy = x0 + 28 + j * 51, 72
            if ic == 'am':
                b += _amoeba(cx, gy - 14, 12, seed=3)
            elif ic == 'pa':
                b += _paramecium(cx, gy - 14, 0.42, -20)
            elif ic == 'al':
                b += _alga(cx, gy, '#8a7a3a', 34, 3, 1)
            elif ic == 'mo':
                b += _moss(cx, gy, 1.1)
            elif ic == 'fe':
                b += _fern(cx, gy, 0.8)
            elif ic == 'pi':
                b += _pine(cx, gy, 46, ('#8cc96f', '#3f7a33'))
            elif ic == 'mu':
                b += _mushroom(cx, gy, 1.1)
            elif ic == 'ml':
                b += _mold(cx, gy, 1.1)
            elif ic == 'ye':
                b += _yeast2(cx, gy - 16, 1.0)
            elif ic == 'je':
                b += _jelly(cx, gy - 24, 1.1)
            elif ic == 'be':
                b += _bee(cx, gy - 14, 1.4)
            elif ic == 'ra':
                b += _rabbit(cx, gy, 0.7)
            b += T(cx, gy + 16, on, 9, INK, weight=700)
        b += line(x0 + 10, 96, x0 + 148, 96, mix(f, d, 0.4), 0.8)
        b += T(x0 + 79, 113, ft, 9, d, weight=700)
    return svg(650, 126, b)


# ── 탐구: 분류 열쇠 ───────────────────────────────────────
def _kbox(x, y, w, h, text, fill='#fff', stroke=MUTED, color=INK, size=9, weight=400):
    lines = text.split('|')
    b = rect(x, y, w, h, fill, stroke, 6, 1.2)
    for i, s in enumerate(lines):
        b += T(x + w / 2, y + h / 2 + 3.5 + (i - (len(lines) - 1) / 2) * 12, s, size, color, weight=weight)
    return b


def _yn(x, y, s, c):
    return T(x, y, s, 8.5, c, weight=700, halo=True)


def fig_key():
    b = ''
    Q = ('#f5f7fa', '#6b7a90')
    y1, y2, y3, yr = 54, 2, 106, 160        # ①, ②, ③~⑤, 결과 줄
    b += _kbox(0, y1, 92, 40, '① 핵막이|있는가?', Q[0], Q[1], INK, 9, 700)
    b += _kbox(140, y2, 120, 40, '② 세포벽에|펩티도글리칸이 있는가?', Q[0], Q[1], INK, 9, 700)
    b += _kbox(140, y3, 120, 40, '③ 세포벽에 키틴이 있고|양분을 흡수하는가?', Q[0], Q[1], INK, 9, 700)
    b += _kbox(300, y3, 130, 40, '④ 셀룰로스 세포벽이 있는|다세포이고 광합성을 하는가?', Q[0], Q[1], INK, 9, 700)
    b += _kbox(470, y3, 124, 40, '⑤ 세포벽이 없는 다세포|생물이고 먹이를 먹는가?', Q[0], Q[1], INK, 9, 700)
    res = [(300, y2 - 2, '세균역', DOM['bac']), (300, y2 + 24, '고균역', DOM['arc']), (156, yr, '균계', KING['fun']),
           (316, yr, '식물계', KING['pla']), (470, yr, '동물계', KING['ani']), (560, yr, '원생생물계', KING['pro'])]
    for x, y, nm, (f, d) in res:
        w = 84 if len(nm) > 3 else 76
        b += _kbox(x, y, w, 22, nm, f, d, d, 10, 700)
    b += arrow(92, y1 + 12, 140, y2 + 22, MUTED, 1.4, 6) + _yn(108, y1 - 12, '아니요', NO_C)
    b += arrow(92, y1 + 28, 140, y3 + 18, MUTED, 1.4, 6) + _yn(110, y3 + 4, '예', OK_C)
    b += arrow(260, y2 + 12, 300, y2 + 9, MUTED, 1.4, 6) + _yn(280, y2 + 6, '예', OK_C)
    b += arrow(260, y2 + 28, 300, y2 + 35, MUTED, 1.4, 6) + _yn(280, y2 + 46, '아니요', NO_C)
    b += arrow(200, y3 + 40, 196, yr, MUTED, 1.4, 6) + _yn(212, yr - 3, '예', OK_C)
    b += arrow(260, y3 + 20, 300, y3 + 20, MUTED, 1.4, 6) + _yn(280, y3 + 14, '아니요', NO_C)
    b += arrow(354, y3 + 40, 354, yr, MUTED, 1.4, 6) + _yn(366, yr - 3, '예', OK_C)
    b += arrow(430, y3 + 20, 470, y3 + 20, MUTED, 1.4, 6) + _yn(450, y3 + 14, '아니요', NO_C)
    b += arrow(508, y3 + 40, 508, yr, MUTED, 1.4, 6) + _yn(520, yr - 3, '예', OK_C)
    b += arrow(570, y3 + 40, 594, yr, MUTED, 1.4, 6) + _yn(600, yr - 8, '아니요', NO_C)
    b += T(0, y3 + 6, '(진핵생물)', 8.5, MUTED, 'start')
    return svg(650, yr + 24, b)


# ── 예제·문제 그림 ─────────────────────────────────────────
def fig_ex_tree():
    """예제 5: 생물 A~E의 계통수와 분기점 번호"""
    b = ''
    ys = [16, 44, 72, 100, 128]
    t, _ = _tree(8, 170, ys, [(140, (3, 4), 4), (110, (2, 4), 3), (120, (0, 1), 2), (60, (0, 4), 1)],
                 ['A', 'B', 'C', 'D', 'E'], size=11)
    b += t
    b += arrow(8, 146, 170, 146, MUTED, 1.2, 6) + T(8, 158, '과거', 8, MUTED, 'start') + T(170, 158, '현재', 8, MUTED, 'end')
    return svg(196, 160, b)


def fig_q_tree():
    """마무리 문제: 생물 A~E의 계통수와 새 형질 ㉠~㉣"""
    b = ''
    ys = [16, 46, 76, 106, 136]
    t, pos = _tree(10, 200, ys, [(150, (1, 2), 'bc'), (100, (0, 2), 'abc'), (130, (3, 4), 'de'), (40, (0, 4), 'r')],
                   ['A', 'B', 'C', 'D', 'E'], num=False, size=11)
    b += t

    def tk(x, y, lab):
        return line(x, y - 6, x, y + 6, TICK, 2.6) + T(x, y - 9, lab, 10, TICK, weight=700)
    b += tk((pos['r'][0] + pos['abc'][0]) / 2, pos['abc'][1], '㉠')
    b += tk((pos['abc'][0] + pos['bc'][0]) / 2, pos['bc'][1], '㉡')
    b += tk((pos['r'][0] + pos['de'][0]) / 2, pos['de'][1], '㉢')
    b += tk(170, ys[4], '㉣')
    return svg(226, 150, b)
