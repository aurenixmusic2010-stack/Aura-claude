// S11 THE MYTH AND THE JOKE: 3,900-cube body blasts out on "seven years" while the lenses, the back of the brain and half of
// the heart hang in mid-air; rebuild rises from below; instant freeze on "didn't get the memo"; struck-through headline.
import React from 'react';
import { scene, beatAfter } from '../cues';
import { T } from '../tokens';
import { Layer, Plate, seqUrl, Words, Stamp } from '../components/base';
import { Sprite, HandStroke, HandCircle, Brackets } from '../components/kit';
import probe from '../data/probe_S11.json';
import { wordAt } from './S01';

type Pr = { chest_px: number[]; heart_px: number[]; eyes_px: number[][]; occipital_px: number[]; events: { BLAST: number; FREEZE: number; REB0: number } };
const P0 = (probe as unknown as Record<string, Pr>)['0'];
export const S11_STAMP = () => beatAfter(scene('S11').start + 2);
export const S11_FREEZE = () => scene('S11').start + P0.events.FREEZE;

export const S11: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S11'); const rel = f - sc.start;
  const { BLAST, FREEZE } = P0.events;
  // shotcraft speed-ramp-freeze: slope 1 -> 0 with no ease-in (the freeze is instant), then the pause signal
  const fz = sc.start + FREEZE;
  const plateF = Math.min(rel, FREEZE);
  const sag = f >= fz && f < fz + 8 ? Math.sin(((f - fz) / 8) * Math.PI) * 4 : 0;   // tape-stop sag
  const w = (i: number) => wordAt('p26', i).start;
  // the chest stamp tumbles off with the blast
  const bt = f - (sc.start + BLAST);
  const stampPos = bt < 0 ? [P0.chest_px[0], P0.chest_px[1]] : [P0.chest_px[0] - 26 * bt, P0.chest_px[1] - 38 * bt + 2.6 * bt * bt];
  const stampRot = bt < 0 ? -8 : -8 - 21 * bt;
  const head = [(P0.eyes_px[0][0] + P0.eyes_px[1][0] + P0.occipital_px[0]) / 3, (P0.eyes_px[0][1] + P0.eyes_px[1][1] + P0.occipital_px[1]) / 3];
  return (
    <>
      {layer === 'tone' && <Plate src={seqUrl('physics/renders/S11', plateF)} style={{ transform: `translateY(${sag}px)` }} />}
      {bt < 26 && <Stamp layer={layer} f={f} start={S11_STAMP()} text="7-YEAR MYTH" x={stampPos[0]} y={stampPos[1]} rot={stampRot} size={34} seed={7} />}
      <div style={{ position: 'absolute', left: 96, top: 300 }}>
        <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'every', start: w(4) }, { text: '7', start: w(5) }, { text: 'years?', start: w(6) }]} />
      </div>
      <HandStroke layer={layer} f={f} start={fz} a={[84, 368]} b={[672, 352]} draw={8} width={11} seed={11} sag={5} />
      {/* pause signal: frame brackets pop in around the frozen figure, rings on the three parts that never moved */}
      <Brackets layer={layer} f={f} start={fz} x={300} y={600} w={480} h={760} arm={44} width={5} />
      <HandCircle layer={layer} f={f} start={fz + 2} cx={head[0]} cy={head[1]} rx={78} ry={64} draw={8} seed={21} />
      <HandCircle layer={layer} f={f} start={fz + 5} cx={P0.heart_px[0]} cy={P0.heart_px[1]} rx={56} ry={50} draw={8} seed={22} />
      <Sprite layer={layer} id="exclamation" f={f} start={fz} x={P0.heart_px[0] + 70} y={P0.heart_px[1] - 40} scale={2} />
    </>
  );
};
