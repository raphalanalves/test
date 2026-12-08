// node render.js 1|2|3  → quadros do anúncio com o gancho G1, G2 ou G3
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const g = process.argv[2] || '1';
(async () => {
  const dir = path.join(__dirname, 'frames-g' + g); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', (e) => console.log('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'anuncio.html') + '?g=' + g); await p.waitForTimeout(2500);
  const dur = await p.evaluate(() => window.DUR); const n = Math.round(dur * 30);
  for (let i = 0; i < n; i++) { await p.evaluate((t) => render(t), i / 30);
    await p.screenshot({ path: path.join(dir, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 90 }); }
  await b.close(); console.log('g' + g, dur, n, 'quadros');
})();
