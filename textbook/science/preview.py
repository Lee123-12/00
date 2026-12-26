#!/usr/bin/env python3
"""단원 그림 미리보기. 그림만 모아 한 장의 PNG로 찍는다.

    python3 preview.py s1_2_2_2                 # units/fig_s1_2_2_2.py의 모든 그림
    python3 preview.py s1_2_2_2 fig_nacl       # 고른 그림만
    python3 preview.py fossil                  # 그림 도구 모듈의 fig_* (도구를 모아 보기)
    → build/preview.html, build/preview.png
"""
import importlib
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
name = sys.argv[1]
mod = importlib.import_module(f'units.fig_{name}' if (HERE / 'units' / f'fig_{name}.py').exists() else name)
names = [n for n in dir(mod) if (n.startswith('fig_') or n == 'concept_map')
         and callable(getattr(mod, n)) and getattr(mod, n).__module__ == mod.__name__]
if len(sys.argv) > 2:
    names = [n for n in names if n in sys.argv[2:]]
body = ''.join(f'<div class="f"><div class="n">{n}</div>{getattr(mod, n)()}</div>' for n in names)
(HERE / 'build').mkdir(exist_ok=True)
(HERE / 'build' / 'preview.html').write_text(f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<style>body{{font-family:"Noto Sans CJK KR",sans-serif;margin:10px;width:680px}}
.f{{border:1px solid #ddd;margin:6px 0;padding:4px}} .n{{font-size:11px;color:#999}}
svg text{{font-family:"Noto Sans CJK KR",sans-serif}}</style></head><body>{body}</body></html>''', encoding='utf-8')
subprocess.run(['node', str(HERE / 'preview.js')], check=True)
print('build/preview.png:', ', '.join(names))
