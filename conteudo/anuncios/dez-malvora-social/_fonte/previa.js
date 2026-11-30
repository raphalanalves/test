const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [m, ts] of [['reel', [0, 2.5, 6.5, 9.5, 12.9, 17, 22.5, 27, 30]], ['story', [0, 6, 8.9, 12, 15.2]]]) {
    await p.goto('file://' + path.join(__dirname, 'anuncio.html') + (m === 'story' ? '?story' : '')); await p.waitForTimeout(1500);
    for (const t of ts) { await p.evaluate((x) => render(x), t); await p.screenshot({ path: path.join(__dirname, `p-${m}-${t}.jpg`), type: 'jpeg', quality: 70 }); }
  }
  await b.close();
})();
