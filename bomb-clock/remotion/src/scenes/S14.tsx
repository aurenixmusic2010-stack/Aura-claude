// S14 THE LOOP: the receipt curls into the nucleus and the camera pulls back out of the lens, out through the pupil, and
// lands on exactly the S01 frame-0 composition (Blender path mirrored from S01). The headline clears 6 frames before the end.
import React from 'react';
import { scene, FRAMES } from '../cues';
import { T } from '../tokens';
import { Layer, Plate, seqUrl, Words, Footnote } from '../components/base';
import { Receipt } from '../components/kit';
import { seg, easeInCubic, overshoot } from '../lib/motion';
import { S13_RECEIPT, S13_LINES, s13Stutter, s13Zoom } from './S13';
import { wordAt } from './S01';

const inOut = (t: number) => (t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2);

export const S14: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S14'); const rel = f - sc.start;
  const z0 = s13Zoom(sc.start - 1);
  const z = z0 + (1 - z0) * inOut(seg(rel, 0, 30));          // the S13 creep hands back to the Blender camera
  // the receipt curls (tilts away and rolls up) and falls into the nucleus over 24 frames
  const c = easeInCubic(seg(rel, 0, 24));
  const w = (line: string, i: number) => wordAt(line, i).start;
  const clear = FRAMES - 6;
  const b2 = w('p32', 0), b3 = w('p32', 5);
  return (
    <>
      {layer === 'tone' && <Plate src={seqUrl('blender/renders/S14', rel)} style={{ transformOrigin: '540px 960px', transform: `scale(${z})` }} />}
      {layer === 'obj' && c < 1 && (
        <div style={{ position: 'absolute', inset: 0, perspective: 900, perspectiveOrigin: '540px 960px' }}>
          <div style={{ position: 'absolute', inset: 0, transformOrigin: '540px 960px', transform: `scale(${(1 - 0.97 * c) * z}) rotateX(${72 * c}deg) rotateZ(${-14 * c}deg)`, opacity: 1 - Math.max(0, (c - 0.75) / 0.25) }}>
            <Receipt lines={S13_LINES()} f={f} start={0} printed stutter={s13Stutter} x={S13_RECEIPT.x} y={S13_RECEIPT.y} seed={13} faint={0.42} status={-1} example curl={c * 2} />
          </div>
        </div>
      )}
      <div style={{ position: 'absolute', left: 96, top: 300 }}>
        {f >= w('p31', 5) && f < b2 && (
          <>
            <Words f={f} layer={layer} auto base={T.DISPLAY} words={[{ text: 'the', start: w('p31', 5) }, { text: 'last', start: w('p31', 6) }, { text: 'few', start: w('p31', 7) }]} />
            <Words f={f} layer={layer} auto base={T.DISPLAY} words={[{ text: 'generations', start: w('p31', 8) }]} />
          </>
        )}
        {f >= b2 && f < b3 && (
          <Words f={f} layer={layer} auto base={T.DISPLAY} words={[{ text: 'with', start: w('p32', 0) }, { text: 'a', start: w('p32', 1) }, { text: 'birth', start: w('p32', 2) }, { text: 'year', start: w('p32', 3) }]} />
        )}
        {f >= b3 && f < clear && (
          <Words f={f} layer={layer} auto base={T.DISPLAY} words={[{ text: 'inside', start: w('p32', 5) }, { text: 'your', start: w('p32', 6) }, { text: 'eyes.', start: w('p32', 7), ital: true, punch: true }]} />
        )}
      </div>
      {/* the S01 footnote and label come back so the last frame is the first frame */}
      {rel >= 140 && (
        <div style={{ position: 'absolute', inset: 0, transform: `translateY(${((1 - overshoot(rel, 140, 5, 8)) * 14).toFixed(2)}px)` }}>
          <Footnote layer={layer} text="*if you were born after 1955" pad />
        </div>
      )}
    </>
  );
};
