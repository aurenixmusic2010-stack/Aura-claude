// Base building blocks for pass 1: panels, fonts, plates, type, stamps, chips, captions.
import React, { createContext, useContext, useEffect, useState } from 'react';
import { AbsoluteFill, Img, continueRender, delayRender, staticFile } from 'remotion';
import { C, F, T, SERVER, SAFE, KO, tint } from '../tokens';
import { overshoot, clamp, seg, easeInCubic, onTwos } from '../lib/motion';
import { mulberry32 } from '../lib/rand';

export type Layer = 'tone' | 'solid' | 'obj';
/** true in the flat (unprinted) edit view: auto-knockout type is drawn as plain ink with a paper edge instead of KO colours */
export const FlatView = createContext(false);

// ------------------------------------------------------------------ fonts
const FONT_FILES: [string, string, string, string][] = [
  [F.serif, 'fonts/InstrumentSerif-Regular.ttf', 'normal', '400'],
  [F.serif, 'fonts/InstrumentSerif-Italic.ttf', 'italic', '400'],
  [F.mono, 'fonts/IBMPlexMono-Regular.ttf', 'normal', '400'],
  [F.mono, 'fonts/IBMPlexMono-Medium.ttf', 'normal', '500'],
  [F.cond, 'fonts/IBMPlexSansCondensed-SemiBold.ttf', 'normal', '600'],
  [F.cond, 'fonts/IBMPlexSansCondensed-Bold.ttf', 'normal', '700'],
  [F.receipt, 'fonts/DepartureMono-Regular.otf', 'normal', '400'],
];
let fontsLoaded: Promise<unknown> | null = null;
export const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    fontsLoaded = fontsLoaded ?? Promise.all(FONT_FILES.map(([fam, file, style, weight]) => {
      const ff = new FontFace(fam, `url(${staticFile(file)})`, { style, weight, display: 'block' });
      return ff.load().then((x) => (document.fonts as any).add(x));
    }));
    fontsLoaded.then(() => continueRender(h));
  }, [h]);
};

// ------------------------------------------------------------------ panels
export const Panel: React.FC<{ x: number; bg?: string; dx?: number; dy?: number; children?: React.ReactNode }> = ({ x, bg, dx = 0, dy = 0, children }) => (
  <div style={{ position: 'absolute', left: x, top: 0, width: 1080, height: 1920, overflow: 'hidden', background: bg ?? 'transparent' }}>
    <div style={{ position: 'absolute', inset: 0, transform: `translate(${dx}px, ${dy}px)` }}>{children}</div>
  </div>
);

// ------------------------------------------------------------------ plates (render sequences served by tools/serve.mjs)
export const plateUrl = (path: string) => `${SERVER}/${path}`;
export const seqUrl = (dir: string, i: number) => `${SERVER}/${dir}/${String(Math.max(0, i)).padStart(5, '0')}.png`;
export const Plate: React.FC<{ src: string; style?: React.CSSProperties; pixelated?: boolean }> = ({ src, style, pixelated }) => (
  <Img src={src} style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, imageRendering: pixelated ? 'pixelated' : undefined, ...style }} />
);

