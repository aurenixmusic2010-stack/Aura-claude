// S04 PLANTS, COWS, YOU: the physics stage in three beats (cut on the beat, or on the phrase when no beat is within 80 ms).
import React from 'react';
import { scene, mark } from '../cues';
import { T } from '../tokens';
import { Layer, Plate, seqUrl, Words } from '../components/base';
import { Sprite } from '../components/kit';
import probe from '../data/probe_S04.json';

const P = probe as unknown as Record<string, { cow_landed: number; cow_px: number[]; cuts: { B: number; C: number }; plant_px: number[] }>;
export const S04_CUTS = () => { const sc = scene('S04'); return { B: sc.start + P['0'].cuts.B, C: sc.start + P['0'].cuts.C }; };

export const S04: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S04'); const rel = f - sc.start;
  const { B, C } = S04_CUTS();
  const land = Object.values(P).find((p) => p.cow_landed >= 0)?.cow_landed ?? 48;
  const cow = P[String(land)].cow_px;
  const plants = mark('S04_plants').start, cows = mark('S04_cows').start, you = mark('S04_you').start;
  const plant = P['0'].plant_px;
  // kinetic type: the next word shoves the last one off to the left in 5 frames
  // (it starts leaving 3 frames early, so the two words never mash together)
  const push = (next: number) => (f < next - 3 ? 0 : -1150 * Math.pow(Math.min(1, (f - next + 4) / 5), 3));
  return (
    <>
      {layer === 'tone' && <Plate src={seqUrl('physics/renders/S04', rel)} />}
      {/* beat 1: a leaf storm behind the plant at 30 % */}
      {f < B && <Sprite layer={layer} id="leaf-storm" f={f} start={sc.start - 30} x={plant[0]} y={plant[1] + 150} scale={4} opacity={0.3} loop />}
      {/* beat 2: dust under the hooves on the heavy landing */}
      {f >= B && f < C && <Sprite layer={layer} id="heavy-landing" f={f} start={sc.start + land} x={cow[0]} y={1124} scale={2} />}
      <div style={{ position: 'absolute', left: 96, top: 330 }}>
        {f < cows + 2 && <div style={{ position: 'absolute', transform: `translateX(${push(cows)}px)` }}><Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'plants.', start: plants }]} /></div>}
        {f >= cows && f < you + 2 && <div style={{ position: 'absolute', transform: `translateX(${push(you)}px)` }}><Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'cows.', start: cows }]} /></div>}
        {f >= you && <div style={{ position: 'absolute', left: 16 }}><Words f={f} layer={layer} base={T.DISPLAY} words={[{ text: 'you.', start: you, ital: true, punch: true }]} /></div>}
      </div>
    </>
  );
};
