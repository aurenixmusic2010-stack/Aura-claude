// S09 THE BRAIN: a side-view brain in one pen-plotter line, drawn on twos in 18 frames; the back fills with AMBER halftone;
// a pixel time-stop plays over it; a luggage tag swings in and hangs from the back. Everything cuts at the silence.
import React from 'react';
import { scene, beatAfter } from '../cues';
import { C, tint } from '../tokens';
import { Layer, SourceChip } from '../components/base';
import { Sprite, LuggageTag } from '../components/kit';
import { clamp, seg, onTwos, easeOutCubic } from '../lib/motion';
import { mulberry32 } from '../lib/rand';
import { brainPath, occipitalPoly, OCC_X } from './brain';
import { wordAt } from './S01';

const B = { x: 92, y: 520, s: 0.72 };                       // local 1000 x 700 box -> screen
const scr = (p: number[]) => [B.x + p[0] * B.s, B.y + p[1] * B.s];

export const S09: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S09');
  const back = wordAt('p20', 4).start, brain = wordAt('p20', 7).start, same = wordAt('p21', 0).start;
  const creep = 1 + 0.025 * seg(f, sc.start, sc.end);
  const wrap: React.CSSProperties = { position: 'absolute', inset: 0, transformOrigin: '480px 760px', transform: `scale(${creep})` };
  const { path, len, cum } = brainPath();
  // drawn on twos in 18 frames, then the line keeps boiling on twos
  const prog = clamp((onTwos(f - sc.start) + 2) / 18);
  const r = mulberry32(9000 + Math.floor((f - sc.start) / 2));
  const upto = len * prog;
  let d = '';
  for (let i = 0; i < path.length && cum[i] <= upto; i++) {
    const [x, y] = scr(path[i]);
    d += `${i ? 'L' : 'M'}${(x + (r() - 0.5) * 1.1).toFixed(1)} ${(y + (r() - 0.5) * 1.1).toFixed(1)} `;
  }
  const occ = occipitalPoly().map(scr);
  const fillU = easeOutCubic(seg(f, back, back + 10));      // AMBER fills the back, from the back edge forward
  const occX0 = B.x + OCC_X * B.s - 20, occX1 = B.x + 975 * B.s;
  const occC = scr([872, 300]);
  // the tag drops in from above on "same age as you", then swings on its string and settles
  const tt = f - same;
  const fall = tt < 6 ? 1 - easeOutCubic(clamp(tt / 6)) : 0;
  const swing = tt < 6 ? 34 : 34 * Math.exp(-0.17 * (tt - 6)) * Math.cos(0.62 * (tt - 6));
  const anchor = scr([870, 466]);
  return (
    <>
      {layer === 'tone' && fillU > 0 && (
        <div style={wrap}>
          <svg style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: 1920 }}>
            <defs><clipPath id="occ"><rect x={occX1 - (occX1 - occX0) * fillU} y={0} width={1080} height={1920} /></clipPath></defs>
            <polygon points={occ.map((p) => p.join(',')).join(' ')} fill={tint({ AMBER: 0.62 })} clipPath="url(#occ)" />
          </svg>
        </div>
      )}
      {layer === 'solid' && (
        <div style={wrap}>
          <svg style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: 1920 }}>
            <path d={d} fill="none" stroke={C.INK} strokeWidth={3.2} strokeLinecap="round" strokeLinejoin="round" />
          </svg>
          <Sprite layer={layer} id="time-stop" f={f} start={brain} x={occC[0]} y={occC[1] + 60} scale={1} />
        </div>
      )}
      {layer === 'obj' && tt >= 0 && (
        <div style={wrap}>
          <LuggageTag ax={anchor[0]} ay={anchor[1] - 340 * fall} len={118} angle={swing} text="AGE: SAME AS YOU" w={420} h={112} />
        </div>
      )}
      <SourceChip layer={layer} f={f} start={beatAfter(sc.start + 4)} text="Spalding et al. · Cell · 2005" />
    </>
  );
};
