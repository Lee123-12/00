// build/cover.html, build/body.html → PDF 한 권으로 합치기
// 사용법: python3 build.py 1 && node render.js 출력경로.pdf
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const here = __dirname;
const book = JSON.parse(fs.readFileSync(path.join(here, 'build', 'book.json'), 'utf8'));
const out = process.argv[2] || path.join(here, 'out', 'preview.pdf');

const footer = `<div style="width:100%; font-size:8px; color:#8a94a6; padding:0 15mm;
  display:flex; justify-content:space-between; font-family:'Noto Sans CJK KR', sans-serif;">
  <span>${book.footer}</span><span class="pageNumber"></span></div>`;

(async () => {
  fs.mkdirSync(path.dirname(out), { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage();

  async function pdf(file, dest, opts) {
    await page.goto('file://' + path.join(here, 'build', file));
    await page.evaluate(() => document.fonts.ready);
    await page.pdf({ path: dest, format: 'A4', printBackground: true, ...opts });
  }

  const coverPdf = path.join(here, 'build', 'cover.pdf');
  const bodyPdf = path.join(here, 'build', 'body.pdf');
  await pdf('cover.html', coverPdf, { margin: { top: 0, bottom: 0, left: 0, right: 0 } });
  await pdf('body.html', bodyPdf, {
    margin: { top: '16mm', bottom: '18mm', left: '15mm', right: '15mm' },
    displayHeaderFooter: true, headerTemplate: '<div></div>', footerTemplate: footer,
  });
  await browser.close();
  execFileSync('pdfunite', [coverPdf, bodyPdf, out]);
  console.log('wrote', out);
})();
