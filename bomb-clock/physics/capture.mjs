// Deterministic capture: node capture.mjs <scene> [--from a] [--to b] [--every n]
// Opens the built app in headless Chromium (SwiftShader WebGL), calls window.renderFrame(n) in order, saves PNGs + probes.
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import fs from 'node:fs'; import path from 'node:path';
const [, , scene = 's08', ...rest] = process.argv;
const arg = (k, d) => { const i = rest.indexOf(k); return i >= 0 ? +rest[i + 1] : d; };
const cues = JSON.parse(fs.readFileSync('/home/user/bomb-clock/analysis/cues.json', 'utf8'));
const sc = cues.scenes.find((s) => s.id === scene.toUpperCase());
const N = sc.end - sc.start;
const from = arg('--from', 0), to = arg('--to', N - 1), every = arg('--every', 1);
const out = path.join('/home/user/bomb-clock/physics/renders', scene.toUpperCase()); fs.mkdirSync(out, { recursive: true });
const browser = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
page.on('console', (m) => { if (m.type() === 'error') console.log('[page]', m.text()); });
page.on('pageerror', (e) => console.log('[pageerror]', e.message));
await page.goto(`http://127.0.0.1:5174/?scene=${scene}`);
await page.waitForFunction(() => window.physicsReady === true, null, { timeout: 120000 });
const probes = {};
const t0 = Date.now();
for (let n = from; n <= to; n++) {
  const pr = await page.evaluate((k) => window.renderFrame(k), n);
  if ((n - from) % every !== 0 && n !== to) continue;
  probes[n] = pr;
  const url = await page.evaluate(() => document.querySelector('canvas').toDataURL('image/png'));
  fs.writeFileSync(path.join(out, String(n).padStart(5, '0') + '.png'), Buffer.from(url.split(',')[1], 'base64'));
  if (n % 20 === 0) console.log(scene, n, '/', to, ((Date.now() - t0) / 1000 / (n - from + 1)).toFixed(2), 's/frame');
}
fs.writeFileSync(path.join(out, 'probe.json'), JSON.stringify(probes));
await browser.close();
console.log('captured', scene, from, '->', to);