// ------------------------------------------------------------------ type
/** punch: shotcraft lead-word-zoom, the word lands 45 % oversize and snaps down to size */
export type WordSpec = { text: string; start: number; ital?: boolean; style?: React.CSSProperties; punch?: boolean; scale?: number; origin?: string };
/** A line of words that each arrive on their own frame: a short drop with ~6 % overshoot and an 8-frame settle (never a fade). */
/** auto: drawn in the KO colours, so the print shader inks it on light ground and knocks it out on dark ground, per pixel. */
export const Words: React.FC<{ f: number; words: WordSpec[]; base: React.CSSProperties; layer: Layer; knockout?: boolean; drop?: number; auto?: boolean }> = ({ f, words, base, layer, knockout, drop = 26, auto }) => {
  const flat = useContext(FlatView);
  if (layer === 'obj') return null;
  if (layer === 'tone' && !knockout) return null;
  return (
    <div style={{ whiteSpace: 'nowrap', textShadow: auto && flat ? `0 0 3px ${C.PAPER}, 0 0 6px ${C.PAPER}` : undefined }}>
      {words.map((w, i) => {
        if (f < w.start) return <span key={i} style={{ ...base, ...(w.ital ? T.DISPLAY_ITAL : {}), ...w.style, visibility: 'hidden', display: 'inline-block' }}>{w.text}{i < words.length - 1 ? ' ' : ''}</span>;
        const o = overshoot(f, w.start);
        const y = drop * (1 - o);
        const pt = f - w.start;
        const ps = w.punch ? (pt < 6 ? 1 + 0.45 * Math.pow(1 - pt / 6, 2) : pt < 12 ? 1 - 0.035 * Math.sin(((pt - 6) / 6) * Math.PI) : 1) : 1;
        const st: React.CSSProperties = { ...base, ...(w.ital ? T.DISPLAY_ITAL : {}), ...w.style };
        const inkOnly = knockout && layer === 'solid' && (st.color === C.INK || !st.color);
        const color = layer === 'tone' ? C.PAPER : auto && !flat ? (st.color === C.AMBER ? KO.AMBER : KO.INK) : (st.color as string);
        return (
          <span key={i} style={{ ...st, color, display: 'inline-block', transformOrigin: w.origin ?? (w.punch ? '0% 80%' : '50% 80%'), transform: `translateY(${y}px) scale(${ps * (w.scale ?? 1)})`, visibility: inkOnly ? 'hidden' : 'visible' }}>
            {w.text}{i < words.length - 1 ? ' ' : ''}
          </span>
        );
      })}
    </div>
  );
};

/** Any solid element that may sit on a dark plate: drawn as ink in the solid layer and as a paper knockout in the tone layer. */
export const Solid: React.FC<{ layer: Layer; knockout?: boolean; inkColor?: string; children: (paper: boolean) => React.ReactNode }> = ({ layer, knockout, inkColor = C.INK, children }) => {
  if (layer === 'solid') return knockout && inkColor === C.INK ? null : <>{children(false)}</>;
  if (layer === 'tone' && knockout) return <>{children(true)}</>;
  return null;
};
/** A paper patch in the tone layer that clears the halftone behind fine print on a light plate. */
export const Pad: React.FC<{ layer: Layer; x: number; y: number; w: number; h: number; on?: boolean }> = ({ layer, x, y, w, h, on = true }) =>
  layer === 'tone' && on ? <div style={{ position: 'absolute', left: x, top: y, width: w, height: h, background: C.PAPER, borderRadius: 2 }} /> : null;

export const Label: React.FC<{ layer: Layer; text: string; x: number; y: number; align?: 'left' | 'right'; knockout?: boolean; pad?: boolean; style?: React.CSSProperties }> = ({ layer, text, x, y, align = 'left', knockout, pad, style }) => (
  <>
  {pad && !knockout && <Pad layer={layer} x={align === 'left' ? x - 10 : x - text.length * 22 - 10} y={y - 6} w={text.length * 22 + 20} h={48} />}
  <Solid layer={layer} knockout={knockout}>
    {(paper) => (
      <div style={{ position: 'absolute', top: y, ...(align === 'left' ? { left: x } : { right: 1080 - x }), ...T.LABEL, ...style, ...(paper ? { color: C.PAPER, opacity: 1 } : {}) }}>{text}</div>
    )}
  </Solid>
  </>
);

export const Footnote: React.FC<{ layer: Layer; text: string; x?: number; y?: number; knockout?: boolean; pad?: boolean }> = ({ layer, text, x = 96, y = 1440, knockout, pad }) => (
  <>
  {pad && !knockout && <Pad layer={layer} x={x - 10} y={y - 6} w={text.length * 13.3 + 20} h={40} />}
  <Solid layer={layer} knockout={knockout}>
    {(paper) => <div style={{ position: 'absolute', left: x, top: y, ...T.FOOT, ...(paper ? { color: C.PAPER, opacity: 1 } : {}) }}>{text}</div>}
  </Solid>
  </>
);

