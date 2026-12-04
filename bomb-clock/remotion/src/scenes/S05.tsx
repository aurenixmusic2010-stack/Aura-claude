// S05 THE RECEIPT: Manim cell divides, the camera dives into a daughter cell, the DNA ladder builds on twos and locks;
// on "like a receipt" a thermal receipt prints out of the cell, line by line.
import React from 'react';
import { scene, mark } from '../cues';
import { C } from '../tokens';
import { Layer, Plate, seqUrl } from '../components/base';
import { Receipt, CELL_RECEIPT } from '../components/kit';
import { clamp } from '../lib/motion';

export const S05_SLOT = { x: 540, y: 706 };
export const S05: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const sc = scene('S05'); const rel = f - sc.start;
  const t0 = mark('S05_receipt').start;
  const open = clamp((f - (t0 - 4)) / 4);                   // the printer mouth opens just before the first line
  return (
    <>
      {layer === 'tone' && <Plate src={seqUrl('manim/media/images/scenes/CellToDNA', Math.min(154, rel))} />}
      {layer === 'solid' && open > 0 && (
        <div style={{ position: 'absolute', left: S05_SLOT.x - 320 * open, top: S05_SLOT.y - 9, width: 640 * open, height: 14, borderRadius: 7, background: C.INK }} />
      )}
      {layer === 'obj' && <Receipt lines={CELL_RECEIPT('1998', '1.10', 'LOCKED')} f={f} start={t0} perLine={2.2} x={S05_SLOT.x} y={S05_SLOT.y} seed={5} example />}
    </>
  );
};
