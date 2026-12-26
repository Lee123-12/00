"""통합과학2 Ⅰ-1-03 자연선택과 진화: 그림.

세균은 보통 초록, 내성 빨강(evo.GERM). 유전자는 네모 카드로 나타낸다.
"""
import math

from bio import BASE
from draw import GRAY, INK, RED, T, arrow, circle, group, line, mix, path, poly, rect, smooth, svg
from evo import FINCH, FINCH_O, beetle, cactus, finch, germ, giraffe, insect, ladybird, moth, round_cell, seed, sickle_cell, tall_tree
from fossil import shrew
from geo import clip, grad
from icons import person

NAVY = '#24386b'
BROWN, GREENB = ('#b98250', '#6e4a25'), ('#94cf72', '#3f7a2a')


def _g(x, y, w, h, a, b):
    d, f = grad([(0, a), (1, b)])
    return d + rect(x, y, w, h, f, 'none', 0, 0)


def _next(x, y):
    return poly([(x + 2, y - 7), (x + 9, y), (x + 2, y + 7)], '#7f8da8')


# ── 첫머리: 무당벌레의 변이 ───────────────────────────────
def fig_open():
    b = _g(2, 2, 676, 118, '#f2f9ec', '#d3e9c2')
    for k, (x, y, r) in enumerate(((70, 74, -8), (206, 52, 6), (340, 78, -4), (474, 50, 8), (610, 74, -6))):
        b += group(path('M-72,0 C-44,-40 40,-42 74,0 C40,40 -44,40 -72,0Z', '#a9d68c', '#5c9a4c', 1.2) + path('M-72,0 H74 M-40,0 l16,-20 M-40,0 l16,20 M-6,0 l18,-24 M-6,0 l18,24 M30,0 l14,-16 M30,0 l14,16', 'none', '#7db866', 1.1), x, y, 1, r)
    for x, y, k, r in ((48, 66, 'red', -20), (98, 82, 'plain', 24), (186, 44, 'two', 12), (238, 62, 'many', -30), (318, 72, 'yellow', 20), (370, 84, 'four', -14), (450, 44, 'plain', -24), (502, 58, 'red', 30), (588, 66, 'four', 16), (640, 82, 'two', -26)):
        b += ladybird(x, y, 1.02, k, r)
    return svg(680, 122, clip(2, 2, 676, 118, b))


# ── 1절: 유전적 변이가 생기는 까닭 ────────────────────────
def _seq(x, y, s, mark=None):
    b = line(x - 5, y + 12.5, x + 25 * len(s) + 3, y + 12.5, '#aab3c2', 3)
    for k, c in enumerate(s):
        f, d = BASE[c]
        b += rect(x + 25 * k, y, 22, 25, f, RED if k == mark else d, 4, 2.4 if k == mark else 1) + T(x + 25 * k + 11, y + 17.4, c, 13, INK, weight=700)
    return b


CARD = {'a': '#e0524a', 'b': '#f0b43c', 'c': '#3f78c8', 'd': '#4fa763'}


def _cards(cx, y, two, s=1.0):
    return ''.join(rect(round(cx + (-15 + 16 * k) * s, 1), y, round(14 * s, 1), round(20 * s, 1), CARD[c], INK, 3, 1) for k, c in enumerate(two))


