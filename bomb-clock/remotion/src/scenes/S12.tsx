// S12 THE CLOCK IS FADING: the S03 chart again; the camera trucks right along the timeline (shotcraft timeline-travel) as
// the curve finally draws its fall in RISO_BLUE; at 2021 it dips under the dashed pre-bomb line; hard stop and push.
import React from 'react';
import { scene, mark } from '../cues';
import { C, T } from '../tokens';
import { Layer } from '../components/base';
import { HandCircle, HandStroke, HandArrow } from '../components/kit';
import { ChartPlate, ChartPaper, CH, LAYOUT, Cam, penYear, plateX, plateY, toScreen } from '../components/chart';
import { YearCounter } from './S03';
import { seg, overshoot, easeOutCubic } from '../lib/motion';

const PEN_X = 897;                                          // screen x the pen holds while the camera trucks
export const S12_TIMES = () => {
  const sc = scene('S12');
  const n3 = LAYOUT.s03[1] - LAYOUT.s03[0];
  const stopRel = LAYOUT.pen.findIndex((y, i) => i >= n3 && y >= 2025 - 1e-6) - n3;
  return { sc, n3, stop: sc.start + stopRel, cross: LAYOUT.cross_frame };
};

export const S12: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const { sc, n3, stop, cross } = S12_TIMES();
  const bc = n3 + (f - sc.start);
  const pen = penYear(bc);
  const L = Math.max(CH.L0, plateX(pen) - PEN_X / CH.s);
  const push = 1 + 0.08 * easeOutCubic(seg(f, stop, stop + 7));
  const cam: Cam = { L, z: push, ox: PEN_X, oy: toScreen(0, plateY(1.0), { L, z: 1, ox: 0, oy: 0 })[1] };
  const [qx, qy] = toScreen(plateX(LAYOUT.cross_year), plateY(1.0), cam);
  const lo = overshoot(f, cross, 5, 8);
  const year = 1963 + (2025 - 1963) * Math.max(0, Math.min(1, (pen - 1963.99) / (2025 - 1963.99)));
  return (
    <>
      {layer === 'solid' && <ChartPlate bc={bc} cam={cam} />}
      <ChartPaper layer={layer} cam={cam} />
      <YearCounter layer={layer} f={f} start={sc.start} value={year} />
      <HandArrow layer={layer} f={f} start={mark('S12_fading').start + 2} a={[300, 820]} b={[640, 900]} draw={8} width={7} seed={1212} bend={-14} end={cross} />
      {/* 2021: the curve dips under the dashed pre-bomb line */}
      <HandCircle layer={layer} f={f} start={cross} cx={qx} cy={qy} rx={40} ry={26} draw={6} seed={2021} />
      <HandStroke layer={layer} f={f} start={cross + 2} a={[qx + 6, qy - 34]} b={[qx + 40, qy - 112]} draw={4} width={3} color={C.INK} seed={4} sag={2} />
      {layer === 'solid' && f >= cross && (
        <div style={{ position: 'absolute', right: 1080 - Math.min(930, qx + 44), top: qy - 196 + (1 - lo) * 16, textAlign: 'right', ...T.LABEL, lineHeight: 1.2 }}>2021: BACK BELOW<br />PRE-BOMB LEVEL</div>
      )}
    </>
  );
};
