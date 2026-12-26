#!/bin/sh
# 통합과학 자습서 전체 빌드: ./make.sh 1 (통합과학1) 또는 ./make.sh 2 (통합과학2)
# 한 번 출력해서 쪽수를 잰 다음, 차례에 쪽수를 넣어 다시 출력하고 책갈피를 넣는다.
set -e
cd "$(dirname "$0")"
book="${1:-1}"
rm -f build/pages.json
python3 build.py "$book"
node render.js build/first.pdf
python3 pages.py
python3 build.py "$book" --final
node render.js "${2:-out/science$book.pdf}"
python3 finish.py "$book" "${2:-out/science$book.pdf}"
