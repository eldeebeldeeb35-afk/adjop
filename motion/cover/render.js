const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1.5 });
  await p.goto('file://' + __dirname + '/cover.html' + (process.argv[3] ? '?sub=' + encodeURIComponent(process.argv[3]) : '')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: process.argv[2] || 'cover.png' }); await b.close();
})();