def fig_sources():
    b = rect(2, 2, 332, 190, '#fbfcfe', '#c9d2e3', 8, 1.2) + rect(346, 2, 332, 190, '#fbfcfe', '#c9d2e3', 8, 1.2)
    b += T(168, 24, '돌연변이: 유전자가 바뀐다', 13, NAVY, weight=700) + T(512, 24, '유성생식: 유전자가 새롭게 조합된다', 13, NAVY, weight=700)
    # 돌연변이
    b += _seq(20, 44, 'ATGCAT') + arrow(190, 56.5, 226, 56.5, GRAY, 2, 8) + beetle(258, 58, 1.15, GREENB) + T(300, 62, '초록색', 12, INK, weight=700)
    b += arrow(106, 78, 106, 112, RED, 2.6, 9) + T(118, 99, '유전자의 일부가 바뀜', 11.5, RED, 'start', 700)
    b += _seq(20, 120, 'ATGTAT', 3) + arrow(190, 132.5, 226, 132.5, GRAY, 2, 8) + beetle(258, 134, 1.15, BROWN) + T(300, 138, '갈색', 12, INK, weight=700)
    b += T(168, 178, '전에 없던 새로운 형질이 나타날 수 있다', 11.8, INK)
    # 유성생식
    for x, two, s in ((452, 'ab', '어머니'), (572, 'cd', '아버지')):
        b += person(x - 26, 76, 40, '#5b6578') + _cards(x + 8, 42, two, 1.2) + T(x + 8, 81, s, 11, INK)
    b += line(512, 70, 512, 96, GRAY, 1.4) + line(394, 96, 630, 96, GRAY, 1.4)
    for k, two in enumerate(('ac', 'ad', 'bc', 'bd')):
        x = 394 + 78.7 * k
        b += arrow(x, 96, x, 109, GRAY, 1.4, 6) + person(x - 14, 152, 36, mix('#5b6578', '#ffffff', 0.15)) + _cards(x + 14, 122, two, 1.1)
    b += T(512, 178, '자손마다 유전자의 조합이 다르다', 11.8, INK)
    return svg(680, 196, b)


# ── 2절: 자연선택의 과정(기린) ────────────────────────────
def fig_select():
    w, h, yg = 160, 126, 116
    high, low = [(-8, 26, 9), (4, 20, 10), (13, 30, 8), (-2, 38, 7)], [(-7, 66, 7), (6, 74, 7), (-4, 84, 6)]
    cap = (('과잉 생산과 변이', '목의 길이가 조금씩 다른', '기린이 많이 태어난다'), ('생존경쟁', '먹이가 부족하여', '서로 경쟁한다'),
           ('자연선택', '목이 긴 기린이 더 많이', '살아남아 자손을 남긴다'), ('유전과 진화', '여러 세대가 지나면', '목이 긴 기린이 많아진다'))
    gs = (((17, 16, 0), (44, 46, 0), (74, 28, 0), (102, 12, 0)), ((22, 14, 0), (54, 40, 0), (88, 24, 0)), ((22, 14, 1), (56, 40, 0), (90, 24, 1)), ((20, 40, 0), (52, 45, 0), (86, 37, 0)))
    out = ''
    for k in range(4):
        x = 4 + 171 * k
        b = _g(0, 0, w, h, '#d9ecf7', '#fbfdf6') + path(f'M0,{yg - 6} C40,{yg - 10} 110,{yg - 4} {w},{yg - 8} V{h} H0Z', '#dcd9a4', '#b9b273', 1)
        b += tall_tree(141, yg, 30, high + (low if k == 0 else []))
        if k:
            b += ''.join(line(141 + dx, y, 141 + dx + 7, y - 3, '#6f5236', 1.1) for dx, y in ((2, 70), (-9, 80)))
        for gx, neck, faded in gs[k]:
            b += giraffe(gx, yg, neck, 0.92 if k else 0.78, bool(faded))
        out += clip(x, 2, w, h, group(b, x, 2)) + (_next(x + w, 64) if k < 3 else '')
        out += circle(x + 12, h + 17, 8, NAVY, 'none', 0) + T(x + 12, h + 21.2, k + 1, 11, '#ffffff', weight=700) + T(x + 26, h + 21.6, cap[k][0], 12.2, NAVY, 'start', 700)
        out += T(x + 6, h + 40, cap[k][1], 11.5, INK, 'start') + T(x + 6, h + 56, cap[k][2], 11.5, INK, 'start')
    return svg(680, h + 62, out)


