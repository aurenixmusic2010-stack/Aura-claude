// Shared pieces for the scenes: pixel sprites, thermal receipts, hand-drawn marks on twos, luggage tag, graph paper.
import React from 'react';
import { Img } from 'remotion';
import { C, F, T, SERVER, tint } from '../tokens';
import { Layer } from './base';
import { clamp, onTwos } from '../lib/motion';
import { mulberry32 } from '../lib/rand';
import nukeBlip from '../data/sheet_nuke-blip.json';
import leafStorm from '../data/sheet_leaf-storm.json';
import heavyLanding from '../data/sheet_heavy-landing.json';
import poof from '../data/sheet_poof.json';
import respawnBeam from '../data/sheet_respawn-beam.json';
import timeStop from '../data/sheet_time-stop.json';
import frozenDisc from '../data/sheet_frozen-disc.json';
import exclamation from '../data/sheet_exclamation.json';

// ------------------------------------------------------------------ pixelfx sprites (nearest-neighbour, whole-number scale only)
type SheetJson = { frames: { frame: { x: number; y: number; w: number; h: number } }[]; meta: { image: string; size: { w: number; h: number }; pixelfx: { pivot: number[]; loop: boolean } } };
const sheet = (json: unknown, dir: string) => ({ json: json as SheetJson, dir: `pixelfx/sheets/${dir}` });
export const SHEETS = {
  'nuke-blip': sheet(nukeBlip, 'explosions/nuke-blip'),
  'leaf-storm': sheet(leafStorm, 'nature/leaf-storm'),
  'heavy-landing': sheet(heavyLanding, 'impacts/heavy-landing'),
  poof: sheet(poof, 'spawn/poof'),
  'respawn-beam': sheet(respawnBeam, 'spawn/respawn-beam'),
  'time-stop': sheet(timeStop, 'arcane/time-stop'),
  'frozen-disc': sheet(frozenDisc, 'status/frozen-disc'),
  exclamation: sheet(exclamation, 'ui/exclamation'),
};
export type SheetId = keyof typeof SHEETS;
export const sheetFrames = (id: SheetId) => SHEETS[id].json.frames.length;

/** A pixelfx sheet drawn in the solid layer (inks print flat, never screened), pivot placed at (x, y). */
export const Sprite: React.FC<{ layer: Layer; id: SheetId; f: number; start: number; x: number; y: number; scale: number; opacity?: number; loop?: boolean; anchor?: [number, number]; maxFrames?: number }> = ({ layer, id, f, start, x, y, scale, opacity = 1, loop, anchor, maxFrames }) => {
  if (layer !== 'solid') return null;
  const t = f - start;
  if (t < 0 || (maxFrames !== undefined && t >= maxFrames)) return null;
  const sh = SHEETS[id];
  const n = sh.json.frames.length;
  let i = t;
  if (i >= n) { if (!loop) return null; i = i % n; }
  const fr = sh.json.frames[i].frame;
  const [px, py] = anchor ?? sh.json.meta.pixelfx.pivot;
  const s = Math.max(1, Math.round(scale));
  const W = sh.json.meta.size.w, H = sh.json.meta.size.h;
  return (
    <div style={{ position: 'absolute', left: Math.round(x - px * s), top: Math.round(y - py * s), width: fr.w * s, height: fr.h * s, overflow: 'hidden', opacity }}>
      <Img src={`${SERVER}/${sh.dir}/${sh.json.meta.image}`} style={{ position: 'absolute', left: -fr.x * s, top: -fr.y * s, width: W * s, height: H * s, maxWidth: 'none', imageRendering: 'pixelated' }} />
    </div>
  );
};

