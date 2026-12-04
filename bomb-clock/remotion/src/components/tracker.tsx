// The case tracker: a paper tab bottom right (T-LABEL in a 1.5 px INK rule, like the source chips) that rolls to the next
// exhibit at each section, so the viewer always knows there is another exhibit coming. CASE 14-C at both ends of the loop.
import React from 'react';
import { C, T, SAFE } from '../tokens';
import { Layer } from './base';
import { trackerLabel, trackerSince } from '../motion';
import { clamp, easeOutCubic, overshoot } from '../lib/motion';

const TAB = { right: 940, top: SAFE.chipY0, padX: 14, padY: 9, textW: 184, sq: 12, gap: 10 };
export const Tracker: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const cur = trackerLabel(f);
  if (!cur || layer === 'obj') return null;
  const since = trackerSince(f);
  const prev = since > 0 ? trackerLabel(since - 1) : null;
  const e = since === 0 ? 1 : easeOutCubic(clamp((f - since + 1) / 6));
  const w = TAB.padX * 2 + TAB.sq + TAB.gap + TAB.textW, h = 33 + TAB.padY * 2;
  const box: React.CSSProperties = { position: 'absolute', left: TAB.right - w, top: TAB.top, width: w, height: h };
  if (layer === 'tone') return <div style={{ ...box, background: C.PAPER }} />;
  const pop = since === 0 ? 1 : overshoot(f, since, 4, 6) * (1 + 0.5 * Math.max(0, 1 - (f - since) / 4));
  const line = (text: string, y: number) => (
    <div style={{ position: 'absolute', left: 0, top: y, ...T.LABEL, lineHeight: '33px', whiteSpace: 'nowrap' }}>{text}</div>
  );
  return (
    <div style={{ ...box, border: `1.5px solid ${C.INK}` }}>
      <div style={{ position: 'absolute', left: TAB.padX, top: TAB.padY + 10.5, width: TAB.sq, height: TAB.sq, background: C.AMBER, transform: `scale(${pop})` }} />
      <div style={{ position: 'absolute', left: TAB.padX + TAB.sq + TAB.gap, top: TAB.padY, width: TAB.textW + 4, height: 33, overflow: 'hidden' }}>
        {prev && e < 1 && line(prev, -e * 36)}
        {line(cur, (1 - e) * 36)}
      </div>
    </div>
  );
};
