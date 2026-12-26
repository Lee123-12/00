"""통합과학2 Ⅰ-1-04 생물다양성과 보전: 그림.

종다양성 비교 그림은 종마다 모양과 색을 함께 달리하고, 단편화 그림은 한 칸의 한 변을 100 m로 본다.
"""
from draw import BLUE, INK, MUTED, ORANGE, RED, T, arrow, circle, ellipse, group, helix, line, mix, path, poly, rect, svg
from eco import banana, bass, bear, bush, butterfly, crab, deer, frog, grasshopper, hawk, mushroom, snail, snake, tall_grass
from fossil import coral, flower, shrew
from geo import bird, broadleaf, clip, conifer, fish, grad, rabbit, waves
from icons import mountain, thermometer

NAVY = '#24386b'
CARD_F, CARD_L = '#fbfcfe', '#c9d2e3'


def _g(x, y, w, h, a, b):
    d, f = grad([(0, a), (1, b)])
    return d + rect(x, y, w, h, f, 'none', 0, 0)


def _cross(x, y, r=12, c=RED, w=2.6):
    return line(x - r, y - r, x + r, y + r, c, w) + line(x + r, y - r, x - r, y + r, c, w)


# ── 첫머리: 한 가지 병에 쓰러진 바나나 ────────────────────
def fig_open():
    w, h, yg = 332, 104, 90
    kinds = ('#7cba63', '#c2cf62', '#4f9f7a', '#94cf72')
    out = ''
    for k, (t, same) in enumerate((('유전자가 모두 같은 농장의 바나나', True), ('유전자가 서로 다른 야생의 바나나', False))):
        x = 2 + 344 * k
        b = _g(0, 0, w, h, '#e7f2fa', '#fbfdf4') + rect(0, yg - 6, w, 30, '#e3d3ae', '#c4ac7a', 0, 1)
        for side in (0, 1):
            for j in range(3):
                sick = side == 1 and (same or j != 1)
                b += banana(29 + 44 * j + 186 * side, yg + (3 if j % 2 else 0), 0.8, kinds[0] if same else kinds[j + 1], sick, fruit=same or not sick)
        b += arrow(152, 56, 182, 56, RED, 2.6, 9) + T(167, 45, '파나마병', 11, RED, weight=700)
        out += clip(x, 2, w, h, group(b, x, 2)) + T(x + w / 2, h + 20, t, 12, INK, weight=700)
    return svg(680, h + 26, out)


# ── 1절: 생물다양성의 세 가지 뜻 ──────────────────────────
def _mini(x, y, w, h, kind, name):
    """작은 생태계 한 칸"""
    yg = h * 0.62
    b = _g(0, 0, w, h, '#dceefa', '#f7fbf6')
    if kind == '숲':
        b += rect(0, yg, w, h, '#a9cf8f', 'none', 0, 0) + ''.join(conifer(px, yg + dy, s) for px, dy, s in ((12, 4, 32), (30, 8, 36), (68, 4, 30))) + broadleaf(50, yg + 8, 34) + broadleaf(86, yg + 9, 32)
    elif kind == '초원':
        b += rect(0, yg, w, h, '#d5dd8f', 'none', 0, 0) + deer(46, yg + 12, 0.5) + ''.join(tall_grass(px, yg + dy, 0.62, '#8a9a3a') for px, dy in ((12, 12), (74, 14), (88, 8), (24, 6)))
    elif kind == '갯벌':
        b += rect(0, yg - 8, w, 12, '#8fc1e8', 'none', 0, 0) + rect(0, yg, w, h, '#b9a78c', 'none', 0, 0) + crab(34, yg + 17, 0.66) + ellipse(68, yg + 8, 12, 3, '#a08e72', 'none', 0) + ellipse(76, yg + 18, 8, 2.4, '#a08e72', 'none', 0) + bird(60, 12, 0.7) + bird(78, 18, 0.55)
    else:
        b += rect(0, yg - 12, w, h, '#7db8e6', 'none', 0, 0) + waves(6, 92, yg - 5, '#ffffff', 1.1, 14, 1.6) + fish(36, yg + 11, 0.8) + fish(66, yg + 5, 0.62, '#e9c14e', '#9a7a14', True) + ''.join(line(px, yg + 6, px + 1, yg - 28, '#4f8f45', 1.5) for px in (84, 88, 92))
    return clip(x, y, w, h, group(b, x, y), 5, '#aebccc', 1) + rect(x + 3, y + 3, 8 + 10.5 * len(name), 15, '#ffffff', 'none', 3, 0, 'opacity="0.86"') + T(x + 7 + 5.25 * len(name), y + 14, name, 10.5, INK, weight=700)


