// The bomb-curve chart (S03 and S12): the wide Manim plate seen through one camera, plus graph paper and tick labels.
import React from 'react';
import { Img } from 'remotion';
import { C, T, SERVER } from '../tokens';
import { Layer } from './base';
import { GraphPaper } from './kit';
import { clamp } from '../lib/motion';
import layout from '../data/bombcurve_layout.json';

export const LAYOUT = layout as unknown as { w: number; h: number; x0: number; px_per_year: number; year0: number; y_at_09: number; y_at_20: number; top_year: number; top_value: number; land_frame: number; pen: number[]; s03: number[]; s12: number[]; cross_frame: number; cross_year: number };
/** chart camera: plate scale s, left edge L (plate px), vertical offset ty; z zooms about (ox, oy) on screen */
export const CH = { s: 0.8, L0: -110, ty: 188 };
export type Cam = { L: number; z: number; ox: number; oy: number };
export const plateX = (year: number) => LAYOUT.x0 + (year - LAYOUT.year0) * LAYOUT.px_per_year;
export const plateY = (v: number) => LAYOUT.y_at_09 - ((v - 0.9) / 1.1) * (LAYOUT.y_at_09 - LAYOUT.y_at_20);
export const toScreen = (px: number, py: number, c: Cam): [number, number] => {
  const x = (px - c.L) * CH.s, y = py * CH.s + CH.ty;
  return [(x - c.ox) * c.z + c.ox, (y - c.oy) * c.z + c.oy];
};
export const zoomed = (p: [number, number], c: Cam): [number, number] => [(p[0] - c.ox) * c.z + c.ox, (p[1] - c.oy) * c.z + c.oy];
export const penYear = (bc: number) => LAYOUT.pen[clamp(Math.round(bc), 0, LAYOUT.pen.length - 1)];

export const ChartPlate: React.FC<{ bc: number; cam: Cam }> = ({ bc, cam }) => {
  const k = CH.s * cam.z;
  const [x0, y0] = toScreen(0, 0, cam);
  return (
    <Img src={`${SERVER}/manim/media/images/scenes/BombCurve/${String(clamp(bc, 0, LAYOUT.pen.length - 1)).padStart(5, '0')}.png`}
      style={{ position: 'absolute', left: 0, top: 0, width: LAYOUT.w, height: LAYOUT.h, maxWidth: 'none', transformOrigin: '0 0', transform: `translate(${x0}px, ${y0}px) scale(${k})` }} />
  );
};

/** graph paper that moves with the chart, plus year and value tick labels */
export const ChartPaper: React.FC<{ layer: Layer; cam: Cam }> = ({ layer, cam }) => {
  if (layer !== 'solid') return null;
  const [gx, gy] = toScreen(0, 0, cam);
  const years: React.ReactNode[] = [];
  for (let y = 1940; y <= 2020; y += 10) {
    const [x, yy] = toScreen(plateX(y), LAYOUT.y_at_09, cam);
    // labels never enter the platform margins: they fade out over 14 px as they reach x 90 / 940
    const op = Math.min(clamp((x - 31 - 90) / 14), clamp((940 - (x + 31)) / 14));
    if (op <= 0) continue;
    years.push(<div key={y} style={{ position: 'absolute', left: x - 60, width: 120, top: yy + 16 * cam.z, textAlign: 'center', ...T.LABEL, fontSize: 24, opacity: 0.8 * op }}>{y}</div>);
  }
  const vals = [1.0, 1.5, 2.0].map((v) => {
    const [x, yy] = toScreen(plateX(1940), plateY(v), cam);
    const right = x - 12 * cam.z, op = clamp((right - 46 - 90) / 14);
    if (op <= 0) return null;
    return <div key={v} style={{ position: 'absolute', right: 1080 - right, top: yy - 14, ...T.LABEL, fontSize: 24, opacity: 0.8 * op }}>{v.toFixed(1)}</div>;
  });
  return (
    <>
      <GraphPaper layer={layer} ox={gx} oy={gy} step={40 * cam.z} />
      {years}
      {vals}
    </>
  );
};