// ------------------------------------------------------------------ thermal receipt (T-RECEIPT on THERMAL paper)
export type ReceiptLine = { text: string; amber?: boolean };
export const RECEIPT = { w: 575, padT: 30, padB: 34, padX: 28, lineH: 46 };
export const receiptHeight = (n: number) => RECEIPT.padT + n * RECEIPT.lineH + RECEIPT.padB;
export const CELL_RECEIPT = (born: string, level: string, status: string, keep = true): ReceiptLine[] => [
  { text: 'CELL BIRTH RECEIPT' },
  { text: '------------------------' },
  { text: 'CELL ......... #000001' },
  { text: `BORN ......... ${born}` },
  { text: `C-14 LEVEL ... ${level}` },
  { text: `STATUS ....... ${status}`, amber: true },
  { text: '------------------------' },
  ...(keep ? [{ text: 'KEEP FOR YOUR RECORDS' }] : []),
];
const zigzag = (w: number, h: number, seed: number) => {
  const r = mulberry32(seed);
  const pts = [`0px 0px`, `${w}px 0px`];
  for (let x = w; x >= 0; x -= 11) pts.push(`${x}px ${h - (Math.round(x / 11) % 2 ? 0 : 5 + r() * 2)}px`);
  return `polygon(${pts.join(', ')})`;
};
/**
 * Receipt, top-centre at (x, y). Lines print one by one from `start` (`perLine` frames apart), the paper feeding
 * down as each line prints (shotcraft document-typewriter-reveal, line-printer variant). `faint` 0..1 starves the print,
 * `status` controls the AMBER STATUS line (1 = amber, 0 = hidden, -1 = gone grey).
 */
export const Receipt: React.FC<{
  lines: ReceiptLine[]; f: number; start: number; perLine?: number; x: number; y: number; scale?: number; rot?: number;
  faint?: number; seed?: number; example?: boolean; status?: number; printed?: boolean; shadow?: number; curl?: number;
  stutter?: (i: number) => number;
}> = ({ lines, f, start, perLine = 2.4, x, y, scale = 1, rot = 0, faint = 0, seed = 1, example, status = 1, printed, shadow = 1, curl = 0, stutter }) => {
  const n = lines.length;
  const lineAt = (i: number) => start + (stutter ? stutter(i) : i * perLine);
  const fed = printed ? n : clamp(n * 0) + lines.filter((_, i) => f >= lineAt(i)).length;
  if (!printed && f < lineAt(0)) return null;
  // paper feeds smoothly: grows toward the next line over its print time
  let feed = fed;
  if (!printed && fed < n) { const a = lineAt(fed - 1), b = lineAt(fed); feed = fed - 1 + clamp((f - a) / Math.max(1, b - a)); }
  const h = RECEIPT.padT + Math.max(0.6, feed) * RECEIPT.lineH + RECEIPT.padB;
  const id = `rcpt-${seed}`;
  const ink = 0.85 * (1 - 0.45 * faint);
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: 0, height: 0 }}>
      <div style={{ position: 'absolute', left: -RECEIPT.w / 2, top: 0, width: RECEIPT.w, height: h, transformOrigin: '50% 0%', transform: `rotate(${rot}deg) scale(${scale})` }}>
        <svg width="0" height="0" style={{ position: 'absolute' }}>
          <filter id={id} x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.011 0.16" numOctaves="2" seed={seed} result="n" />
            <feColorMatrix in="n" type="matrix" values={`0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -3.4 ${(2.7 - 1.7 * faint).toFixed(3)}`} result="m" />
            <feComposite in="SourceGraphic" in2="m" operator="in" />
          </filter>
        </svg>
        {/* paper with a serrated tear at the bottom, a soft shadow and a faint curl at the edges */}
        <div style={{ position: 'absolute', inset: 0, filter: shadow > 0 ? `drop-shadow(0 ${12 * shadow}px ${18 * shadow}px rgba(22,19,15,${0.26 * shadow}))` : undefined }}>
          <div style={{ position: 'absolute', inset: 0, background: C.THERMAL, clipPath: zigzag(RECEIPT.w, h, seed),
            backgroundImage: `linear-gradient(to right, rgba(22,19,15,${0.07 + 0.1 * curl}) 0px, rgba(22,19,15,0) 26px, rgba(22,19,15,0) ${RECEIPT.w - 30}px, rgba(22,19,15,${0.06 + 0.12 * curl}) ${RECEIPT.w}px)` }} />
        </div>
        {example && <div style={{ position: 'absolute', right: 14, top: 8, ...T.FOOT, fontSize: 22 }}>example</div>}
        <div style={{ position: 'absolute', left: RECEIPT.padX, top: RECEIPT.padT, right: RECEIPT.padX, filter: faint > 0 ? `url(#${id})` : undefined,
          WebkitMaskImage: 'linear-gradient(to right, black 72%, rgba(0,0,0,0.62) 100%)', maskImage: 'linear-gradient(to right, black 72%, rgba(0,0,0,0.62) 100%)' }}>
          {lines.map((l, i) => {
            const t0 = lineAt(i);
            if (!printed && f < t0) return null;
            const wipe = printed ? 1 : clamp((f - t0 + 1) / 2);
            const isStatus = !!l.amber;
            if (isStatus && status === 0) return <div key={i} style={{ height: RECEIPT.lineH }} />;
            const color = isStatus ? (status < 0 ? C.INK : C.AMBER) : C.INK;
            const op = isStatus ? (status < 0 ? 0.3 : 0.92 * (1 - 0.5 * faint)) : ink;
            return (
              <div key={i} style={{ height: RECEIPT.lineH, lineHeight: `${RECEIPT.lineH}px`, whiteSpace: 'pre', overflow: 'hidden', width: `${wipe * 100}%`,
                fontFamily: F.receipt, fontSize: 34, color, opacity: op }}>{l.text}</div>
            );
          })}
        </div>
        {/* print banding: faint horizontal lines from the print head */}
        <div style={{ position: 'absolute', left: 0, right: 0, top: 0, bottom: 0, clipPath: zigzag(RECEIPT.w, h, seed), mixBlendMode: 'multiply',
          backgroundImage: 'repeating-linear-gradient(0deg, rgba(22,19,15,0.035) 0px, rgba(22,19,15,0.035) 1px, rgba(0,0,0,0) 1px, rgba(0,0,0,0) 4px)' }} />
      </div>
    </div>
  );
};

