#!/bin/sh
# 화학 자습서 전체 빌드: 한 번 출력해서 쪽수를 잰 다음, 차례에 쪽수를 넣어 다시 출력한다.
set -e
cd "$(dirname "$0")"
rm -f build/pages.json
python3 build.py
node render.js
python3 pages.py
python3 build.py
node render.js "${1:-out/chemistry.pdf}"
