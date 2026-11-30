// Renderiza o anúncio quadro a quadro: node render.js reel|story
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const modo = process.argv[2] || 'reel';
(async () => {
  const dir = path.join(__dirname, 'frames-' + modo); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', (e) => console.log('ERR', e.message));
  await p.goto('file://' + path.join(__dirname, 'anuncio.html') + (modo === 'story' ? '?story' : ''));
  await p.waitForTimeout(2500);
  const dur = await p.evaluate(() => window.DUR); const fps = 30; const n = Math.round(dur * fps);
  for (let i = 0; i < n; i++) {
    await p.evaluate((t) => render(t), i / fps);
    await p.screenshot({ path: path.join(dir, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 90 });
  }
  await b.close(); console.log(modo, n, 'quadros');
})();