// ------------------------------------------------------------------ hand-drawn marks: on twos, the line boils (redrawn with a tremble each drawing)
const boil = (seed: number, f: number, start: number) => mulberry32(seed * 7919 + Math.floor((f - start) / 2) * 104729);
const smoothPath = (pts: [number, number][]) => {
  if (pts.length < 2) return '';
  let d = `M ${pts[0][0].toFixed(1)} ${pts[0][1].toFixed(1)}`;
  for (let i = 1; i < pts.length - 1; i++) {
    const mx = (pts[i][0] + pts[i + 1][0]) / 2, my = (pts[i][1] + pts[i + 1][1]) / 2;
    d += ` Q ${pts[i][0].toFixed(1)} ${pts[i][1].toFixed(1)} ${mx.toFixed(1)} ${my.toFixed(1)}`;
  }
  const l = pts[pts.length - 1];
  return d + ` L ${l[0].toFixed(1)} ${l[1].toFixed(1)}`;
};
/** A marker ring: 1.08 turns that do not close cleanly, drawn on twos over `draw` frames, then it keeps boiling. */
export const HandCircle: React.FC<{ layer: Layer; f: number; start: number; cx: number; cy: number; rx: number; ry: number; draw?: number; color?: string; width?: number; seed?: number; rot?: number; end?: number; turns?: number }> = ({ layer, f, start, cx, cy, rx, ry, draw = 8, color = C.AMBER, width = 7, seed = 1, rot = -12, end, turns = 1.08 }) => {
  if (layer !== 'solid' || f < start || (end !== undefined && f >= end)) return null;
  const prog = clamp((onTwos(f - start) + 2) / draw);
  const r = boil(seed, f, start);
  const fixed = mulberry32(seed * 31);
  const ph = fixed() * 6.28, a0 = -1.9 + fixed() * 0.4;
  const N = 72, pts: [number, number][] = [];
  const cr = Math.cos((rot * Math.PI) / 180), sr = Math.sin((rot * Math.PI) / 180);
  const m = Math.max(2, Math.round(N * prog));
  for (let i = 0; i <= m; i++) {
    const u = i / N, th = a0 + u * turns * Math.PI * 2;
    const k = 1 + 0.05 * Math.sin(2 * th + ph) + 0.04 * u + (r() - 0.5) * 0.022;
    const ex = rx * k * Math.cos(th), ey = ry * k * Math.sin(th);
    pts.push([cx + ex * cr - ey * sr + (r() - 0.5) * 1.6, cy + ex * sr + ey * cr + (r() - 0.5) * 1.6]);
  }
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'visible' }}>
      <path d={smoothPath(pts)} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
};
/** A hand-drawn stroke from a to b (strike-through, underline, leader), drawn on twos over `draw` frames, then boiling. */
export const HandStroke: React.FC<{ layer: Layer; f: number; start: number; a: [number, number]; b: [number, number]; draw?: number; color?: string; width?: number; seed?: number; sag?: number; end?: number }> = ({ layer, f, start, a, b, draw = 8, color = C.AMBER, width = 10, seed = 1, sag = 6, end }) => {
  if (layer !== 'solid' || f < start || (end !== undefined && f >= end)) return null;
  const prog = clamp((onTwos(f - start) + 2) / draw);
  const r = boil(seed, f, start);
  const fixed = mulberry32(seed * 17);
  const N = 24, pts: [number, number][] = [];
  const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy), nx = -dy / len, ny = dx / len;
  const w1 = fixed() * 6.28;
  for (let i = 0; i <= Math.round(N * prog); i++) {
    const u = i / N;
    const off = sag * Math.sin(Math.PI * u) + 2.2 * Math.sin(u * 9 + w1) + (r() - 0.5) * 1.8;
    pts.push([a[0] + dx * u + nx * off, a[1] + dy * u + ny * off]);
  }
  return (
    <svg style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, overflow: 'visible' }}>
      <path d={smoothPath(pts)} fill="none" stroke={color} strokeWidth={width} strokeLinecap="round" strokeLinejoin="round" />
    </svg>
  );
};