/** Source chip: T-CITE in a square paper chip with a 1.5 px INK border, bottom-left. Enters with a 4-frame slide.
 *  The chip is paper: in the tone layer it clears whatever plate is behind it, so it reads on any scene. */
export const SourceChip: React.FC<{ layer: Layer; f: number; start: number; text: string; knockout?: boolean; end?: number }> = ({ layer, f, start, text, end }) => {
  if (f < start || (end !== undefined && f >= end)) return null;
  const o = overshoot(f, start, 5, 8);
  const box = (extra: React.CSSProperties) => (
    <div style={{ position: 'absolute', left: SAFE.chipX, top: SAFE.chipY0 + (1 - o) * 14, padding: 14, ...T.CITE, lineHeight: 1, whiteSpace: 'nowrap', ...extra }}>{text}</div>
  );
  if (layer === 'tone') return box({ color: 'transparent', background: C.PAPER, border: `1.5px solid ${C.PAPER}` });
  if (layer === 'solid') return box({ color: C.INK, border: `1.5px solid ${C.INK}` });
  return null;
};

// ------------------------------------------------------------------ stamps
/** T-STAMP: condensed bold caps in a double rule box, AMBER, rotated, rough ink edge; arrives in 3 frames (1.25 -> 1.0). */
/** backing: the whole stamp box is knocked out to paper in the tone layer (for stamps slammed onto dark plates). */
export const Stamp: React.FC<{ layer: Layer; f: number; start: number; text: string; x: number; y: number; rot?: number; size?: number; color?: string; knockout?: boolean; seed?: number; backing?: boolean; end?: number }> = ({ layer, f, start, text, x, y, rot = -5, size = 64, color = C.AMBER, knockout, seed = 1, backing, end }) => {
  if (f < start || (end !== undefined && f >= end)) return null;
  const t = f - start;
  const s = t < 3 ? 1.25 - 0.25 * easeInCubic(t / 3) : 1.0;
  const id = `stamp-${seed}`;
  const pad = Math.round(size * 0.34);
  const draw = (paper: boolean) => (
    <div style={{ position: 'absolute', left: x, top: y, transform: `translate(-50%, -50%) rotate(${rot}deg) scale(${s})`, transformOrigin: '50% 50%' }}>
      <svg width="0" height="0" style={{ position: 'absolute' }}>
        <filter id={id} x="-10%" y="-10%" width="120%" height="120%">
          <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={seed} result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale="3.2" xChannelSelector="R" yChannelSelector="G" result="d" />
          <feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="3" seed={seed + 7} result="g" />
          <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.6 2.3" result="gm" />
          <feComposite in="d" in2="gm" operator="in" />
        </filter>
      </svg>
      <div style={{ filter: `url(#${id})`, opacity: 0.94, mixBlendMode: paper ? 'normal' : 'multiply' }}>
        <div style={{ border: `4px solid ${paper ? C.PAPER : color}`, padding: 10, background: paper && backing ? C.PAPER : undefined }}>
          <div style={{ border: `1.5px solid ${paper ? C.PAPER : color}`, padding: `${pad * 0.45}px ${pad}px`, ...T.STAMP, fontSize: size, color: paper ? C.PAPER : color, lineHeight: 1, whiteSpace: 'nowrap' }}>{text}</div>
        </div>
      </div>
      {!paper && t >= 2 && <Splat seed={seed} size={size} color={color} />}
    </div>
  );
  if (backing) return layer === 'tone' ? draw(true) : layer === 'solid' ? draw(false) : null;
  return <Solid layer={layer} knockout={knockout} inkColor={color}>{draw}</Solid>;
};
const Splat: React.FC<{ seed: number; size: number; color: string }> = ({ seed, size, color }) => {
  const r = mulberry32(seed * 97);
  const dots = Array.from({ length: 7 }, () => ({ x: (r() - 0.5) * size * 7, y: (r() - 0.5) * size * 2.6, s: 2 + r() * 5 }));
  return <>{dots.map((d, i) => <div key={i} style={{ position: 'absolute', left: '50%', top: '50%', width: d.s, height: d.s, borderRadius: '50%', background: color, opacity: 0.9, transform: `translate(${d.x}px, ${d.y}px)` }} />)}</>;
};
/** The 2-frame 6 px frame shake every stamp lands with. */
export const stampShake = (f: number, starts: number[]) => {
  for (const s of starts) {
    const t = f - (s + 2);
    if (t === 0) return [6, -4];
    if (t === 1) return [-4, 3];
  }
  return [0, 0];
};

