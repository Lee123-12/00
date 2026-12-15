// Usage: node blocks.js BOOK_DIR CODE
//   예) node ../tools/blocks.js . Ⅲ-4      (textbook/chemistry 에서)
//
// build/body.html 을 인쇄 모드·폭 680px(A4 본문 폭)로 열고, 단원 CODE의 맨 위 블록마다
// 단원 첫머리부터의 위치, 높이, 앞 블록과의 간격(CSS px)을 출력한다.
// 한 쪽의 본문 높이는 약 994px이다. 상자·그림·표·side·two는 쪽에서 나뉘지 않으므로,
// 쪽 끝에 남은 높이와 다음 블록 높이를 비교하면 어디를 줄이거나 옮길지 미리 계산할 수 있다.
// (문단은 줄 단위로 나뉜다. 위아래 2줄씩은 붙어 다닌다.)
const { chromium } = require('playwright');
const path = require('path');

const dir = path.resolve(process.argv[2] || '.');
const code = process.argv[3];
if (!code) {
  console.error('usage: node blocks.js BOOK_DIR CODE');
  process.exit(1);
}

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 680, height: 1000 } });
  await page.emulateMedia({ media: 'print' });
  await page.goto('file://' + path.join(dir, 'build', 'body.html'));
  await page.evaluate(() => document.fonts.ready);
  const rows = await page.evaluate((code) => {
    const head = [...document.querySelectorAll('.unit-head')]
      .find(e => e.textContent.includes('@@' + code + '@@'));
    if (!head) return null;
    const out = [];
    let prevBottom = null;
    for (let e = head; e; e = e.nextElementSibling) {
      if (e !== head && e.classList.contains('unit-head')) break;
      if (e.textContent.includes('@@sol@@')) break;
      const r = e.getBoundingClientRect();
      const top = r.top + window.scrollY;
      out.push({
        tag: e.tagName.toLowerCase() + (e.className ? '.' + e.className.split(' ').join('.') : ''),
        top, h: r.height, gap: prevBottom === null ? 0 : top - prevBottom,
        text: (e.textContent || '').replace(/\s+/g, ' ').slice(0, 36),
      });
      prevBottom = r.bottom + window.scrollY;
    }
    return out;
  }, code);
  await browser.close();
  if (!rows) {
    console.error('unit not found: ' + code);
    process.exit(1);
  }
  const start = rows[0].top;
  console.log('  top    h gap block                        text');
  for (const r of rows) {
    console.log(String(Math.round(r.top - start)).padStart(5), String(Math.round(r.h)).padStart(4),
      String(Math.round(r.gap)).padStart(3), r.tag.slice(0, 28).padEnd(28), r.text);
  }
})();
