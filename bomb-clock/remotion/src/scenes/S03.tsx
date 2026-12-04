// S03 THE BOMB CURVE: Manim curve keyed to the voice, a pixel blip on the axis at each music onset, year counter in sync
// with the pen, the AMBER peak dot lands on the beat and the camera creeps 4 %.
import React from 'react';
import { scene, mark, cues, beatAfter } from '../cues';
import { C, T } from '../tokens';
import { Layer, Words, SourceChip, Stamp } from '../components/base';
import { Odometer } from '../components/numbers';
import { Sprite, HandArrow } from '../components/kit';
import { ChartPlate, ChartPaper, CH, LAYOUT, Cam, penYear, plateX, toScreen, zoomed } from '../components/chart';
import { clamp, seg, overshoot } from '../lib/motion';

const easeInOutSine = (t: number) => -(Math.cos(Math.PI * t) - 1) / 2;
export const S03_STAMP = () => beatAfter(LAYOUT.land_frame + 1);

/** year counter, top right (T-MEGA, odometer roll) */
export const YearCounter: React.FC<{ layer: Layer; f: number; start: number; value: number }> = ({ layer, f, start, value }) => {
  if (layer !== 'solid' || f < start) return null;
  const o = overshoot(f, start, 6, 8);
  return (
    <div style={{ position: 'absolute', right: 1080 - 940, top: 262, transform: `translateY(${(1 - o) * 30}px)` }}>
      <Odometer value={value} digits={4} size={260} />
    </div>
  );
};

export const S03: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S03'); const rel = f - sc.start;
  const land = LAYOUT.land_frame;
  const cam: Cam = { L: CH.L0, z: 1 + 0.04 * easeInOutSine(seg(f, land, sc.end)), ox: 520, oy: 880 };
  const pen = penYear(rel);
  const y1955 = mark('S03_1955').start;
  const axisY = toScreen(0, LAYOUT.y_at_09, cam)[1];
  const [px, py] = zoomed([800, 600], cam);                // x1.8 sits just left of the peak
  const [stx, sty] = zoomed([500, 905], cam);
  return (
    <>
      {layer === 'solid' && <ChartPlate bc={rel} cam={cam} />}
      <ChartPaper layer={layer} cam={cam} />
      {layer === 'solid' && (
        <div style={{ position: 'absolute', left: 96, top: 520, ...T.LABEL, lineHeight: 1.15 }}>CARBON-14 IN THE AIR<br />(1950 = 1.0, APPROX.)</div>
      )}
      <YearCounter layer={layer} f={f} start={y1955} value={clamp(pen, 1955, 1963)} />
      {cues.blips.map((b, i) => {
        const x = toScreen(plateX(penYear(b - sc.start)), 0, cam)[0];
        return <Sprite key={i} layer={layer} id="nuke-blip" f={f} start={b} x={x} y={axisY + 2} scale={2} />;
      })}
      <div style={{ position: 'absolute', right: 1080 - px, top: py }}>
        <Words f={f} layer={layer} base={{ ...T.MEGA, color: C.AMBER }} words={[{ text: '×1.8', start: land, punch: true }]} />
      </div>
      <HandArrow layer={layer} f={f} start={land + 5} a={zoomed([806, 742], cam)} b={zoomed([872, 694], cam)} draw={7} width={6} seed={18} bend={-8} />
      <Stamp layer={layer} f={f} start={S03_STAMP()} text="1963: TEST BAN" x={stx} y={sty} rot={-4} seed={63} />
      <SourceChip layer={layer} f={f} start={beatAfter(sc.start + 6)} text="NOAA / NIJ radiocarbon records" />
    </>
  );
};
