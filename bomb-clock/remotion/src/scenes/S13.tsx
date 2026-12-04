// S13 THE UNREADABLE RECEIPT: a fresh receipt prints over the lens core, faint and patchy; the printer slows and stutters;
// on "barely" the AMBER STATUS line flickers twice and goes grey.
import React from 'react';
import { scene, mark } from '../cues';
import { Layer, Plate, seqUrl } from '../components/base';
import { Receipt, CELL_RECEIPT, receiptHeight } from '../components/kit';
import { seg } from '../lib/motion';

export const S13_RECEIPT = { x: 540, y: 960 - receiptHeight(7) / 2 };
export const S13_LINES = () => CELL_RECEIPT('2025', '0.98', 'UNREADABLE', false);
// the printer runs out: each line takes longer, with a stutter
export const s13Stutter = (i: number) => [0, 3, 6, 10, 13, 19, 26][i] ?? i * 4;
export const s13Status = (f: number) => {
  const b = mark('S13_barely').start;
  if (f < b) return 1;
  const t = f - b;
  if (t < 2) return 0; if (t < 4) return 1; if (t < 6) return 0; if (t < 8) return 1;
  return -1;
};
export const s13Zoom = (f: number) => 1 + 0.02 * seg(f, scene('S13').start, scene('S13').end);

export const S13: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const z = s13Zoom(f);
  const t0 = mark('S13_babies').start;
  return (
    <>
      {layer === 'tone' && <Plate src={seqUrl('blender/renders/S14', 0)} style={{ transformOrigin: '540px 960px', transform: `scale(${z})` }} />}
      {layer === 'obj' && (
        <Receipt lines={S13_LINES()} f={f} start={t0} stutter={s13Stutter} x={S13_RECEIPT.x} y={S13_RECEIPT.y} seed={13} faint={0.42} status={s13Status(f)} example />
      )}
    </>
  );
};