# ── 2절: 환경에 따라 달라지는 유리한 형질(나방) ───────────
def _bark(w, h, dark):
    f, ln = ('#57504a', '#3e3833') if dark else ('#d6ccb4', '#b3a688')
    b = rect(0, 0, w, h, f, 'none', 0, 0)
    for k in range(9):
        x = 14 + 38 * k
        b += path(f'M{x},0 C{x + 8},{h * .3:.0f} {x - 8},{h * .6:.0f} {x + 4},{h}', 'none', ln, 1.6)
    if not dark:
        for x, y, r in ((30, 26, 12), (74, 96, 15), (120, 30, 10), (176, 104, 13), (220, 28, 14), (300, 34, 12), (284, 102, 11), (150, 62, 9)):
            b += smooth([(x + r, y), (x + r * .4, y + r * .7), (x - r * .5, y + r * .8), (x - r, y - r * .1), (x - r * .3, y - r * .8), (x + r * .6, y - r * .7)], '#f0eddf', '#cfc8ae', 0.8)
    return b


def _hunter(x, y, s=1.0):
    """나방을 잡으려는 새"""
    b = path('M-30,-4 C-18,-14 0,-14 12,-8 C16,-12 24,-12 27,-7 L38,-3 L27,0 C22,8 4,12 -10,6 L-34,10Z', '#8d6b4a', '#4b3521', 1.1)
    return group(b + path('M-14,-8 C-20,-26 -8,-34 6,-36 C4,-24 4,-16 2,-10Z', '#a98660', '#4b3521', 1.1) + circle(22, -7, 1.6, '#ffffff', INK, 0.8), x, y, s)


def fig_moth():
    w, h, out = 332, 116, ''
    text = ('밝은 나무껍질: 어두운 나방이 눈에 잘 띈다', '검게 그을린 나무껍질: 밝은 나방이 눈에 잘 띈다')
    for k in (0, 1):
        x, sooty = 2 + 344 * k, k == 1
        b = _bark(w, h, sooty) + moth(64, 60, 1.0, sooty, 12) + moth(122, 84, 0.95, sooty, -20) + moth(222, 62, 1.0, not sooty, -10)
        b += f'<g transform="translate(290 40) scale(-1 1)">{_hunter(0, 0, 0.9)}</g>'
        out += clip(x, 2, w, h, group(b, x, 2)) + T(x + w / 2, h + 20, text[k], 12, INK, weight=700)
        out += rect(x, h + 30, w, 36, '#f3f5f9', '#d3d9e4', 6, 1) + T(x + 10, h + 52, '여러 세대 뒤', 11, INK, 'start', 700)
        out += ''.join(moth(x + 98 + 31 * j, h + 48, 0.52, sooty if j < 7 else not sooty) for j in range(8))
    return svg(680, h + 70, out)


# ── 2절: 항생제 내성 세균 ─────────────────────────────────
SPOT = [(24, 24), (60, 18), (98, 26), (134, 20), (30, 52), (70, 48), (108, 56), (140, 50), (22, 82), (58, 86), (96, 84), (134, 88)]


def _germs(kinds):
    """kinds의 글자: N 보통 세균, R 내성 세균, x 죽은 세균, . 빈자리"""
    return ''.join(germ(x, y, 0.92, '내성' if c == 'R' else '보통', (37 * k) % 180, c == 'x') for k, ((x, y), c) in enumerate(zip(SPOT, kinds)) if c != '.')


def _four(scenes, cap, h=108):
    out, w = '', 160
    for k, body in enumerate(scenes):
        x = 4 + 171 * k
        out += clip(x, 2, w, h, group(body, x, 2)) + (_next(x + w, 56) if k < 3 else '')
        out += circle(x + 12, h + 16, 8, NAVY, 'none', 0) + T(x + 12, h + 20.2, k + 1, 11, '#ffffff', weight=700)
        out += T(x + 26, h + 20.5, cap[k][0], 11.5, INK, 'start', 700) + T(x + 26, h + 36.5, cap[k][1], 11.5, INK, 'start', 700)
    return svg(680, h + 42, out)


