// S01 THE HOOK: Blender eye push, crash-zoom punch through the pupil (lands on a beat), creep on the core.
import React from 'react';
import { scene, cues } from '../cues';
import { C, T } from '../tokens';
import { Layer, Plate, seqUrl, Words, Stamp, Footnote } from '../components/base';
import { Brackets } from '../components/kit';
import { clamp, easeOutCubic } from '../lib/motion';
import paths from '../data/camera_paths.json';

export const wordAt = (line: string, i: number) => cues.words.filter((w) => w.line === line)[i];

export const S01_STAMP = () => scene('S01').start + Math.round(1.6 * 30);

/** crash-zoom-punch, hard-stop variant: high-frequency camera shake 14 px * e^(-t/1.8), 6 frames, from the landing frame */
export const impactShake = (rel: number, land: number): [number, number] => {
  const t = rel - land;
  if (t < 0 || t > 6) return [0, 0];
  const a = 14 * Math.exp(-t / 1.8);
  return [a * (t % 2 === 0 ? 1 : -1) * 0.8, a * (t % 2 === 0 ? -0.6 : 0.6)];
};

export const S01: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S01'); const rel = f - sc.start;
  const land = (paths as any).S01.punch_land as number;
  const dark = rel >= land - 1;                       // from the moment we are through the pupil
  const [sx, sy] = impactShake(rel, land);
  const w = (i: number) => wordAt('p01', i).start;
  const line1 = [{ text: 'a', start: w(3) }, { text: 'nuclear', start: w(4), punch: true }, { text: 'bomb', start: w(5) }, { text: 'test', start: w(6) }];
  const line2 = [{ text: 'is', start: w(7) }, { text: 'inside', start: w(7) + 2 }, { text: 'your', start: w(8) }, { text: 'eyes.', start: w(9), ital: true, punch: true }];
  // target lock: AMBER brackets close on the pupil during the push, ride it into the punch, gone as we go through
  const P = paths as any; const fpx = 540 / Math.tan((P.fov_h_deg * Math.PI) / 360);
  const pupil = 1.09 * fpx * 1.55 / (P.S01.z[Math.min(rel, P.S01.z.length - 1)] + 2.8);
  const lock = 2.7 - 1.4 * easeOutCubic(clamp((rel - 6) / 22));
  const bh = pupil * lock;
  return (
    <>
      {rel >= 6 && rel < land - 1 && <Brackets layer={layer} f={f} start={sc.start + 6} x={540 - bh + sx} y={960 - bh + sy} w={2 * bh} h={2 * bh} arm={Math.round(26 + bh * 0.12)} width={5} color={C.AMBER} />}
      {layer === 'tone' && <Plate src={seqUrl('blender/renders/S01', rel)} style={{ transform: `translate(${sx}px, ${sy}px)` }} />}
      <div style={{ position: 'absolute', left: 96, top: 318 }}>
        <Words f={f} layer={layer} knockout={dark} base={T.DISPLAY} words={line1} />
        <Words f={f} layer={layer} knockout={dark} base={T.DISPLAY} words={line2} />
      </div>
      <Stamp layer={layer} f={f} start={S01_STAMP()} text="EXHIBIT A" x={705} y={628} rot={-5} knockout={dark} seed={11} />
      <Footnote layer={layer} text="*if you were born after 1955" knockout={dark} pad />
    </>
  );
};
