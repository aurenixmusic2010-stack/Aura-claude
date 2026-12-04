// S02 THE OPEN LOOP: hard cut on the beat to the lens rings face-on (they turn 4 degrees); Manim ring clock on top.
import React from 'react';
import { Img } from 'remotion';
import { scene } from '../cues';
import { T, SERVER } from '../tokens';
import { Layer, Words } from '../components/base';
import { FaceOn } from '../components/kit';
import { seg } from '../lib/motion';
const easeInOutCubic = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
import { wordAt } from './S01';

export const RING = { cx: 540, cy: 1010, r: 430 };      // same constants as manim/scenes.py RING

export const S02: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S02'); const rel = f - sc.start;
  const rot = 4 * seg(f, sc.start, sc.end);
  const z = 1 + 0.02 * seg(f, sc.start, sc.end);          // 2 % creep about the ring centre (ticks scale with it)
  const w = (line: string, i: number) => wordAt(line, i).start;
  const top = 330;
  return (
    <>
      {layer === 'tone' && (
        <div style={{ position: 'absolute', inset: 0, transformOrigin: `${RING.cx}px ${RING.cy}px`, transform: `scale(${z})` }}>
          <FaceOn which="lens_faceon" cx={RING.cx} cy={RING.cy} r={RING.r} rot={rot} />
          <Img src={`${SERVER}/manim/media/images/scenes/RingClock/${String(Math.min(94, rel)).padStart(5, '0')}.png`} style={{ position: 'absolute', left: 0, top: 0, width: 1080, height: 1920 }} />
        </div>
      )}
      <div style={{ position: 'absolute', left: 96, top }}>
        {f < w('p03', 0) + 14 && <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'relax.', start: w('p03', 0) }]} />}
        {f >= w('p04', 0) && f < w('p05', 0) && (
          <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'the', start: w('p04', 0) }, { text: 'amount', start: w('p04', 1) }, { text: 'is', start: w('p04', 2) }, { text: 'tiny.', start: w('p04', 3), origin: '0% 78%', scale: 1 - 0.66 * easeInOutCubic(seg(f, w('p04', 3) + 8, w('p04', 3) + 16)) }]} />
        )}
        {f >= w('p05', 0) && (
          <>
            <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: "it's", start: w('p05', 0) }, { text: 'also', start: w('p05', 1) }, { text: 'a', start: w('p05', 2) }]} />
            <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'clock.', start: w('p05', 3), ital: true, punch: true }]} />
          </>
        )}
      </div>
    </>
  );
};
