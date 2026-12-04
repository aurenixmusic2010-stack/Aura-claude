// S10 THE LENS (the money shot): designed silence on S06's pine framing, then a circle-match iris from the pine rings into
// the lens rings (same centre, same outer radius), a 12 % push toward the nucleus with the rings breathing on the voice,
// a frozen-disc pixel effect on "never swapped", and a hard NOT ONCE. stamp.
import React from 'react';
import { scene, mark, cues, voRms } from '../cues';
import { T } from '../tokens';
import { Layer, Words, SourceChip, Stamp } from '../components/base';
import { FaceOn, Sprite, HandStroke } from '../components/kit';
import { clamp, seg, easeOutCubic } from '../lib/motion';
import { PINE, PINE_LOOK } from './S06';
import { wordAt } from './S01';

const inOutSine = (t: number) => -(Math.cos(Math.PI * t) - 1) / 2;
export const S10_STAMP = () => mark('S10_not_once').start;
const rmsSmooth = (f: number) => { let s = 0; for (let k = -3; k <= 3; k++) s += voRms(f + k); return Math.min(1, s / 7); };

export const s10zoom = (f: number) => {
  const sc = scene('S10'); const cut = cues.silence.match_cut;
  const creep = 1 + 0.02 * seg(f, sc.start, cut);
  const push = 1 + 0.12 * inOutSine(seg(f, cut, cut + 120));
  const hold = 1 + 0.012 * seg(f, cut + 120, sc.end);
  return creep * push * hold;
};

export const S10: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S10'); const cut = cues.silence.match_cut;
  const z = s10zoom(f);
  const breathe = f >= cut ? 1 + 0.012 * rmsSmooth(f) : 1;
  const iris = clamp((f - cut) / 10);
  const irisR = (PINE.r + 24) * z * easeOutCubic(iris);
  const w = (line: string, i: number) => wordAt(line, i).start;
  const swapped = mark('S10_never_swapped').start;
  const cam: React.CSSProperties = { position: 'absolute', inset: 0, transformOrigin: `${PINE.cx}px ${PINE.cy}px`, transform: `scale(${z})` };
  return (
    <>
      {layer === 'tone' && (
        <>
          {iris < 1 && <div style={cam}><FaceOn which="pine_faceon" cx={PINE.cx} cy={PINE.cy} r={PINE.r} style={PINE_LOOK} /></div>}
          {f >= cut && (
            <div style={{ position: 'absolute', inset: 0, clipPath: iris < 1 ? `circle(${irisR.toFixed(1)}px at ${PINE.cx}px ${PINE.cy}px)` : undefined }}>
              <div style={{ ...cam, transform: `scale(${z * breathe})` }}><FaceOn which="lens_faceon" cx={PINE.cx} cy={PINE.cy} r={PINE.r} /></div>
            </div>
          )}
        </>
      )}
      {f >= swapped && f < S10_STAMP() && <Sprite layer={layer} id="frozen-disc" f={f} start={swapped} x={PINE.cx} y={PINE.cy} scale={4} opacity={0.5} anchor={[36, 32]} />}
      <div style={{ position: 'absolute', left: 96, top: 300 }}>
        {f >= w('p23', 0) && f < swapped && (
          <>
            <Words f={f} layer={layer} auto base={T.DISPLAY} words={[{ text: 'built', start: w('p23', 0) }, { text: 'the', start: w('p23', 2) }, { text: 'year', start: w('p23', 3) }]} />
            <Words f={f} layer={layer} auto base={T.DISPLAY} words={[{ text: 'you', start: w('p23', 4) }, { text: 'were', start: w('p23', 5) }, { text: 'born.', start: w('p23', 6), ital: true }]} />
          </>
        )}
        {f >= swapped && <Words f={f} layer={layer} auto base={T.DISPLAY} words={[{ text: 'never', start: w('p24', 0) }, { text: 'swapped.', start: w('p24', 1) }]} />}
      </div>
      <HandStroke layer={layer} f={f} start={w('p24', 1) + 4} a={[104, 410]} b={[732, 404]} draw={8} width={9} seed={1010} sag={4} />
      <Stamp layer={layer} f={f} start={S10_STAMP()} text="NOT ONCE." x={540} y={960} rot={-6} size={96} seed={1338} backing />
      <SourceChip layer={layer} f={f} start={w('p22', 2)} text="Lynnerup et al. · PLoS ONE · 2008" />
    </>
  );
};
