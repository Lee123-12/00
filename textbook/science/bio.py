"""생명체를 이루는 물질 그림: 아미노산 사슬과 단백질, 뉴클레오타이드, DNA와 RNA.

색 약속(생명과학 자습서와 같음): 인산 노랑 동그라미, 당 회색 오각형, 염기 A 빨강·T 주황·G 초록·C 파랑·U 보라 네모.
아미노산은 색이 다른 구슬로 나타낸다(색 = 종류). 시험 문제에서는 plain=True로 흑백으로 그린다.
"""
import math

from draw import INK, MUTED, T, circle, line, poly, rect

PHOS = ('#fff3b8', '#b8901c')              # 인산
SUGAR = ('#eef0f4', '#6b7385')             # 당
BASE = {'A': ('#f7b4b4', '#c0392b'), 'T': ('#ffd59a', '#c46a1c'), 'G': ('#bfe5c4', '#2f8a57'),
        'C': ('#c6d5f5', '#3d63b8'), 'U': ('#e2d3f5', '#6f45a8')}
PAIR = {'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G'}            # DNA의 상보적 염기쌍
RNA_PAIR = {'A': 'U', 'T': 'A', 'G': 'C', 'C': 'G'}        # DNA 염기 → 전사된 RNA 염기
DNA1, DNA2, RNA_C = '#3a5ba8', '#7b9be0', '#c4601c'       # DNA 두 가닥, RNA
AA = [('#f7b4b4', '#b8443f'), ('#ffd98a', '#b8841c'), ('#bfe5c4', '#2f8a57'), ('#c6d5f5', '#3d63b8'), ('#e2d3f5', '#6f45a8'), ('#cfd6e2', '#5b6578')]


def pent(cx, cy, r, c=SUGAR, sw=1.0):
    pts = [(cx + r * math.cos(math.radians(-90 + 72 * k)), cy + r * math.sin(math.radians(-90 + 72 * k))) for k in range(5)]
    return poly(pts, c[0], c[1], sw)


def base(x, y, w, h, s, plain=False, size=11, sw=1.0):
    """염기 네모 (왼쪽 위 x, y). s가 A·T·G·C·U가 아니면 흰 칸에 그 글자를 쓴다."""
    c = ('#ffffff', INK) if plain or s not in BASE else BASE[s]
    return rect(f'{x:.1f}', f'{y:.1f}', f'{w:.1f}', f'{h:.1f}', c[0], c[1], 2, sw) + T(x + w / 2, y + h / 2 + size * 0.36, s, size, c[1], weight=700)


def nucleotide(x, y, s, w=34, r=11, plain=False):
    """뉴클레오타이드 하나: 인산(동그라미) - 당(오각형) - 염기(네모). (x, y) = 인산의 가운데. 전체 폭 = 58 + w (r=11)"""
    k = r / 11
    ph, su = (('#ffffff', INK), ('#ffffff', INK)) if plain else (PHOS, SUGAR)
    b = circle(x, y, r, ph[0], ph[1], 1.1) + line(x + r, y, x + 22 * k, y, MUTED, 1.4)
    b += pent(x + 36 * k, y, 14 * k, su) + line(x + 50 * k, y, x + 58 * k, y, MUTED, 1.4)
    return b + base(x + 58 * k, y - 12 * k, w, 24 * k, s, plain)


def ladder(x1, x2, y0, seq, dy=36, bw=70, plain=False, hide=(), pairs=PAIR):
    """펼친 DNA: 왼쪽 가닥의 염기 배열 seq와 상보적인 오른쪽 가닥. hide = {(가닥 1 또는 2, 순서): 글자}로 염기를 가린다."""
    ph, su = (('#ffffff', INK), ('#ffffff', INK)) if plain else (PHOS, SUGAR)
    n, hide = len(seq), dict(hide)
    b = line(x1, y0 - dy / 2, x1, y0 + (n - 1) * dy, MUTED, 1.4) + line(x2, y0, x2, y0 + (n - 1) * dy + dy / 2, MUTED, 1.4)
    for i, s in enumerate(seq):
        y = y0 + i * dy
        b += circle(x1, y - dy / 2, 5.5, ph[0], ph[1], 1.0) + pent(x1, y, 9.5, su)
        b += line(x1 + 9, y, x1 + 16, y, MUTED, 1.2) + base(x1 + 16, y - 10, bw, 20, hide.get((1, i), s), plain)
        b += circle(x2, y + dy / 2, 5.5, ph[0], ph[1], 1.0) + pent(x2, y, 9.5, su)
        b += line(x2 - 16, y, x2 - 9, y, MUTED, 1.2) + base(x2 - 16 - bw, y - 10, bw, 20, hide.get((2, i), pairs[s]), plain)
        b += line(x1 + 18 + bw, y, x2 - 18 - bw, y, INK, 1.0, '1.5 1.5')
    return b


def bead(x, y, k, r=9, plain=False, label=''):
    """아미노산 하나. k = 종류(0~5)"""
    f, s = ('#ffffff', INK) if plain else AA[k % len(AA)]
    return circle(x, y, r, f, s, 1.3) + (T(x, y + r * 0.42, label, r * 1.15, s, weight=700) if label else '')


def chain(pts, kinds, r=9, w=3, plain=False, labels=None):
    """아미노산 사슬: 구슬을 pts 순서로 잇는다. 이은 선 = 펩타이드 결합"""
    p = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    b = f'<polyline points="{p}" fill="none" stroke="{INK if plain else "#8a94a6"}" stroke-width="{w}" stroke-linejoin="round"/>'
    for i, ((x, y), k) in enumerate(zip(pts, kinds)):
        b += bead(x, y, k, r, plain, labels[i] if labels else '')
    return b
