// Render chosen frames through both passes: Layers -> out/pass1/NNNNN.png, then BombClock (riso print) -> out/lookdev/print_NNNNN.png
//   node tools/stills.mjs 195 340 430 ...        (run from the project root; serve.mjs must be up on :8787)
import path from 'node:path';
import { createRequire } from 'node:module';
const require = createRequire(path.resolve('remotion/package.json'));
const { bundle } = require('@remotion/bundler');
const { renderStill, selectComposition } = require('@remotion/renderer');
const frames = process.argv.slice(2).map(Number);
const root = path.resolve('.');
const serveUrl = await bundle({ entryPoint: path.join(root, 'remotion/src/index.ts'), publicDir: path.join(root, 'remotion/public') });
const pad = (n) => String(n).padStart(5, '0');
const layers = await selectComposition({ serveUrl, id: 'Layers' });
const print = await selectComposition({ serveUrl, id: 'BombClock', chromiumOptions: { gl: 'swangle' } });
for (const f of frames) {
  const t0 = Date.now();
  await renderStill({ serveUrl, composition: layers, frame: f, output: path.join(root, `out/pass1/${pad(f)}.png`), imageFormat: 'png', timeoutInMilliseconds: 120000 });
  const t1 = Date.now();
  await renderStill({ serveUrl, composition: print, frame: f, output: path.join(root, `out/lookdev/print_${pad(f)}.png`), imageFormat: 'png', chromiumOptions: { gl: 'swangle' }, timeoutInMilliseconds: 180000 });
  console.log(`frame ${f}: pass1 ${((t1 - t0) / 1000).toFixed(1)} s, print ${((Date.now() - t1) / 1000).toFixed(1)} s`);
}
