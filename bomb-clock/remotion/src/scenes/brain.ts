// A side-view brain as one continuous pen-plotter line (lemo pen-plotter grammar): outline, a self-avoiding meander for the
// folds, the cerebellum with its folia and the brain stem. Deterministic (seeded); local box 1000 x 700, front to the left.
import { mulberry32 } from '../lib/rand';

type Pt = [number, number];
const catmull = (ctrl: Pt[], per = 10): Pt[] => {
  const out: Pt[] = []; const n = ctrl.length;
  for (let i = 0; i < n; i++) {
    const p0 = ctrl[(i - 1 + n) % n], p1 = ctrl[i], p2 = ctrl[(i + 1) % n], p3 = ctrl[(i + 2) % n];
    for (let k = 0; k < per; k++) {
      const t = k / per, t2 = t * t, t3 = t2 * t;
      out.push([0, 1].map((j) => 0.5 * (2 * p1[j] + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3)) as Pt);
    }
  }
  return out;
};
// cerebrum outline, clockwise from the frontal base
export const OUTLINE: Pt[] = catmull([
  [170, 440], [95, 345], [120, 215], [215, 115], [360, 62], [530, 48], [690, 70], [820, 130], [915, 225], [968, 335],
  [962, 430], [900, 478], [800, 482], [700, 470], [590, 515], [470, 535], [345, 520], [255, 485],
], 12);
export const OCC_X = 742;                                  // parieto-occipital boundary (local x), the back of the brain
const inPoly = (p: Pt, poly: Pt[]) => {
  let c = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i], [xj, yj] = poly[j];
    if (((yi > p[1]) !== (yj > p[1])) && p[0] < ((xj - xi) * (p[1] - yi)) / (yj - yi) + xi) c = !c;
  }
  return c;
};
const distPoly = (p: Pt, poly: Pt[]) => { let d = 1e9; for (const q of poly) d = Math.min(d, Math.hypot(p[0] - q[0], p[1] - q[1])); return d; };
let cache: { path: Pt[]; len: number; cum: number[] } | null = null;
export const brainPath = () => {
  if (cache) return cache;
  const r = mulberry32(1035);
  const path: Pt[] = [];
  // brain stem, up into the base of the outline
  for (let y = 700; y >= 520; y -= 12) path.push([668 - (700 - y) * 0.08, y]);
  const startIdx = OUTLINE.findIndex(([x, y]) => x < 700 && x > 560 && y > 470);
  const ol = [...OUTLINE.slice(startIdx), ...OUTLINE.slice(0, startIdx + 1)];
  path.push(...ol);
  // the folds: a self-avoiding meander that wanders the whole cerebrum; when it boxes itself in, the pen runs straight
  // to the nearest open spot and carries on (one continuous line, as a plotter would draw it)
  const walk: Pt[] = [];
  const STEP = 7, GAP = 15;
  const near = (q: Pt, gap: number) => { for (let i = 0; i < walk.length - 4; i++) if (Math.hypot(walk[i][0] - q[0], walk[i][1] - q[1]) < gap) return true; return false; };
  const ok = (q: Pt) => inPoly(q, OUTLINE) && distPoly(q, OUTLINE) > 16 && !near(q, GAP);
  const grid: Pt[] = [];
  for (let gy = 70; gy < 540; gy += 16) for (let gx = 110; gx < 970; gx += 16) if (inPoly([gx, gy], OUTLINE) && distPoly([gx, gy], OUTLINE) > 22) grid.push([gx, gy]);
  let p: Pt = [600, 470], h = -2.2;
  walk.push(p);
  for (let s = 0, jumps = 0; s < 2200 && jumps < 90; s++) {
    const curl = 0.16 * Math.sin(s * 0.06 + 1.3) + (r() - 0.5) * 0.42;
    let moved = false;
    for (const da of [curl, curl + 0.4, curl - 0.4, 0.8, -0.8, 1.25, -1.25, 1.75, -1.75]) {
      const q: Pt = [p[0] + STEP * Math.cos(h + da), p[1] + STEP * Math.sin(h + da)];
      if (ok(q)) { h += da; p = q; walk.push(q); moved = true; break; }
    }
    if (moved) continue;
    // stuck: run to the nearest open grid point
    let best: Pt | null = null, bd = 1e9;
    for (const g of grid) {
      const d = Math.hypot(g[0] - p[0], g[1] - p[1]);
      if (d < bd && !near(g, GAP * 1.5)) { bd = d; best = g; }
    }
    if (!best) break;
    jumps++;
    const n = Math.max(1, Math.ceil(bd / STEP));
    const from = p;
    for (let k = 1; k <= n; k++) walk.push([from[0] + ((best[0] - from[0]) * k) / n, from[1] + ((best[1] - from[1]) * k) / n]);
    p = best; h = r() * Math.PI * 2;
  }
  path.push(...walk);
  // over to the cerebellum: a small lobe under the occipital with horizontal folia
  const cx = 815, cy = 552, rx = 118, ry = 72;
  const last = path[path.length - 1];
  path.push([last[0], last[1]], [cx - rx, cy]);
  for (let k = 0; k <= 40; k++) { const a = Math.PI + (k / 40) * Math.PI * 2; path.push([cx + rx * Math.cos(a), cy + ry * Math.sin(a) * (Math.sin(a) > 0 ? 1 : 0.8)]); }
  for (let i = 0; i < 5; i++) {
    const yy = cy - ry * 0.55 + i * ry * 0.3, half = rx * Math.sqrt(Math.max(0, 1 - Math.pow((yy - cy) / ry, 2))) * 0.86;
    const dir = i % 2 === 0 ? 1 : -1;
    for (let k = 0; k <= 10; k++) { const u = k / 10; path.push([cx - dir * half + dir * 2 * half * u, yy + 3 * Math.sin(u * 9 + i)]); }
  }
  // and down the other side of the stem
  for (let y = 560; y <= 700; y += 14) path.push([706 - (700 - y) * 0.05, y]);
  const cum = [0];
  for (let i = 1; i < path.length; i++) cum.push(cum[i - 1] + Math.hypot(path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]));
  cache = { path, len: cum[cum.length - 1], cum };
  return cache;
};
export const occipitalPoly = (): Pt[] => {
  // the outline from the top boundary round the back to the bottom boundary, closed by a wavy sulcus line
  const pts = OUTLINE.filter(([x]) => x >= OCC_X);
  const top = pts.reduce((a, b) => (a[1] < b[1] ? a : b)), bot = pts.reduce((a, b) => (a[1] > b[1] ? a : b));
  const sulcus: Pt[] = [];
  for (let k = 0; k <= 12; k++) { const u = k / 12; sulcus.push([OCC_X - 10 + 14 * Math.sin(u * 7), bot[1] + (top[1] - bot[1]) * u]); }
  return [...pts, ...sulcus];
};
