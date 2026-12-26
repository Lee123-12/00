// 마지막 줄에 한두 낱말(62px 미만)만 남는 문단을 찾는다. build/body.html을 만든 뒤 쓴다.
//   node shortlines.js
const { chromium } = require('playwright');
const path = require('path').join(__dirname, 'build', 'body.html');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 680, height: 994 } });
  await p.goto('file://' + path);
  await p.emulateMedia({ media: 'print' });
  await p.evaluate(() => document.fonts.ready);
  const out = await p.evaluate(() => {
    const res = [];
    let unit = '', sol = false;
    const els = document.querySelectorAll('.unit-head, .sol-unit, p, li, .tip');
    for (const el of els) {
      if (el.classList.contains('unit-head')) { unit = el.innerText.replace(/\s+/g, ' ').slice(0, 40); continue; }
      if (el.classList.contains('sol-unit')) { unit = '풀이 ' + el.innerText; sol = true; continue; }
      const r = document.createRange(); r.selectNodeContents(el);
      const rects = [...r.getClientRects()].filter(x => x.width > 0.5 && x.height > 6);
      if (rects.length < 2) continue;
      // 줄마다 묶기
      const lines = [];
      for (const x of rects) {
        const mid = (x.top + x.bottom) / 2;
        const l = lines.find(k => Math.abs(k.mid - mid) < 9);
        if (l) { l.l = Math.min(l.l, x.left); l.r = Math.max(l.r, x.right); }
        else lines.push({ mid, l: x.left, r: x.right });
      }
      if (lines.length < 2) continue;
      lines.sort((a, c) => a.mid - c.mid);
      const last = lines[lines.length - 1];
      const w = last.r - last.l;
      if (w < 62) res.push([unit, Math.round(w), lines.length, el.innerText.replace(/\s+/g, ' ').slice(-70)]);
    }
    return res;
  });
  for (const r of out) console.log(r.join(' | '));
  console.log(out.length);
  await b.close();
})();
