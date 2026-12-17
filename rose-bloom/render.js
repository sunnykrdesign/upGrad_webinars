const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [,, mode, out, ss] = process.argv; // mode: "test" or "all"
  const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 400, height: 700 } });
  page.on('console', m => console.log('console:', m.text()));
  page.on('pageerror', e => console.log('pageerror:', e.message));
  await page.goto(`http://localhost:8765/index.html?ss=${ss||1}&t=0`);
  await page.waitForFunction('window.READY === true', null, { timeout: 120000 });
  console.log('count', await page.evaluate('window.TEXT_COUNT'));
  fs.mkdirSync(out, { recursive: true });
  const times = mode === 'all' ? Array.from({ length: 480 }, (_, i) => i / 30) : mode.split(',').map(Number);
  const t0 = Date.now();
  for (let i = 0; i < times.length; i++) {
    const data = await page.evaluate((t) => { window.renderAt(t); return document.querySelector('canvas').toDataURL('image/jpeg', 0.95); }, times[i]);
    const name = mode === 'all' ? `f${String(i).padStart(4, '0')}.jpg` : `t${times[i]}.jpg`;
    fs.writeFileSync(`${out}/${name}`, Buffer.from(data.split(',')[1], 'base64'));
    if (i % 30 === 0) console.log('frame', i, ((Date.now() - t0) / 1000).toFixed(1) + 's');
  }
  await browser.close();
})();