def fig_antibiotic():
    bg = rect(0, 0, 160, 108, '#fbf6e4', 'none', 0, 0)
    drug = rect(0, 0, 160, 108, '#e6eefb', 'none', 0, 0) + ''.join(circle(x, y, 2.2, '#5b8fd6', 'none', 0) for x, y in ((12, 38), (46, 34), (84, 36), (120, 38), (150, 34), (12, 66), (48, 68), (88, 70), (122, 72), (152, 70), (40, 100), (76, 98), (114, 102), (150, 102)))
    return _four((bg + _germs('NNNNNRNNNNNN'), drug + _germs('xxNxxRxxxxxx'), drug + _germs('.RN.RRR..R..'), drug + _germs('RRNRRRRRRRRR')),
                 (('내성 세균이', '조금 섞여 있다'), ('항생제를 쓰면 보통', '세균이 많이 죽는다'), ('살아남은 내성 세균이', '수를 늘린다'), ('내성 세균이 많은', '집단이 된다')))


# ── 2절: 낫모양 적혈구와 말라리아 ─────────────────────────
def fig_sickle():
    b = rect(2, 2, 268, 136, '#fdf4f2', '#e3b9b3', 8, 1.2)
    b += ''.join(round_cell(x, y, 1.05) for x, y in ((40, 40), (76, 60), (108, 36))) + ''.join(sickle_cell(x, y, 1.05, r) for x, y, r in ((176, 42, -20), (212, 62, 30), (238, 34, 100)))
    b += line(140, 16, 140, 92, '#e3b9b3', 1.2, '4 3') + T(72, 104, '보통 적혈구', 12, INK, weight=700) + T(204, 104, '낫모양 적혈구', 12, INK, weight=700)
    b += T(136, 126, '낫모양 적혈구는 산소를 잘 나르지 못한다', 11.3, INK)
    for k, (t, who) in enumerate((('말라리아가 드문 지역', ()), ('말라리아가 많은 지역', (2, 5, 8)))):
        y = 2 + 70 * k
        b += rect(286, y, 392, 66, '#fbfcfe', '#c9d2e3', 8, 1.2) + T(298, y + 38, t, 12, INK, 'start', 700)
        b += ''.join(person(442 + 24 * j, y + 56, 40, RED if j in who else '#aab3c2') for j in range(10))
    return svg(680, 164, b + person(330, 162, 18, RED) + T(342, 157, '낫모양 적혈구 유전자를 가진 사람(단순하게 나타냄)', 11.3, INK, 'start'))


# ── 3절: 핀치의 부리와 생물다양성 ─────────────────────────
def fig_finches():
    b = rect(254, 2, 172, 62, '#f3f5f9', '#b8c2d4', 8, 1.2) + finch(296, 32, 0.82, '조상') + T(376, 30, '남아메리카에서', 11, INK) + T(376, 45, '건너온 조상', 11, INK, weight=700)
    b += line(340, 64, 340, 76, GRAY, 1.6) + line(84, 76, 596, 76, GRAY, 1.6)
    food = (lambda x, y: seed(x - 6, y, 9, 7, -20) + seed(x + 12, y + 8, 8, 6.4, 25), lambda x, y: ''.join(seed(x + dx, y + dy, 3, 2.2, r) for dx, dy, r in ((-9, 2, 10), (-1, 8, -30), (7, 1, 40), (12, 8, 0), (1, -4, 70))),
            lambda x, y: cactus(x + 3, y - 6, 1.05), lambda x, y: insect(x - 2, y + 2, 1.2))
    for k, (bk, t, s) in enumerate((('큰 씨', '크고 단단한 씨', '크고 두꺼운 부리'), ('작은 씨', '작은 씨', '작은 부리'), ('선인장', '선인장의 꽃과 열매', '길고 뾰족한 부리'), ('곤충', '곤충', '가늘고 뾰족한 부리'))):
        x = 4 + 171 * k
        b += arrow(x + 80, 76, x + 80, 92, GRAY, 1.6, 7) + rect(x, 94, 160, 112, '#fbfcfe', '#c9d2e3', 8, 1.2) + finch(x + 48, 130, 1.0, bk, FINCH_O if bk == '곤충' else FINCH) + food[k](x + 124, 134)
        b += T(x + 80, 180, s, 12, INK, weight=700) + T(x + 80, 196, f'먹이: {t}', 11.3, INK)
    return svg(680, 210, b)


