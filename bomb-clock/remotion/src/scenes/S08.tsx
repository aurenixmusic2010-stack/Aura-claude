// S08 THE HEART: physics plate (100 blocks, heartbeat pulse, real-rate swaps), age odometer 25 -> 75, rate tape gauge.
import React from 'react';
import { scene, mark, beatAfter } from '../cues';
import { C, T } from '../tokens';
import { Layer, Plate, seqUrl, Words, SourceChip, Label } from '../components/base';
import { Odometer, TapeGauge, fmtPct } from '../components/numbers';
import { clamp, overshoot } from '../lib/motion';
import { HandStroke } from '../components/kit';

export const S08_TIMING = () => {
  const sc = scene('S08');
  const y0 = mark('S08_one_percent').start;
  const y1 = Math.min(sc.end - 10, mark('S08_replaced').end);
  return { sc, y0, y1 };
};

export const S08: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const { sc, y0, y1 } = S08_TIMING();
  const rel = f - sc.start;
  const u = clamp((f - y0) / (y1 - y0));
  const age = 25 + 50 * u;                                  // same mapping as the physics schedule
  const rate = 1.0 + (0.45 - 1.0) * u;                      // % per year, 1.00 -> 0.45
  const less = mark('S08_less_than_half').start, ever = mark('S08_ever').start;
  const showCounter = f >= y0 - 6;
  const co = overshoot(f, y0 - 6, 6, 8);
  return (
    <>
      {layer === 'tone' && <Plate src={seqUrl('physics/renders/S08', rel)} />}
      {layer === 'solid' && showCounter && (
        <div style={{ position: 'absolute', left: 96, top: 262, transform: `translateY(${(1 - co) * 30}px)` }}>
          <div style={{ ...T.LABEL, marginBottom: -18 }}>AGE</div>
          <Odometer value={age} digits={2} size={260} />
        </div>
      )}
      <TapeGauge layer={layer} x={846} y={760} w={94} h={560} value={rate} vmax={1.0} vmin={0.45} step={0.05} labelEvery={0.1} fmt={(v) => v.toFixed(1)} />
      {f >= y0 && <Label layer={layer} text="~1% a year at 25" x={940} y={690} align="right" />}
      {f >= y1 - 4 && <Label layer={layer} text="0.45% at 75" x={940} y={1342} align="right" />}
      {layer === 'solid' && f >= y0 && (
        <div style={{ position: 'absolute', left: 846 - 14, top: 760 + 280 - 70, ...T.LABEL, fontSize: 26, color: C.AMBER, opacity: 1, transform: 'translateX(-100%)' }}>{fmtPct(rate)}</div>
      )}
      <div style={{ position: 'absolute', left: 96, top: 572 }}>
        <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'less than half.', start: less }, { text: 'ever.', start: ever, ital: true }]} />
      </div>
      <HandStroke layer={layer} f={f} start={ever} a={[104, 690]} b={[664, 684]} draw={8} width={9} seed={85} sag={4} />
      <SourceChip layer={layer} f={f} start={beatAfter(sc.start + 8)} text="Bergmann et al. · Science · 2009" />
    </>
  );
};
