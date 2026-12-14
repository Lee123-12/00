"""단원 원고를 쓸 때 쓰는 HTML 도구 (상자, 수식, 보기, 문제, 풀이)."""


class Unit:
    """단원 하나. 그림 번호는 단원마다 1부터 다시 센다."""

    def __init__(self):
        self.n = 0

    def fig(self, svg, caption):
        self.n += 1
        return f'<figure>{svg}<figcaption><b>그림 {self.n}</b> {caption}</figcaption></figure>'


def frac(a, b):
    return f'<span class="frac"><span>{a}</span><span>{b}</span></span>'


def box(kind, tag, body, title=''):
    t = f'<span class="title">{title}</span>' if title else ''
    return f'<div class="box {kind}"><span class="tag">{tag}</span>{t}{body}</div>'


def mis(*items):
    body = ''.join(f'<div class="item"><span class="wrong">✗ {w}</span><span class="right">✓ {r}</span> {e}</div>'
                   for w, r, e in items)
    return box('mis', '오개념 바로잡기', body)


def bogi(items, choices, head='보 기'):
    """보기 상자와 선택지. head=None이면 머리글 없는 상자(대화 문제 등)"""
    li = '<br>'.join(items)
    ch = ''.join(f'<span>{c}</span>' for c in choices)
    h = f'<div class="h">{head}</div>' if head else ''
    return f'<div class="bogi">{h}{li}</div><div class="choices">{ch}</div>'


def prob(n, kind, body):
    return f'<div class="prob"><span class="num">{n}</span><span class="kind">{kind}</span> {body}</div>'


def sol(name, ans, body):
    return f'<div class="sol"><span class="head">{name}</span><span class="ans">{ans}</span><div>{body}</div></div>'


def sec(n, title, first=False):
    return f'<h2 class="sec{"" if first else " page-break"}"><span class="n">{n}</span>{title}</h2>'


def two(*boxes):
    return '<div class="two-ex">' + ''.join(boxes) + '</div>'


def side(figure, text):
    """그림을 왼쪽에, 글(보기 등)을 오른쪽에 나란히 놓는다. 문제의 높이를 줄일 때 쓴다."""
    return f'<div class="side"><div class="side-fig">{figure}</div><div class="side-txt">{text}</div></div>'


CH5 = ['① ㄱ', '② ㄴ', '③ ㄱ, ㄷ', '④ ㄴ, ㄷ', '⑤ ㄱ, ㄴ, ㄷ']

# 자주 쓰는 기호
v0 = '<i>v</i><sub>0</sub>'
V, A, S, Tt, F, M, G = '<i>v</i>', '<i>a</i>', '<i>s</i>', '<i>t</i>', '<i>F</i>', '<i>m</i>', '<i>g</i>'
R, TAU, W, N = '<i>r</i>', '<i>τ</i>', '<i>W</i>', '<i>N</i>'
HALF = frac('1', '2')


def unit_open(code, goals, concept=''):
    """단원 첫머리: 단원 번호·제목, 학습 목표, 관련 성취기준(원문). 단원은 항상 새 쪽에서 시작."""
    from curriculum import find
    roman, ptitle, (_, title, std, text, _) = find(code)
    gl = ''.join(f'<li>{g}</li>' for g in goals)
    return (f'<div class="unit-head page-break"><span class="marker">@@{code}@@</span>'
            f'<div class="no">{roman}. {ptitle}</div><h1><span class="code">{code}</span>{title}</h1></div>'
            + box('goal', '학습 목표', f'<ul>{gl}</ul><p class="std"><b>성취기준 [{std}]</b> {text}</p>')
            + concept)
