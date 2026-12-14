// preview.py가 만든 build/preview.html을 PNG로 찍는다.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 700, height: 800 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + path.join(__dirname, 'build', 'preview.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(__dirname, 'build', 'preview.png'), fullPage: true });
  await b.close();
})();
