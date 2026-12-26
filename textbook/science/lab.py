"""실험 기구 그림: 비커, 뚜껑 있는 유리병, 시험관, 칼, 기포.

좌표는 기구의 가운데 x와 윗변(또는 바닥) y로 받는다. 액체 색은 fill로 준다.
"""
import random

from draw import GRAY, INK, _gid, circle, ellipse, line, path, poly, rect

GLASS = '#5b6578'
WATER = '#d8ebfb'
PINK = '#f6b3cf'          # 페놀프탈레인이 붉게 변한 색


def beaker(cx, top, w=120, h=90, level=0.7, fill=WATER, spout=True):
    """비커. level = 액체 높이의 비율(0이면 빈 비커). 돌려주는 값: (그림, 액체 윗면의 y)"""
    x0, x1, bot = cx - w / 2, cx + w / 2, top + h
    y = bot - h * level
    b = ''
    if level > 0:
        b += path(f'M{x0 + 1.5},{y} H{x1 - 1.5} V{bot - 8} q0,7 -7,7 H{x0 + 8.5} q-7,0 -7,-7Z', fill, 'none', 0)
        b += line(x0 + 1.5, y, x1 - 1.5, y, '#8fb6dc', 1.2)
    lip = 'q-5,-1 -7,-5' if spout else ''
    b += path(f'M{x0},{top} V{bot - 8} q0,8 8,8 H{x1 - 8} q8,0 8,-8 V{top}', 'none', GLASS, 1.8)
    if spout:
        b += path(f'M{x0},{top} {lip}', 'none', GLASS, 1.8) + line(x1, top, x1 + 4, top - 3, GLASS, 1.8)
    return b, y


def jar(cx, top, w=74, h=84, content='', cap='#8a94a6'):
    """뚜껑 있는 유리병. content = 병 안에 그릴 것(이미 병 안쪽 좌표로 그린 SVG)"""
    x0, x1, bot = cx - w / 2, cx + w / 2, top + h
    d = (f'M{x0 + 12},{top + 10} q0,7 -7,10 q-5,2 -5,9 V{bot - 8} q0,8 8,8 H{x1 - 8} q8,0 8,-8 V{top + 29} q0,-7 -5,-9 q-7,-3 -7,-10Z')
    g = _gid('jar')
    return (f'<clipPath id="{g}"><path d="{d}"/></clipPath>' + path(d, '#fbfdff', 'none', 0) + f'<g clip-path="url(#{g})">{content}</g>'
            + path(d, 'none', GLASS, 1.8) + rect(cx - w / 2 + 8, top, w - 16, 11, cap, GLASS, 3, 1.2))


def tube(cx, top, w=24, h=90, level=0.5, fill=WATER):
    """시험관"""
    r, bot = w / 2, top + h
    y = bot - (h - 4) * level
    b = ''
    if level > 0:
        b += path(f'M{cx - r + 1},{y} H{cx + r - 1} V{bot - r} a{r - 1},{r - 1} 0 0 1 {-(w - 2)},0Z', fill, 'none', 0)
        b += line(cx - r + 1, y, cx + r - 1, y, '#8fb6dc', 1)
    return b + path(f'M{cx - r},{top} V{bot - r} a{r},{r} 0 0 0 {w},0 V{top}', 'none', GLASS, 1.7) + line(cx - r - 3, top, cx + r + 3, top, GLASS, 2)


def bubbles(x, y, w, h, n, seed=1, r=(1.4, 3.2), color='#ffffff', ln='#7da6cf'):
    """기포: 네모 (x, y, w, h) 안에 n개"""
    rnd = random.Random(seed)
    return ''.join(circle(round(x + rnd.random() * w, 1), round(y + rnd.random() * h, 1), round(rnd.uniform(*r), 1), color, ln, 0.8) for _ in range(n))


def knife(x, y, s=1.0):
    """칼. (x, y) = 칼날 끝의 아래쪽. 손잡이는 오른쪽 위로 눕는다."""
    P = [(x, y), (x + 62 * s, y - 16 * s), (x + 65 * s, y - 27 * s), (x + 8 * s, y - 13 * s)]
    Q = [(x + 62 * s, y - 15 * s), (x + 98 * s, y - 25 * s), (x + 100 * s, y - 36 * s), (x + 65 * s, y - 28 * s)]
    return poly(P, '#e3e8ef', GLASS, 1.2) + poly(Q, '#6b4a36', INK, 1)


def flame(cx, y, h=26, c1='#c9a0ea', c2='#f3e4ff'):
    """불꽃 (칼륨이 탈 때의 보라색 불꽃 등). y = 아래 끝"""
    w = h * 0.42
    return (path(f'M{cx},{y} C{cx - w * 1.6},{y - h * 0.25} {cx - w * 0.6},{y - h * 0.6} {cx},{y - h} C{cx + w * 0.6},{y - h * 0.6} {cx + w * 1.6},{y - h * 0.25} {cx},{y}Z', c1, '#8a5bc0', 1)
            + path(f'M{cx},{y - 2} C{cx - w * 0.7},{y - h * 0.2} {cx - w * 0.3},{y - h * 0.4} {cx},{y - h * 0.6} C{cx + w * 0.3},{y - h * 0.4} {cx + w * 0.7},{y - h * 0.2} {cx},{y - 2}Z', c2, 'none', 0))


__all__ = ['GLASS', 'WATER', 'PINK', 'beaker', 'jar', 'tube', 'bubbles', 'knife', 'flame', 'GRAY', 'ellipse']
