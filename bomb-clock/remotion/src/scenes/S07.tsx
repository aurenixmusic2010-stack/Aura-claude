// S07 FAT CELLS: the jar of exactly 100 (physics plate), 10 pop with a poof and 10 drop in with a beam; everything shrinks;
// the count never changes and gets circled by hand.
import React from 'react';
import { scene, mark, beatAfter } from '../cues';
import { T } from '../tokens';
import { wordAt } from './S01';
import { Layer, Plate, seqUrl, Words, SourceChip, Label } from '../components/base';
import { Sprite, HandCircle } from '../components/kit';
import { overshoot } from '../lib/motion';
import probe from '../data/probe_S07.json';

type Pr = { pops: { k: number; frame: number; at: number[] | null }[]; drops: { frame: number; at: number[] }[] };
const LAST = (probe as unknown as Record<string, Pr>)[String(Object.keys(probe).length - 1)];

export const S07: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S07'); const rel = f - sc.start;
  const one = mark('S07_one_in_ten').start, every = mark('S07_every_year').start, lose = mark('S07_lose_weight').start;
  const shrink = mark('S07_shrink').start, leave = mark('S07_dont_leave').start;
  const pulse = f >= leave && f < leave + 10 ? 1 + 0.15 * Math.sin(((f - leave) / 10) * Math.PI) : 1;
  return (
    <>
      {layer === 'tone' && <Plate src={seqUrl('physics/renders/S07', rel)} />}
      {LAST.pops.map((p) => p.at && <Sprite key={'p' + p.k} layer={layer} id="poof" f={f} start={sc.start + p.frame} x={p.at[0]} y={p.at[1]} scale={1} anchor={[56, 58]} />)}
      {LAST.drops.map((d, k) => <Sprite key={'d' + k} layer={layer} id="respawn-beam" f={f} start={sc.start + d.frame - 6} x={d.at[0]} y={d.at[1] + 40} scale={1} maxFrames={34} />)}
      <div style={{ position: 'absolute', left: 96, top: 262 }}>
        {f < lose && <Words f={f} layer={layer} base={{ ...T.MEGA, wordSpacing: '0.14em' }} words={[{ text: '1 in 10', start: one, punch: true }]} />}
      </div>
      {f < lose && f >= every && <Label layer={layer} text="/ YEAR" x={104} y={516} style={{ transform: `translateY(${(1 - overshoot(f, every, 5, 8)) * 16}px)` }} />}
      <div style={{ position: 'absolute', left: 96, top: 300 }}>
        {f >= shrink && <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'they', start: wordAt('p15', 3).start }, { text: 'shrink.', start: wordAt('p15', 4).start }]} />}
        {f >= leave && <Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'they', start: wordAt('p16', 0).start }, { text: 'stay.', start: wordAt('p16', 1).start, ital: true }]} />}
      </div>
      {layer === 'solid' && (
        <div style={{ position: 'absolute', right: 140, top: 500, ...T.LABEL, transformOrigin: '100% 50%', transform: `scale(${pulse})` }}>COUNT: 100</div>
      )}
      <HandCircle layer={layer} f={f} start={leave} cx={838} cy={518} rx={132} ry={46} draw={8} seed={7} rot={-6} />
      <SourceChip layer={layer} f={f} start={beatAfter(sc.start + 6)} text="Spalding et al. · Nature · 2008" />
    </>
  );
};