# ── 예제와 문제 그림 ──────────────────────────────────────
MOUSE = (('#e6d6b4', '#7d6a45'), ('#5b5148', '#2e2822'))


def fig_ex_mouse():
    """예제 2: 두 지역에 사는 같은 종의 쥐"""
    b = ''
    for k, (t, f, n) in enumerate((('(가) 밝은 모래', '#f7efdc', 1), ('(나) 검은 용암', '#b5b3b6', 7))):
        y = 2 + 84 * k
        b += rect(2, y, 270, 62, f, INK, 6, 1.2)
        for j in range(8):
            c = MOUSE[1] if (j < n if k else j == 5) else MOUSE[0]
            b += shrew(40 + 64 * (j % 4), y + 26 + 28 * (j // 4), 0.82, False, *c)
        b += T(137, y + 77, t, 12, INK, weight=700)
    return svg(274, 170, b)


def _dish(cx, cy, r, kinds):
    """둥근 접시 속 세균. kinds의 글자: N 보통, R 내성, . 빈자리"""
    c = {'N': ('#ffffff', INK), 'R': ('#7d889c', INK)}
    P = [(0, 0)] + [(q * math.cos(math.radians(a)), q * math.sin(math.radians(a))) for q, n, a0 in ((0.42, 3, -90), (0.76, 7, -70)) for a in [a0 + 360 * i / n for i in range(n)]]
    return circle(cx, cy, r, '#fbfcfe', INK, 1.4) + ''.join(germ(round(cx + x * r, 1), round(cy + y * r, 1), 0.58, rot=(47 * k) % 180, c=c[q], tail=False) for k, ((x, y), q) in enumerate(zip(P, kinds)) if q != '.')


def fig_ex_germ():
    """예제 3: 항생제를 쓴 세균 집단"""
    b = ''
    for k, (s, t, q) in enumerate((('(가)', '처음', 'NNRNNNNNNNN'), ('(나)', '항생제 사용 직후', '..R...N....'), ('(다)', '여러 세대 뒤', 'RRRRRRNRRRR'))):
        cx, cy = (62, 204, 133)[k], (45, 45, 152)[k]
        b += _dish(cx, cy, 42, q) + T(cx, cy + 58, f'{s} {t}', 11.5, INK, weight=700)
    b += germ(18, 176, 0.7, c=('#ffffff', INK), tail=False) + T(31, 180, '보통 세균', 11, INK, 'start') + germ(18, 196, 0.7, c=('#7d889c', INK), tail=False) + T(31, 200, '내성 세균', 11, INK, 'start')
    return svg(274, 216, b)


def fig_q_lady():
    """마무리 1: 무당벌레의 무늬"""
    b = rect(2, 2, 268, 116, '#ffffff', INK, 6, 1.2)
    for k, n in enumerate(('red', 'plain', 'two', 'many', 'four', 'yellow')):
        dark = n in ('two', 'four')
        b += ladybird(50 + 86 * (k % 3), 34 + 54 * (k // 3), 1.12, n, 0, ('#5b6270' if dark else '#e9ecf2', '#ffffff' if dark else '#3a404c'))
    return svg(274, 122, b)


def fig_q_beetle():
    """마무리 3: 딱정벌레 집단의 변화"""
    W, D = ('#ffffff', INK), ('#8a94a6', INK)
    b = ''
    for k, (t, q) in enumerate((('처음', 'WWDWWWDW'), ('여러 세대 뒤', 'DDWDDDDW'))):
        y = 2 + 90 * k
        b += rect(2, y, 268, 62, '#fbfcfe', INK, 6, 1.2) + ''.join(beetle(24 + 32 * j, y + 33 + (5 if j % 2 else -5), 0.78, D if c == 'D' else W) for j, c in enumerate(q))
        b += T(60, y + 79, t, 12, INK, weight=700)
    b += beetle(156, 78, 0.5, W) + T(168, 82, '초록색', 11, INK, 'start') + beetle(218, 78, 0.5, D) + T(230, 82, '갈색', 11, INK, 'start')
    return svg(274, 178, b)


def fig_q_resist():
    """마무리 5: 항생제 사용량과 내성 세균의 비율"""
    x0, y0, H = 40, 128, 100
    b = ''
    use, rate = (40, 55, 70, 90), (12, 24, 38, 56)
    for k in range(4):
        x = x0 + 18 + 46 * k
        b += rect(x, y0 - H * use[k] / 100, 24, H * use[k] / 100, '#c3ccdd', INK, 0, 1) + T(x + 12, y0 + 15, k + 1, 11, INK)
    P = [(x0 + 30 + 46 * k, round(y0 - H * rate[k] / 70, 1)) for k in range(4)]
    b += path('M' + ' L'.join(f'{x},{y}' for x, y in P), 'none', INK, 2) + ''.join(circle(x, y, 3.4, INK, 'none', 0) for x, y in P)
    b += arrow(x0, y0, x0, y0 - H - 14, INK, 1.4, 7) + line(x0, y0, x0 + 196, y0, INK, 1.4) + arrow(x0 + 196, y0, x0 + 196, y0 - H - 14, INK, 1.4, 7)
    b += T(x0 - 7, 24, '많다', 10.5, INK, 'end') + T(x0 - 7, y0 - 3, '적다', 10.5, INK, 'end') + T(x0 + 203, 24, '높다', 10.5, INK, 'start') + T(x0 + 203, y0 - 3, '낮다', 10.5, INK, 'start') + T(x0 + 98, y0 + 30, '조사한 해', 11, INK)
    b += rect(24, y0 + 40, 14, 10, '#c3ccdd', INK, 0, 1) + T(43, y0 + 49, '항생제 사용량', 11, INK, 'start') + line(136, y0 + 45, 158, y0 + 45, INK, 2) + circle(147, y0 + 45, 3.2, INK, 'none', 0) + T(163, y0 + 49, '내성 세균의 비율', 11, INK, 'start')
    return svg(276, 184, b)


def fig_q_finch():
    """마무리 6: 두 섬에 사는 핀치의 부리 크기"""
    x0, y0, W, H = 30, 132, 226, 104
    b = ''
    for mu, dash, s in ((70, None, '섬 (가)'), (160, '6 4', '섬 (나)')):
        P = [(x0 + 4 + 6 * k, round(y0 - 1 - 86 * math.exp(-((4 + 6 * k - mu) / 27) ** 2 / 2 * 1.4), 1)) for k in range(37)]
        b += smooth(P, 'none', INK, 2.1, closed=False, dash=dash) + T(x0 + mu, y0 - 96, s, 12, INK, weight=700)
    b += arrow(x0, y0, x0, y0 - H - 14, INK, 1.4, 7) + arrow(x0, y0, x0 + W + 10, y0, INK, 1.4, 7)
    b += T(4, 10, '개체 수', 11, INK, 'start') + T(x0 + 14, y0 + 15, '작다', 11, INK) + T(x0 + W - 12, y0 + 15, '크다', 11, INK) + T(x0 + W / 2, y0 + 15, '부리의 크기', 11, INK, weight=700)
    return svg(274, 152, b)
