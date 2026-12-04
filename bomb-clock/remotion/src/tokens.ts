// Design tokens for the Bomb Clock Dossier style (section 5 of the brief).
export const C = {
  PAPER: '#EFE8D8',
  PAPER_DEEP: '#D9CFBA',
  INK: '#16130F',
  AMBER: '#FF5A1F',
  BLUE: '#2F5DA8',
  OVERPRINT: '#5B2D2A',
  THERMAL: '#F7F5EF',
} as const;

/** Auto-knockout type colours for the solid layer: the print shader prints these as INK / AMBER on light ground and
 *  knocks them out to paper (AMBER keeps printing) where the tone plate underneath is dark. Never seen in the film. */
export const KO = { INK: '#00FF00', AMBER: '#00FFFF' } as const;

export const W = 1080;
export const H = 1920;
export const FPS = 30;
export const SERVER = 'http://127.0.0.1:8787';

// tint(ink, c): paper printed with one ink at coverage c (same ink model as the print shader and the Blender plates)
const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
const PAPER_RGB = hex(C.PAPER);
export const tint = (cov: Partial<Record<'INK' | 'AMBER' | 'BLUE', number>>): string => {
  let o = [...PAPER_RGB];
  for (const [k, c] of Object.entries(cov)) {
    const ink = hex(C[k as 'INK' | 'AMBER' | 'BLUE']);
    o = o.map((v, i) => v * Math.pow(ink[i] / PAPER_RGB[i], c as number));
  }
  return `rgb(${o.map((v) => Math.round(Math.min(1, Math.max(0, v)) * 255)).join(',')})`;
};

export const F = {
  serif: 'Instrument Serif',
  mono: 'IBM Plex Mono',
  cond: 'IBM Plex Sans Condensed',
  receipt: 'Departure Mono',
};

export const T = {
  DISPLAY: { fontFamily: F.serif, fontWeight: 400, fontSize: 128, lineHeight: 0.92, letterSpacing: '-0.02em', color: C.INK },
  DISPLAY_ITAL: { fontFamily: F.serif, fontStyle: 'italic' as const, fontWeight: 400, fontSize: 128, lineHeight: 0.92, letterSpacing: '-0.02em', color: C.AMBER },
  MEGA: { fontFamily: F.serif, fontWeight: 400, fontSize: 260, lineHeight: 0.86, letterSpacing: '-0.04em', fontVariantNumeric: 'tabular-nums' as const, color: C.INK },
  LABEL: { fontFamily: F.mono, fontWeight: 500, fontSize: 30, letterSpacing: '0.08em', textTransform: 'uppercase' as const, color: C.INK, opacity: 0.8 },
  CITE: { fontFamily: F.mono, fontWeight: 400, fontSize: 24, color: C.INK },
  STAMP: { fontFamily: F.cond, fontWeight: 700, fontSize: 64, letterSpacing: '0.04em', textTransform: 'uppercase' as const, color: C.AMBER },
  RECEIPT: { fontFamily: F.receipt, fontWeight: 400, fontSize: 34, color: C.INK },
  CAPTION: { fontFamily: F.cond, fontWeight: 600, fontSize: 56, color: C.INK },
  FOOT: { fontFamily: F.mono, fontWeight: 400, fontSize: 22, color: C.INK, opacity: 0.6 },
};

export const SAFE = { x0: 90, x1: 940, y0: 250, y1: 1480, headX: 96, headY0: 300, headY1: 760, capY: 1290, chipX: 96, chipY0: 1400, chipY1: 1460 };
