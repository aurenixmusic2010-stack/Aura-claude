// Render a pass as a PNG sequence named NNNNN.png (5 digits, the frame number).
//   node tools/render_pass.mjs Layers out/pass1 [from] [to] [concurrency]      pass 1: tone | solid | objects panels
//   node tools/render_pass.mjs BombClock out/master [from] [to] [concurrency]  pass 2: the riso print (the master)
//   node tools/render_pass.mjs BombClock out/master --stale [concurrency]      resumable: only frames whose print is missing
//                                                                              or older than its pass-1 frame
import path from 'node:path';
import fs from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(path.resolve('remotion/package.json'));
const { bundle } = require('@remotion/bundler');
const { renderFrames, selectComposition } = require('@remotion/renderer');
const args = process.argv.slice(2);
const stale = args.includes('--stale');
const pos = args.filter((a) => a !== '--stale');
const [id, out] = pos;
const root = path.resolve('.');
const pad5 = (n) => String(n).padStart(5, '0');
const serveUrl = await bundle({ entryPoint: path.join(root, 'remotion/src/index.ts'), publicDir: path.join(root, 'remotion/public') });
const chromiumOptions = id === 'BombClock' ? { gl: 'swangle' } : {};
const composition = await selectComposition({ serveUrl, id, chromiumOptions });
const N = composition.durationInFrames;
fs.mkdirSync(path.join(root, out), { recursive: true });

let runs, conc;
if (stale) {
  conc = Number(pos[2] ?? '2');
  runs = []; let a = null;
  for (let f = 0; f < N; f++) {
    const o = path.join(root, out, `${pad5(f)}.png`), i = path.join(root, 'out/pass1', `${pad5(f)}.png`);
    const need = !fs.existsSync(o) || fs.statSync(o).size === 0 || (fs.existsSync(i) && fs.statSync(o).mtimeMs < fs.statSync(i).mtimeMs);
    if (need && a === null) a = f;
    if (!need && a !== null) { runs.push([a, f - 1]); a = null; }
  }
  if (a !== null) runs.push([a, N - 1]);
  console.log(`${id}: ${runs.reduce((s, [x, y]) => s + y - x + 1, 0)} stale frames in ${runs.length} runs`);
} else {
  const from = Number(pos[2] ?? '0'), to = pos[3] === undefined || pos[3] === '' ? N - 1 : Number(pos[3]);
  conc = Number(pos[4] ?? '3');
  runs = [[from, to]];
}
const t0 = Date.now();
let total = 0;
for (const [x, y] of runs) {
  let done = 0;
  await renderFrames({
    serveUrl, composition, outputDir: path.join(root, out), imageFormat: 'png', concurrency: conc, chromiumOptions,
    // Remotion pads [frame] to the digit count of the range's last frame: prefix zeros up to 5 digits
    frameRange: [x, y], imageSequencePattern: `${'0'.repeat(5 - String(y).length)}[frame].[ext]`, timeoutInMilliseconds: 240000,
    onStart: () => {}, onFrameUpdate: (n) => {
      done = n;
      if (n % 50 === 0) console.log(`${id}: run ${x}-${y}: ${n}/${y - x + 1}, ${((Date.now() - t0) / 1000 / (total + n)).toFixed(2)} s/frame`);
    },
  });
  total += y - x + 1;
}
console.log(`${id}: done ${total} frames in ${((Date.now() - t0) / 60000).toFixed(1)} min`);