def fig_three():
    w, h, out = 219, 178, ''
    for k, (t, s) in enumerate((('유전적 다양성', '같은 종의 달팽이도 껍데기가 다르다'), ('종다양성', '한 지역에 여러 종이 함께 산다'), ('생태계다양성', '숲, 초원, 갯벌, 호수가 있다'))):
        x = 2 + 229 * k
        out += rect(x, 2, w, h, CARD_F, CARD_L, 8, 1.2) + T(x + w / 2, 22, t, 13.5, NAVY, weight=700) + T(x + w / 2, h - 7, s, 11.3, INK)
    # 유전적 다양성
    b = _g(0, 0, 200, 120, '#eef7e4', '#cfe6b8') + ''.join(snail(38 + 62 * (j % 3), 50 + 54 * (j // 3), 1.08, n, left=j in (1, 5)) for j, n in enumerate(('노랑', '줄무늬', '분홍', '한 줄', '갈색', '분홍 줄')))
    out += clip(12, 34, 200, 120, group(b, 12, 34), 6)
    # 종다양성
    b = _g(0, 0, 200, 120, '#dceefa', '#f7fbf6') + path('M0,72 C50,62 130,80 200,66 V120 H0Z', '#bfdc9f', '#8fb56e', 1)
    b += broadleaf(30, 78, 58) + conifer(172, 76, 52) + conifer(148, 74, 38) + bird(92, 18, 0.9) + butterfly(110, 48, 0.8) + rabbit(84, 102, 0.62) + mushroom(24, 104, 0.6) + frog(134, 112, 0.7, True) + grasshopper(176, 110, 0.62, True) + flower(52, 110, 1.1) + flower(110, 90, 0.9, '#f6d04a')
    out += clip(241, 34, 200, 120, group(b, 241, 34), 6)
    # 생태계다양성
    out += ''.join(_mini(470 + 101 * (j % 2), 34 + 61 * (j // 2), 98, 58, n, n) for j, n in enumerate(('숲', '초원', '갯벌', '호수')))
    return svg(680, h + 4, out)


# ── 1절: 종다양성 비교 ────────────────────────────────────
def _plant(k, x, y, s=1.0):
    """종 A~D의 식물: 모양과 색이 모두 다르다"""
    return (broadleaf(x, y, 25 * s), conifer(x, y, 26 * s, '#4f8f8a', '#24544f'), bush(x, y, 0.62 * s, '#e3b04a', '#8a6212'), flower(x, y, 1.35 * s, '#d968a0'))[k]


PLOT = {'가': 'AAACAAAAAAABAAAAADAA', '나': 'ABCDDACBBDACCBDAADBC'}


def fig_even():
    out = ''
    for k, (n, q) in enumerate(PLOT.items()):
        x = 2 + 252 * k
        b = rect(0, 0, 240, 128, '#f3f7e9', 'none', 0, 0) + ''.join(_plant('ABCD'.index(c), 26 + 47 * (j % 5) + (6 if (j // 5) % 2 else -3), 29 + 30.5 * (j // 5)) for j, c in enumerate(q))
        out += clip(x, 2, 240, 128, group(b, x, 2)) + T(x + 120, 148, f'({n}) ' + ('한 종이 대부분이다' if k == 0 else '네 종이 고르게 산다'), 12, INK, weight=700)
    x = 508
    out += rect(x, 2, 170, 128, '#ffffff', CARD_L, 6, 1.2) + T(x + 32, 20, '종', 11.5, INK, weight=700) + T(x + 88, 20, '(가)', 11.5, INK, weight=700) + T(x + 138, 20, '(나)', 11.5, INK, weight=700) + line(x, 27, x + 170, 27, CARD_L, 1)
    for j in range(4):
        y = 46 + 19.5 * j
        out += _plant(j, x + 24, y + 3, 0.62) + T(x + 44, y, 'ABCD'[j], 11.5, INK, weight=700) + ''.join(T(x + 88 + 50 * i, y, PLOT[n].count('ABCD'[j]), 11.5) for i, n in enumerate(PLOT))
    out += line(x, 110, x + 170, 110, CARD_L, 1) + T(x + 32, 124, '합계', 11.5, INK, weight=700) + T(x + 88, 124, 20, 11.5) + T(x + 138, 124, 20, 11.5) + T(x + 85, 148, '종마다 센 개체 수', 11.3, MUTED)
    return svg(680, 154, out)


# ── 2절: 먹이 관계와 생태계 평형 ───────────────────────────
def _node(name, x, y, gone=False):
    """먹이 관계 그림의 생물 하나 (76 × 46). (x, y) = 그림의 가운데"""
    b = {'풀': lambda: tall_grass(x - 9, y + 11, 1.05) + tall_grass(x + 8, y + 11, 1.15, '#7bb35c'), '메뚜기': lambda: grasshopper(x - 2, y + 9, 0.9), '개구리': lambda: frog(x, y + 10, 0.95), '뱀': lambda: snake(x - 3, y + 9, 0.82),
         '토끼': lambda: rabbit(x, y + 11, 0.6), '쥐': lambda: shrew(x + 4, y + 7, 0.95), '매': lambda: hawk(x, y - 3, 0.7)}[name]()
    b = rect(x - 38, y - 20, 76, 46, '#ffffff', '#b8c2d4', 7, 1.1) + b + T(x, y + 22, name, 11, INK, weight=700)
    return f'<g opacity="0.35">{b}</g>' + _cross(x, y, 12) if gone else b


def _eat(x1, y1, x2, y2, gone=False):
    return arrow(x1, y1, x2, y2, '#c9ced8' if gone else ORANGE, 2.2, 8)


def fig_webs():
    b = rect(2, 2, 196, 240, CARD_F, CARD_L, 8, 1.2) + rect(210, 2, 468, 240, CARD_F, CARD_L, 8, 1.2)
    ys = (209, 149, 89, 29)
    b += ''.join(_node(n, 54, y, n == '개구리') for n, y in zip(('풀', '메뚜기', '개구리', '뱀'), ys))
    b += _eat(54, 188, 54, 177) + _eat(54, 128, 54, 117, True) + _eat(54, 68, 54, 57, True)
    b += T(102, 26, '먹이가 없어', 11.3, RED, 'start', 700) + T(102, 41, '살기 어렵다', 11.3, RED, 'start', 700) + T(102, 86, '개구리가', 11.3, INK, 'start') + T(102, 101, '사라졌다', 11.3, INK, 'start')
    at = {'풀': (440, 209), '메뚜기': (270, 149), '쥐': (440, 149), '토끼': (610, 149), '개구리': (270, 89), '뱀': (330, 29), '매': (540, 29)}
    b += _eat(400, 203, 301, 177) + _eat(440, 188, 440, 177) + _eat(480, 203, 579, 177) + _eat(270, 128, 270, 117, True) + _eat(286, 68, 303, 57, True)
    b += _eat(420, 128, 352, 57) + _eat(460, 128, 522, 57) + _eat(600, 128, 560, 57) + _eat(370, 29, 499, 29) + ''.join(_node(n, *q, n == '개구리') for n, q in at.items())
    b += T(441, 80, '뱀은 쥐를', 11.3, BLUE, weight=700) + T(441, 95, '먹고 산다', 11.3, BLUE, weight=700)
    return svg(680, 264, b + T(100, 259, '(가) 종 수가 적은 생태계', 12, INK, weight=700) + T(444, 259, '(나) 종 수가 많은 생태계', 12, INK, weight=700))


# ── 2절: 생물자원 ─────────────────────────────────────────
def _rice(x, y, s=1.0, left=False):
    """고개 숙인 벼 이삭. (x, y) = 밑동"""
    b = path('M0,0 C1,-22 3,-38 14,-46 C22,-50 28,-46 30,-38', 'none', '#8a9a3a', 1.6) + path('M1,-14 C6,-22 14,-24 20,-22', 'none', '#8a9a3a', 1.4)
    for px, py, r in ((13, -46, -30), (18, -49, 0), (23, -48, 30), (27, -44, 55), (30, -39, 75), (31, -33, 85), (16, -42, 20), (21, -43, 50), (25, -39, 70), (26, -33, 85)):
        b += ellipse(px, py, 3.4, 1.9, '#edc74e', '#9a7a14', 0.7, r)
    return group(f'<g transform="scale(-1 1)">{b}</g>' if left else b, x, y, s)


def _res(k):
    """생물자원 카드의 그림 (108 × 66)"""
    if k == 0:
        return _rice(24, 62, 1.0) + _rice(58, 62, 1.12)
    if k == 1:                                                  # 목화와 옷
        b = line(27, 62, 27, 40, '#6f8a3f', 2) + ''.join(circle(27 + dx, 28 + dy, 9, '#ffffff', '#aab3c2', 1) for dx, dy in ((-8, 0), (8, 0), (0, -8), (0, 5))) + path('M15,40 Q27,48 39,40 L32,46 L27,40 L22,46Z', '#a8824a', '#6b4a22', 0.9)
        return b + poly([(66, 18), (76, 14), (80, 19), (88, 19), (92, 14), (102, 18), (106, 32), (97, 35), (96, 60), (72, 60), (71, 35), (62, 32)], '#bcd3f2', '#4a6a9a', 1.2)
    if k == 2:                                                  # 푸른곰팡이와 약
        b = ellipse(32, 42, 28, 17, '#f3f0dc', '#8a8468', 1.2) + ''.join(circle(x, y, r, '#7fa695', '#4d7363', 0.8) for x, y, r in ((22, 38, 6.5), (36, 46, 7.5), (43, 35, 4.6)))
        for x, y, r in ((84, 28, 24), (88, 50, -18)):
            b += group(rect(-15, -6, 30, 12, '#ffffff', '#8a3a34', 6, 1.1) + path('M0,-6 H9 A6,6 0 0 1 9,6 H0Z', '#e0625a', '#8a3a34', 1.1), x, y, 1, r)
        return b
    if k == 3:                                                  # 통나무와 의자
        b = rect(10, 38, 38, 20, '#a87a4c', '#5e3b1e', 2, 1.1) + ellipse(48, 48, 6, 10, '#ecd2a6', '#5e3b1e', 1.1) + ellipse(48, 48, 3, 5.4, 'none', '#a87a4c', 1) + path('M14,44 H40 M14,52 H36', 'none', '#7a5530', 0.8)
        return b + path('M74,14 V60 M98,38 V60 M78,38 V56 M94,38 V56', 'none', '#7a4a22', 2.6) + rect(72, 35, 28, 5, '#c8955e', '#7a4a22', 1, 1) + rect(72, 13, 5, 24, '#c8955e', '#7a4a22', 1, 1)
    b = helix(8, 34, 48, 11, 1.5) + line(82, 62, 82, 34, '#4f8f45', 2.4)     # 유전자와 새싹
    return b + path('M82,40 C70,42 62,34 62,24 C74,22 82,30 82,40Z', '#8cc96f', '#3f7a33', 1.1) + path('M82,34 C82,22 92,14 104,16 C104,28 94,36 82,34Z', '#8cc96f', '#3f7a33', 1.1)


def fig_resource():
    b = ''
    for k, (t, s) in enumerate((('먹을거리', '벼, 밀, 콩'), ('옷감', '목화, 누에'), ('의약품', '버드나무, 푸른곰팡이'), ('목재', '소나무, 참나무'), ('새 품종', '야생종의 유전자'))):
        x = 2 + 137 * k
        b += rect(x, 2, 128, 122, CARD_F, CARD_L, 8, 1.2) + T(x + 64, 21, t, 12.5, NAVY, weight=700) + group(_res(k), x + 10, 28) + T(x + 64, 114, s, 11.3, INK)
    return svg(680, 126, b)


# ── 3절: 생물다양성이 줄어드는 원인 ───────────────────────
def _stump(x, y, s=1.0):
    return group(path('M-9,0 C-7,-4 -7,-8 -7,-12 H7 C7,-8 7,-4 9,0Z', '#a87a4c', '#5e3b1e', 1) + ellipse(0, -12, 7, 2.8, '#ecd2a6', '#5e3b1e', 1) + ellipse(0, -12, 3.4, 1.3, 'none', '#a87a4c', 0.8), x, y, s)


def _threat(k, w=128, h=84):
    if k == 0:                                                  # 베어 낸 숲과 도로
        b = _g(0, 0, w, h, '#e3eef6', '#fbfaf2') + rect(0, 40, w, h, '#d8c99a', 'none', 0, 0) + poly([(70, 40), (80, 40), (112, h), (48, h)], '#8b919c', '#5b6270', 1) + line(75, 44, 78, h, '#ffffff', 1.6, '6 5')
        return b + conifer(14, 46, 30) + conifer(30, 44, 26) + conifer(112, 45, 28) + ''.join(_stump(x, y, q) for x, y, q in ((20, 74, 1.1), (42, 60, 0.85), (106, 66, 0.9), (118, 80, 1.1)))
    if k == 1:                                                  # 그물에 가득한 물고기
        b = rect(0, 0, w, h, '#a9d2ef', 'none', 0, 0) + rect(0, 0, w, 12, '#e8f3fb', 'none', 0, 0) + waves(0, w, 12, '#ffffff', 1.4)
        net = 'M22,16 C16,46 34,76 64,78 C94,76 112,46 106,16Z'
        b += path(net, '#ffffff', 'none', 0, extra='opacity="0.35"') + ''.join(fish(x, y, 0.8, f, d, lf) for x, y, f, d, lf in ((44, 30, '#f2a65a', '#a8601c', False), (78, 28, '#e9c14e', '#9a7a14', True), (58, 43, '#e98a7a', '#a8463a', True), (88, 43, '#f2a65a', '#a8601c', False), (44, 56, '#e9c14e', '#9a7a14', False), (72, 58, '#f2a65a', '#a8601c', True), (62, 70, '#e98a7a', '#a8463a', False)))
        b += ''.join(line(22 + 14 * j, 16, 44 + 7 * j, 74, '#5b6578', 0.7) + line(106 - 14 * j, 16, 84 - 7 * j, 74, '#5b6578', 0.7) for j in range(6))
        return b + path(net, 'none', '#3f4a60', 1.6) + line(22, 16, 6, 0, '#3f4a60', 1.4) + line(106, 16, 122, 0, '#3f4a60', 1.4)
    if k == 2:                                                  # 하얗게 변한 산호
        b = _g(0, 0, w, h, '#9fd0ee', '#cfe8f6') + path(f'M0,70 C30,64 80,74 {w},66 V{h} H0Z', '#e9dcb8', '#c9b98e', 1)
        b += coral(24, 73, 1.05) + coral(60, 74, 1.2, '#fbfaf6', '#a9a99f') + coral(90, 72, 0.95, '#fbfaf6', '#a9a99f') + fish(42, 18, 0.7)
        return b + thermometer(114, 74, 58, 0.72, RED, 8)
    if k == 3:                                                  # 폐수
        b = _g(0, 0, w, h, '#dfe5ea', '#f3f4f0') + rect(0, 44, w, h, '#8fae9a', 'none', 0, 0) + path(f'M36,44 C52,42 84,46 {w},50 V{h} H20 C30,70 26,56 36,44Z', '#8a6f4a', 'none', 0, extra='opacity="0.75"')
        b += path('M30,24 C40,24 44,30 44,48', 'none', '#7a5f3a', 8) + rect(-4, 15, 36, 17, '#9aa3b3', '#4f586a', 2, 1.2) + rect(27, 12, 6, 23, '#b9c0cc', '#4f586a', 1, 1.2)
        for x, y, s_ in ((82, 58, 0.95), (56, 72, 0.8)):
            b += f'<g transform="translate({x} {y}) scale(1 -1)">{fish(0, 0, s_, "#c9ccd2", "#5b6270")}</g>'
        return b + ''.join(circle(x, y, r, '#e8e2d4', 'none', 0) for x, y, r in ((62, 50, 2), (70, 54, 1.4), (104, 62, 2), (112, 70, 1.6)))
    b = _g(0, 0, w, h, '#9fd0ee', '#5f9fd0') + ''.join(line(x, h, x + 2, h - q, '#4f8f45', 1.6) for x, q in ((8, 26), (13, 18), (118, 24), (123, 16)))
    return b + bass(48, 44, 1.25) + fish(106, 26, 0.62, '#f2c14e', '#9a7a14') + fish(114, 44, 0.56, '#f2c14e', '#9a7a14') + fish(102, 62, 0.62, '#f2c14e', '#9a7a14')


def fig_threat():
    b = ''
    for k, (t, s1, s2) in enumerate((('서식지 파괴', '숲을 베고 땅을 개발해', '살 곳이 사라진다'), ('남획', '번식하는 속도보다', '많이 잡거나 캐낸다'), ('기후 변화', '기온과 수온이 올라', '살던 곳을 잃는다'), ('환경 오염', '물과 흙이 더러워져', '살아남기 어렵다'), ('외래생물', '토종 생물을 잡아먹거나', '먹이를 빼앗는다'))):
        x = 2 + 137 * k
        b += clip(x, 2, 128, 84, group(_threat(k), x, 2)) + T(x + 64, 105, t, 12.5, NAVY, weight=700) + T(x + 64, 122, s1, 11.3, INK) + T(x + 64, 137, s2, 11.3, INK)
    return svg(680, 142, b)


# ── 3절: 서식지 단편화와 생태통로 ─────────────────────────
def _front_car(x, y, s=1.0, f='#d9544d'):
    """앞에서 본 자동차. (x, y) = 바닥 가운데"""
    b = rect(-15, -5, 7, 6, INK, 'none', 1.5, 0) + rect(8, -5, 7, 6, INK, 'none', 1.5, 0) + poly([(-11, -13), (-8, -24), (8, -24), (11, -13)], '#d5e4f5', '#33415e', 1.1)
    return group(b + rect(-17, -14, 34, 11, f, '#33415e', 3, 1.1) + circle(-12, -9, 2.2, '#fff2b8', '#33415e', 0.7) + circle(12, -9, 2.2, '#fff2b8', '#33415e', 0.7), x, y, s)


def fig_corridor():
    w, h, out = 332, 122, ''
    text = ('도로가 숲을 나누면 동물이 오가지 못한다', '생태통로를 놓으면 나뉜 숲이 이어진다')
    for k in (0, 1):
        x = 2 + 344 * k
        b = _g(0, 0, w, h, '#dceefa', '#fafcf6') + rect(118, 106, 96, 20, '#8b919c', '#5b6270', 0, 1)
        b += ''.join(conifer(px, 62, q) for px, q in ((14, 44), (56, 38), (272, 40), (318, 46))) + broadleaf(35, 62, 46) + broadleaf(296, 62, 44)
        hill = '#a5cf8a', '#5f8f48'
        b += path(f'M0,60 H104 C112,64 116,84 120,108 V{h} H0Z', *hill, 1.2) + path(f'M{w},60 H228 C220,64 216,84 212,108 V{h} H{w}Z', *hill, 1.2)
        if k:
            b += path('M96,58 C130,54 202,54 236,58 V72 C224,72 214,74 208,84 C202,98 200,102 200,107 H190 C188,88 178,78 166,78 C154,78 144,88 142,107 H132 C132,102 130,98 124,84 C118,74 108,72 96,72Z', '#c9cdd4', '#7f8794', 1.1)
            b += path('M92,60 C130,53 202,53 240,60 L240,64 C202,58 130,58 92,64Z', '#a5cf8a', '#5f8f48', 1.1) + bush(118, 58, 0.62) + bush(214, 58, 0.62) + deer(166, 56, 0.6) + _front_car(166, 113, 0.86)
        else:
            b += deer(84, 60, 0.6) + deer(248, 60, 0.6, True, antler=False) + _front_car(166, 113, 1.05)
        out += clip(x, 2, w, h, group(b, x, 2)) + T(x + w / 2, h + 20, text[k], 12, INK, weight=700)
    return svg(680, h + 26, out)


# ── 3절: 생물다양성을 지키는 노력 ─────────────────────────
def _keep(k, w=163, h=88):
    if k == 0:                                                  # 국립공원
        b = _g(0, 0, w, h, '#dceefa', '#fafcf6') + mountain(56, 52, 96, 40) + mountain(112, 54, 84, 30) + path(f'M0,54 C50,48 110,60 {w},50 V{h} H0Z', '#a9cf8f', '#7da46a', 1)
        b += ''.join(conifer(x, y, q) for x, y, q in ((14, 72, 32), (34, 78, 30), (146, 72, 32), (128, 80, 28)))
        return b + rect(80, 62, 3.4, 22, '#8a5a32', '#5e3b1e', 0, 0.8) + rect(56, 56, 52, 16, '#f6ecd2', '#5e3b1e', 2, 1) + T(82, 67.8, '보호 구역', 10, INK, weight=700)
    if k == 1:                                                  # 종자 은행
        b, seeds = _g(0, 0, w, h, '#e9eef6', '#dbe3ee'), ('#e6c04e', '#8a5a32', '#7fa65a', '#c8553f', '#f0e0b0')
        for r in (0, 1):
            y = 38 + 38 * r
            b += rect(10, y, w - 20, 4, '#b9c2d0', '#6b7488', 1, 0.9)
            for j in range(5):
                x, c = 18 + 27 * j, seeds[(j + 2 * r) % 5]
                b += rect(x, y - 23, 19, 23, '#ffffff', '#6b7488', 3, 1) + rect(x + 2, y - 27, 15, 5, '#7f8da8', '#4f586a', 1, 0.8)
                b += ''.join(ellipse(x + 4.6 + 4.9 * (q % 3) + (1.4 if q // 3 == 1 else 0), y - 3.4 - 3.6 * (q // 3), 2.3, 1.7, c, mix(c, '#2a1a08', 0.5), 0.5) for q in range(9))
        return b
    if k == 2:                                                  # 반달가슴곰
        b = _g(0, 0, w, h, '#dceefa', '#f7fbf0') + path(f'M0,58 C50,52 110,62 {w},54 V{h} H0Z', '#a9cf8f', '#7da46a', 1) + broadleaf(20, 64, 50) + conifer(142, 66, 48) + conifer(124, 60, 34)
        return b + bear(70, 82, 1.0) + bear(103, 84, 0.62) + bush(150, 84, 0.8)
    b = _g(0, 0, w, h, '#dceefa', '#fbfcf4') + rect(0, 46, w, h, '#8fc1e8', 'none', 0, 0) + path(f'M0,46 C30,42 60,50 {w},46', 'none', '#6d9cc4', 1)      # 습지와 새
    b += path('M0,88 C10,70 30,66 52,72 C70,76 84,82 92,88Z', '#b9a97c', '#8f7f52', 1) + ''.join(line(x, 78 - (x % 5), x + (2 if x % 2 else -2), 32 + (x % 7) * 2, '#6f8f3a', 1.6) + ellipse(x + (2 if x % 2 else -2), 32 + (x % 7) * 2, 1.7, 5, '#8a5a32', 'none', 0) for x in (8, 15, 21, 28, 34))
    b += waves(96, 158, 62, '#ffffff', 1.1, 14, 1.5) + waves(104, 150, 76, '#ffffff', 1.1, 14, 1.5) + bird(120, 18, 0.8) + bird(138, 25, 0.6)
    # 물가에 선 따오기
    b += line(70, 62, 69, 80, '#c8553f', 1.6) + line(76, 62, 77, 80, '#c8553f', 1.6) + path('M56,58 C60,48 74,46 82,50 C86,42 87,36 92,34 C98,33 99,38 95,41 C91,46 90,56 82,61 C72,65 62,63 56,58Z', '#fdf3ef', '#8a7a78', 1.1)
    return b + path('M97,37 C104,38 107,43 108,49', 'none', INK, 2) + ellipse(95.6, 37, 2.6, 2.2, '#d8543f', 'none', 0) + circle(95, 36.4, 0.9, INK, 'none', 0)


def fig_protect():
    b = ''
    for k, (t, s) in enumerate((('국립공원 지정', '서식지를 통째로 보호한다'), ('종자 은행', '여러 품종의 씨앗을 보관한다'), ('멸종위기종 복원', '반달가슴곰을 산에 놓아준다'), ('람사르 협약', '철새가 쉬는 습지를 지킨다'))):
        x = 2 + 171 * k
        b += clip(x, 2, 163, 88, group(_keep(k), x, 2)) + T(x + 81.5, 109, t, 12.5, NAVY, weight=700) + T(x + 81.5, 126, s, 11.3, INK)
    return svg(680, 131, b)


# ── 예제와 문제 그림 ──────────────────────────────────────
CORE, EDGE, ROAD = '#7d9a78', '#d3e2c9', '#ffffff'


def _grid(x, y, c, n, m, road=lambda i, j: False):
    """세로 n칸, 가로 m칸인 숲. 도로와 맞닿거나 숲의 바깥쪽에 있는 칸은 가장자리이다. (그림, 숲의 칸 수, 중심부의 칸 수)"""
    b, total, core = '', 0, 0
    for i in range(n):
        for j in range(m):
            if road(i, j):
                b += rect(x + c * j, y + c * i, c, c, ROAD, 'none', 0, 0)
                continue
            near = [(i + p, j + q) for p in (-1, 0, 1) for q in (-1, 0, 1)]
            edge = any(not (0 <= p < n and 0 <= q < m) or road(p, q) for p, q in near)
            total, core = total + 1, core + (not edge)
            b += rect(x + c * j, y + c * i, c, c, EDGE if edge else CORE, '#5b6578', 0, 0.6)
    return b + rect(x, y, c * m, c * n, 'none', INK, 0, 1.2), total, core


def _grid_legend(x, y):
    return rect(x, y, 13, 11, CORE, '#5b6578', 0, 0.8) + T(x + 18, y + 9.6, '중심부', 11, INK, 'start') + rect(x + 68, y, 13, 11, EDGE, '#5b6578', 0, 0.8) + T(x + 86, y + 9.6, '가장자리', 11, INK, 'start') + rect(x + 146, y, 13, 11, ROAD, INK, 0, 0.8) + T(x + 164, y + 9.6, '도로', 11, INK, 'start')


def fig_ex_grid():
    """예제 3: 도로 두 개로 나뉜 숲 (9 × 9칸)"""
    a, b = _grid(4, 3, 13.4, 9, 9), _grid(150, 3, 13.4, 9, 9, lambda i, j: 4 in (i, j))
    assert a[1:] == (81, 49) and b[1:] == (64, 16)
    return svg(276, 166, a[0] + b[0] + T(64, 140, '(가) 도로가 없을 때', 11.5, INK, weight=700) + T(210, 140, '(나) 도로가 생긴 뒤', 11.5, INK, weight=700) + _grid_legend(36, 151))


def fig_q_fragment():
    """마무리 5: 도로 하나로 나뉜 숲 (8 × 10칸)"""
    a, b = _grid(4, 3, 12, 8, 10), _grid(152, 3, 12, 8, 10, lambda i, j: j in (4, 5))
    assert a[1:] == (80, 48) and b[1:] == (64, 24)
    return svg(276, 142, a[0] + b[0] + T(64, 116, '(가)', 12, INK, weight=700) + T(212, 116, '(나)', 12, INK, weight=700) + _grid_legend(36, 127))


def _bars(x0, y0, H, vals, fills, x=0, bw=26):
    return ''.join(rect(x0 + x + k * (bw + 2), y0 - H * v / 100, bw, H * v / 100, f, INK, 0, 1) + T(x0 + x + k * (bw + 2) + bw / 2, y0 - H * v / 100 - 5, v, 10.5, INK) for k, (v, f) in enumerate(zip(vals, fills)))


def fig_ex_rice():
    """예제 2: 한 품종만 심은 논과 여러 품종을 심은 논"""
    x0, y0, H = 34, 136, 104
    f = ('#e3e8f1', '#7d889c')
    b = _bars(x0, y0, H, (100, 20), f, 28) + _bars(x0, y0, H, (95, 75), f, 142)
    b += arrow(x0, y0, x0, 12, INK, 1.4, 7) + line(x0, y0, 268, y0, INK, 1.4) + T(6, 9, '수확량(상댓값)', 11, INK, 'start')
    b += ''.join(line(x0 - 3, y0 - H * v / 100, x0, y0 - H * v / 100, INK, 1) + T(x0 - 6, y0 - H * v / 100 + 4, v, 10.5, INK, 'end') for v in (0, 50, 100))
    b += T(x0 + 55, y0 + 15, '논 (가)', 11.5, INK, weight=700) + T(x0 + 169, y0 + 15, '논 (나)', 11.5, INK, weight=700)
    b += rect(40, y0 + 25, 13, 11, f[0], INK, 0, 0.9) + T(58, y0 + 34.6, '병이 없던 해', 11, INK, 'start') + rect(150, y0 + 25, 13, 11, f[1], INK, 0, 0.9) + T(168, y0 + 34.6, '병이 퍼진 해', 11, INK, 'start')
    return svg(276, 176, b)


def fig_q_three():
    """마무리 1: 생물다양성의 세 가지 뜻"""
    b = ''
    for k, n in enumerate(('(가)', '(나)', '(다)')):
        y = 2 + 52 * k
        b += rect(2, y, 270, 47, '#ffffff', INK, 5, 1.1) + T(24, y + 28, n, 12, INK, weight=700)
    b += ''.join(snail(78 + 64 * j, 43, 0.98, '줄무늬', plain=q) for j, q in enumerate((('#ffffff', INK), ('#aab3c4', None), ('#ffffff', None))))
    W, G, D = '#ffffff', '#ccd3df', '#8a94a6'
    b += conifer(70, 97, 36, D, INK) + broadleaf(112, 97, 36, W, INK) + bush(158, 97, 0.95, G, INK) + tall_grass(200, 97, 1.3, INK) + butterfly(242, 80, 0.95, '#c3ccdd')
    b += ''.join(rect(52 + 54 * j, 117, 48, 24, '#eef1f6', INK, 4, 0.9) + T(76 + 54 * j, 133, t, 11.5, INK) for j, t in enumerate(('숲', '갯벌', '습지', '바다')))
    return svg(274, 156, b)


def _mark(k, x, y, r=5.2):
    return (circle(x, y, r, '#ffffff', INK, 1.2), poly([(x, y - r - 1), (x - r - 0.6, y + r - 0.4), (x + r + 0.6, y + r - 0.4)], '#5b6270', INK, 1), rect(x - r + 0.5, y - r + 0.5, 2 * r - 1, 2 * r - 1, '#c3ccdd', INK, 0, 1.1))[k]


def fig_q_plots():
    """마무리 3: 넓이가 같은 두 지역의 식물"""
    b = ''
    for k, (n, q) in enumerate((('(가)', 'ABCBACCABABCCBACAB'), ('(나)', 'AAAAABAAAAAAACAAAA'))):
        x = 4 + 140 * k
        b += rect(x, 3, 128, 98, '#fbfcfe', INK, 3, 1.2) + ''.join(_mark('ABC'.index(c), x + 14 + 20 * (j % 6) + (4 if (j // 6) % 2 else -2), 21 + 31 * (j // 6) + (4 if j % 2 else -3)) for j, c in enumerate(q)) + T(x + 64, 118, n, 12, INK, weight=700)
    return svg(276, 144, b + ''.join(_mark(k, 62 + 62 * k, 134, 4.6) + T(73 + 62 * k, 138, f'종 {c}', 11, INK, 'start') for k, c in enumerate('ABC')))


def fig_q_alien():
    """마무리 6: 외래 물고기가 들어온 호수"""
    x0, y0, H = 34, 130, 96
    b = ''
    for k, v in enumerate((12, 11, 8, 5, 3)):
        x = x0 + 12 + 37 * k
        b += rect(x, y0 - H * v / 12, 22, H * v / 12, '#c3ccdd', INK, 0, 1) + T(x + 11, y0 + 15, k + 1, 11, INK)
    pts = [(x0 + 23 + 37 * k, round(y0 - H * v / 100, 1)) for k, v in enumerate((4, 14, 38, 72, 94))]
    b += path('M' + ' L'.join(f'{x},{y}' for x, y in pts), 'none', INK, 2) + ''.join(circle(x, y, 3.4, INK, 'none', 0) for x, y in pts)
    b += arrow(x0, y0, x0, 18, INK, 1.4, 7) + line(x0, y0, x0 + 200, y0, INK, 1.4) + arrow(x0 + 200, y0, x0 + 200, 18, INK, 1.4, 7)
    b += ''.join(line(x0 - 3, y0 - H * v / 12, x0, y0 - H * v / 12, INK, 1) + T(x0 - 6, y0 - H * v / 12 + 4, v, 10.5, INK, 'end') for v in (0, 4, 8, 12))
    b += T(4, 11, '토종의 종 수(종)', 11, INK, 'start') + T(x0 + 206, 26, '많다', 10.5, INK, 'start') + T(x0 + 206, y0 - 2, '적다', 10.5, INK, 'start') + T(x0 + 100, y0 + 30, '조사한 해', 11, INK)
    b += rect(14, y0 + 40, 14, 10, '#c3ccdd', INK, 0, 1) + T(33, y0 + 49, '토종 물고기의 종 수', 11, INK, 'start') + line(144, y0 + 45, 166, y0 + 45, INK, 2) + circle(155, y0 + 45, 3.2, INK, 'none', 0) + T(171, y0 + 49, '외래 물고기의 수', 11, INK, 'start')
    return svg(276, 184, b)
