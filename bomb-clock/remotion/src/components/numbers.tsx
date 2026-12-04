// Rolling numbers and readouts, adapted from video-shotcraft (DigitRoll, gauge-readout-moves B: tape-scroll fixed pointer).
import React from 'react';
import { C, F, T } from '../tokens';
import { Layer, Solid } from './base';
import { clamp } from '../lib/motion';

/** Mechanical odometer for a continuous value: the last digit scrolls continuously, higher digits turn over at 9 -> 0. */
export const Odometer: React.FC<{ value: number; digits: number; size?: number; color?: string; paper?: boolean }> = ({ value, digits, size = 260, color = C.INK, paper }) => {
  const lineH = size * 0.9;
  const cols = [];
  for (let d = digits - 1; d >= 0; d--) {
    const p = Math.pow(10, d);
    const whole = Math.floor(value / p);
    let pos = whole % 10;
    // carry: higher digits roll only during the last 10 % of the lower digit's 9 -> 0 turn
    // mechanical carry: a digit turns only while everything below it is in its last unit (..9 -> ..0)
    if (d === 0) pos = value % 10;
    else pos = (whole % 10) + Math.max(0, (value % p) - (p - 1));
    cols.push(
      <span key={d} style={{ display: 'inline-block', height: lineH, overflow: 'hidden', verticalAlign: 'top' }}>
        <span style={{ display: 'block', transform: `translateY(${-pos * lineH}px)` }}>
          {'01234567890'.split('').map((ch, j) => (
            <span key={j} style={{ display: 'block', height: lineH, lineHeight: `${lineH}px`, ...T.MEGA, fontSize: size, color: paper ? C.PAPER : color }}>{ch}</span>
          ))}
        </span>
      </span>,
    );
  }
  return <span style={{ display: 'inline-flex', fontVariantNumeric: 'tabular-nums' }}>{cols}</span>;
};

/** Vertical tape that scrolls behind a fixed pointer (shotcraft gauge-readout-moves, style B). */
export const TapeGauge: React.FC<{ layer: Layer; x: number; y: number; w: number; h: number; value: number; vmax: number; vmin: number; step: number; labelEvery: number; fmt: (v: number) => string }> = ({ layer, x, y, w, h, value, vmax, vmin, step, labelEvery, fmt }) => {
  if (layer !== 'solid') return null;
  const px = 44;                          // px per step
  const mid = h / 2;
  const ticks = [];
  for (let v = vmax; v >= vmin - 1e-9; v -= step) {               // ticks only inside the stated range (no off-table numbers)
    const k = Math.round(v / step);
    const yy = mid + (value - v) / step * px;
    if (yy < -20 || yy > h + 20) continue;
    const major = Math.abs(Math.round(v / labelEvery) * labelEvery - v) < step / 2;
    ticks.push(
      <div key={k} style={{ position: 'absolute', left: 0, top: yy, width: w, height: 0 }}>
        <div style={{ position: 'absolute', left: 0, top: -1, width: major ? 26 : 14, height: 2, background: C.INK }} />
        {major && <div style={{ position: 'absolute', left: 34, top: -14, ...T.LABEL, fontSize: 24, opacity: 0.8 }}>{fmt(v)}</div>}
      </div>,
    );
  }
  return (
    <div style={{ position: 'absolute', left: x, top: y, width: w, height: h }}>
      <div style={{ position: 'absolute', inset: 0, overflow: 'hidden', borderLeft: `2px solid ${C.INK}` }}>{ticks}</div>
      {/* fixed pointer + reading window */}
      <div style={{ position: 'absolute', left: -30, top: mid - 12, width: 0, height: 0, borderTop: '12px solid transparent', borderBottom: '12px solid transparent', borderLeft: `22px solid ${C.AMBER}` }} />
      <div style={{ position: 'absolute', left: -2, top: mid - 1.5, width: w + 6, height: 3, background: C.AMBER }} />
    </div>
  );
};

export const fmtPct = (v: number) => `${v.toFixed(2)}%`;
export { clamp };