// ------------------------------------------------------------------ caption tape (objects layer)
const tornEdge = (seed: number, w: number, h: number) => {
  const r = mulberry32(seed);
  const pts: string[] = [];
  const n = 18;
  for (let i = 0; i <= n; i++) pts.push(`${(i / n) * w},${2 + r() * 5}`);
  pts.push(`${w - 2 - r() * 6},${h * 0.5}`);
  for (let i = n; i >= 0; i--) pts.push(`${(i / n) * w},${h - 2 - r() * 5}`);
  pts.push(`${2 + r() * 6},${h * 0.5}`);
  return pts.join(' ');
};
/** T-CAPTION on a torn PAPER_DEEP tape strip centred on y 1290; key word swiped with AMBER marker (on twos, 6 frames). */
export const CaptionTape: React.FC<{ f: number; start: number; end: number; text: string; keyWord: string; seed: number }> = ({ f, start, end, text, keyWord, seed }) => {
  if (f < start || f >= end) return null;
  const t = f - start;
  const slide = t < 4 ? (1 - t / 4) * 18 : 0;
  const rot = t < 4 ? 1.0 * (1 - t / 4) : t < 10 ? -0.25 * Math.sin(((t - 4) / 6) * Math.PI) : 0;
  const words = text.split(' ');
  const keyIdx = words.findIndex((w) => w.replace(/[^A-Za-z0-9%-]/g, '').toLowerCase().startsWith(keyWord.replace(/[^A-Za-z0-9%-]/g, '').toLowerCase()));
  const sw = clamp((onTwos(t) - 2) / 6);   // marker swipe drawn on twos over 6 frames, after the tape lands
  const r = mulberry32(seed * 13);
  const tilt = (r() - 0.5) * 1.6;
  return (
    <div style={{ position: 'absolute', left: 0, width: 1080, top: SAFE.capY - 52, display: 'flex', justifyContent: 'center' }}>
      <div style={{ position: 'relative', transform: `translateY(${slide}px) rotate(${rot + tilt}deg)`, padding: '14px 34px 18px' }}>
        <svg style={{ position: 'absolute', inset: 0, width: '100%', height: '100%', overflow: 'visible' }} preserveAspectRatio="none" viewBox="0 0 100 100">
          <polygon points={tornEdge(seed, 100, 100)} fill={C.PAPER_DEEP} />
        </svg>
        <div style={{ position: 'relative', ...T.CAPTION, lineHeight: 1.05, whiteSpace: 'nowrap', boxShadow: 'none' }}>
          {words.map((w, i) => (
            <span key={i} style={{ position: 'relative', display: 'inline-block' }}>
              {i === keyIdx && sw > 0 && (
                <span style={{ position: 'absolute', left: -6, right: -6, top: '22%', height: '62%', background: C.AMBER, opacity: 0.9,
                  transformOrigin: '0 50%', transform: `scaleX(${sw}) skewX(-8deg)`, borderRadius: 3, mixBlendMode: 'multiply' }} />
              )}
              <span style={{ position: 'relative' }}>{w}</span>{i < words.length - 1 ? ' ' : ''}
            </span>
          ))}
        </div>
      </div>
    </div>
  );
};

export const fill: React.CSSProperties = { position: 'absolute', inset: 0 };
export { AbsoluteFill };