// ------------------------------------------------------------------ luggage tag on a string (objects layer)
/** Manila hang-tag hanging from (ax, ay) on a string of length `len`, swung by `angle` degrees about the anchor. */
export const LuggageTag: React.FC<{ ax: number; ay: number; len: number; angle: number; text: string; w?: number; h?: number }> = ({ ax, ay, len, angle, text, w = 430, h = 112 }) => (
  <div style={{ position: 'absolute', left: ax, top: ay, width: 0, height: 0, transform: `rotate(${angle}deg)`, transformOrigin: '0 0' }}>
    {/* string */}
    <div style={{ position: 'absolute', left: -1.5, top: 0, width: 3, height: len + 14, background: C.INK, borderRadius: 2 }} />
    {/* tag body: clipped corners at the top, reinforced hole */}
    <div style={{ position: 'absolute', left: -w / 2, top: len, width: w, height: h, filter: 'drop-shadow(0 8px 10px rgba(22,19,15,0.25))' }}>
      <div style={{ position: 'absolute', inset: 0, background: tint({ AMBER: 0.16, INK: 0.05 }),
        clipPath: `polygon(${w / 2 - 70}px 0px, ${w / 2 + 70}px 0px, ${w}px 34px, ${w}px ${h}px, 0px ${h}px, 0px 34px)` }} />
      <div style={{ position: 'absolute', left: w / 2 - 13, top: 6, width: 26, height: 26, borderRadius: '50%', background: C.PAPER_DEEP, border: `4px solid ${tint({ AMBER: 0.3, INK: 0.12 })}` }} />
      <div style={{ position: 'absolute', left: 0, right: 0, top: 44, textAlign: 'center', ...T.STAMP, fontSize: 44, color: C.INK, lineHeight: 1 }}>{text}</div>
    </div>
  </div>
);

// ------------------------------------------------------------------ graph paper (RISO_BLUE at 12 %, 40 px), printed flat in the solid layer
export const GraphPaper: React.FC<{ layer: Layer; ox?: number; oy?: number; step?: number; alpha?: number }> = ({ layer, ox = 0, oy = 0, step = 40, alpha = 0.12 }) => {
  if (layer !== 'solid') return null;
  const c = `rgba(47,93,168,${alpha})`;
  return (
    <div style={{ position: 'absolute', inset: 0,
      backgroundImage: `linear-gradient(to right, ${c} 0px, ${c} 1.5px, rgba(0,0,0,0) 1.5px), linear-gradient(to bottom, ${c} 0px, ${c} 1.5px, rgba(0,0,0,0) 1.5px)`,
      backgroundSize: `${step}px ${step}px`, backgroundPosition: `${((ox % step) + step) % step}px ${((oy % step) + step) % step}px` }} />
  );
};

// ------------------------------------------------------------------ the face-on Blender stills (lens and pine share one centre and outer radius)
export const STILL = { size: 2160, r: 950 };
/** A face-on still with its outer ring of radius r centred on (cx, cy). */
export const FaceOn: React.FC<{ which: 'lens_faceon' | 'pine_faceon'; cx: number; cy: number; r: number; rot?: number; style?: React.CSSProperties }> = ({ which, cx, cy, r, rot = 0, style }) => {
  const size = (STILL.size * r) / STILL.r;
  return (
    <Img src={`${SERVER}/blender/renders/stills/${which}.png`} style={{ position: 'absolute', left: cx - size / 2, top: cy - size / 2, width: size, height: size, maxWidth: 'none', transform: rot ? `rotate(${rot}deg)` : undefined, ...style }} />
  );
};

/** Corner brackets (shotcraft scan-bracket-sweep): four L-shapes that drop in from outside, staggered, with a small overshoot. */
export const Brackets: React.FC<{ layer: Layer; f: number; start: number; x: number; y: number; w: number; h: number; rot?: number; arm?: number; color?: string; width?: number; end?: number }> = ({ layer, f, start, x, y, w, h, rot = 0, arm = 34, color = C.INK, width = 4, end }) => {
  if (layer !== 'solid' || f < start || (end !== undefined && f >= end)) return null;
  const corners: [number, number, number, number][] = [[0, 0, 1, 1], [w, 0, -1, 1], [w, h, -1, -1], [0, h, 1, -1]];
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, transform: `rotate(${rot}deg)`, transformOrigin: '50% 50%' }}>
      {corners.map(([cx0, cy0, sx, sy], i) => {
        const t = f - start - i * 1.5;
        if (t < 0) return null;
        const u = t < 4 ? t / 4 : 1;
        const o = t < 4 ? 1 - (1 - u) * (1 - u) : 1 + 0.08 * Math.exp(-(t - 4) / 2) * Math.sin((t - 4) * 1.6);
        const d = 26 * (1 - Math.min(o, 1.08));
        return (
          <div key={i} style={{ position: 'absolute', left: cx0 - sx * d - (sx < 0 ? arm : 0), top: cy0 - sy * d - (sy < 0 ? arm : 0), width: arm, height: arm,
            borderTop: sy > 0 ? `${width}px solid ${color}` : undefined, borderBottom: sy < 0 ? `${width}px solid ${color}` : undefined,
            borderLeft: sx > 0 ? `${width}px solid ${color}` : undefined, borderRight: sx < 0 ? `${width}px solid ${color}` : undefined }} />
        );
      })}
    </div>
  );
};

/** A hand-drawn arrow (shaft + two-stroke head), drawn on twos and boiling, like a marker note on the print. */
export const HandArrow: React.FC<{ layer: Layer; f: number; start: number; a: [number, number]; b: [number, number]; draw?: number; color?: string; width?: number; seed?: number; bend?: number; end?: number }> = ({ layer, f, start, a, b, draw = 8, color = C.AMBER, width = 7, seed = 1, bend = 18, end }) => {
  if (layer !== 'solid' || f < start || (end !== undefined && f >= end)) return null;
  const head = clamp((onTwos(f - start) + 2 - draw * 0.7) / (draw * 0.3));
  const ang = Math.atan2(b[1] - a[1], b[0] - a[0]), L = 26 + width * 1.4;
  const h1: [number, number] = [b[0] - L * Math.cos(ang - 0.5), b[1] - L * Math.sin(ang - 0.5)];
  const h2: [number, number] = [b[0] - L * Math.cos(ang + 0.5), b[1] - L * Math.sin(ang + 0.5)];
  return (
    <>
      <HandStroke layer={layer} f={f} start={start} a={a} b={b} draw={Math.round(draw * 0.7)} color={color} width={width} seed={seed} sag={bend} end={end} />
      {head > 0 && <HandStroke layer={layer} f={f} start={start + Math.round(draw * 0.7)} a={b} b={[b[0] + (h1[0] - b[0]) * head, b[1] + (h1[1] - b[1]) * head]} draw={2} color={color} width={width} seed={seed + 1} sag={1} end={end} />}
      {head > 0 && <HandStroke layer={layer} f={f} start={start + Math.round(draw * 0.7)} a={b} b={[b[0] + (h2[0] - b[0]) * head, b[1] + (h2[1] - b[1]) * head]} draw={2} color={color} width={width} seed={seed + 2} sag={-1} end={end} />}
    </>
  );
};
