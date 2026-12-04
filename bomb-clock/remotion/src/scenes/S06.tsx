// S06 READING THE RECEIPTS: a cool backlit light table seen top-down, dozens of receipts, a pine slice; brackets close on one
// receipt, a loupe comes down on it, then the camera slides 15 % toward the pine and ends exactly on S10's opening framing.
import React from 'react';
import { scene, beatAfter } from '../cues';
import { C, T, tint } from '../tokens';
import { Layer, SourceChip } from '../components/base';
import { Odometer } from '../components/numbers';
import { Receipt, CELL_RECEIPT, RECEIPT, receiptHeight, FaceOn, Brackets } from '../components/kit';
import { seg, lerp, overshoot, easeOutCubic } from '../lib/motion';

export const PINE = { cx: 540, cy: 960, r: 470 };          // S10's opening framing (pine centred, outer ring radius 470 px)
/** sanded wood pushed toward PAPER_DEEP and INK (the Blender still is browner; AMBER stays the lens's signal) */
export const PINE_LOOK: React.CSSProperties = { filter: 'saturate(0.38) brightness(1.04) contrast(1.06)' };
const easeInOutCubic = (t: number) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
const inOutSine = (t: number) => -(Math.cos(Math.PI * t) - 1) / 2;

// receipts on the table (table coordinates; the end framing is table = screen). BORN years and C-14 levels read off the
// same Hua et al. 2022 curve the chart uses.
const RS: { x: number; y: number; rot: number; s: number; born: string; lvl: string }[] = [
  { x: 150, y: -400, rot: -8, s: 0.46, born: '1962', lvl: '1.36' },
  { x: 440, y: -470, rot: 4, s: 0.44, born: '1971', lvl: '1.51' },
  { x: 760, y: -500, rot: 3, s: 0.45, born: '1959', lvl: '1.23' },
  { x: -50, y: -150, rot: 12, s: 0.47, born: '1955', lvl: '1.02' },
  { x: 1120, y: -210, rot: -10, s: 0.46, born: '1983', lvl: '1.23' },
  { x: 95, y: 170, rot: 7, s: 0.45, born: '1990', lvl: '1.15' },
  { x: 905, y: 150, rot: 9, s: 0.46, born: '1964', lvl: '1.85' },
  { x: 625, y: 135, rot: -6, s: 0.44, born: '1946', lvl: '0.98' },
  { x: -70, y: 450, rot: -14, s: 0.46, born: '2003', lvl: '1.08' },
  { x: 1150, y: 430, rot: 11, s: 0.45, born: '1977', lvl: '1.34' },
  { x: 1140, y: 760, rot: -7, s: 0.44, born: '2011', lvl: '1.04' },
  { x: -60, y: 800, rot: 6, s: 0.45, born: '1962', lvl: '1.36' },
];
const TARGET = { x: 262, y: -105, rot: -4, s: 0.46, born: '1998', lvl: '1.10' };   // the S05 receipt, read under the loupe

export const S06_TIMES = () => {
  const sc = scene('S06');
  return { sc, roll0: sc.start + 4, roll1: beatAfter(sc.start + 12), brk: beatAfter(sc.start + 36), loupe: beatAfter(sc.start + 56), tag: beatAfter(sc.start + 78), slide0: sc.end - 35, slide1: sc.end - 1 };
};
export const s06cam = (f: number) => {
  const { sc, slide0, slide1 } = S06_TIMES();
  const u = easeInOutCubic(seg(f, slide0, slide1));
  const z = lerp(0.87 * (1 + 0.015 * seg(f, sc.start, slide0)), 1, u);
  const cy = lerp(581, PINE.cy, u);
  return { z, cx: PINE.cx, cy };
};

export const S06: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const T6 = S06_TIMES();
  const { z, cx, cy } = s06cam(f);
  const toScr = (x: number, y: number): [number, number] => [(x - cx) * z + 540, (y - cy) * z + 960];
  const table: React.CSSProperties = { position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transformOrigin: '0 0', transform: `translate(${540 - cx * z}px, ${960 - cy * z}px) scale(${z})` };
  const tH = receiptHeight(8) * TARGET.s, tW = RECEIPT.w * TARGET.s;
  const rad = (TARGET.rot * Math.PI) / 180;
  const tc: [number, number] = [TARGET.x - (Math.sin(rad) * tH) / 2, TARGET.y + (Math.cos(rad) * tH) / 2];   // receipt centre (it rotates about its top-centre)
  // loupe: lowers over 8 frames onto the receipt, lands on the beat with a small settle
  const lt = f - (T6.loupe - 8);
  const drop = lt < 0 ? 1 : lt < 8 ? 1 - easeOutCubic(lt / 8) : -0.03 * Math.exp(-(lt - 8) / 2) * Math.sin((lt - 8) * 1.7);
  // the loupe sits over the values column (BORN 1998 / C-14 LEVEL 1.10), right of the receipt centre
  const LR = 150, MAG = 2.2;
  const lc: [number, number] = [tc[0] + Math.cos(rad) * 86 - Math.sin(rad) * 14, tc[1] + Math.sin(rad) * 86 + Math.cos(rad) * 14];
  // scan sweep: two passes (down, up) between the brackets landing and the loupe
  const sw0 = T6.brk + 4, sw1 = T6.loupe - 1;
  const sp = seg(f, sw0, sw1) * 2, pass = Math.min(1, Math.floor(sp)), within = inOutSine(sp - pass);
  const sweepY = pass === 0 ? within : 1 - within;
  const [bx, by] = toScr(tc[0], tc[1]);
  const tagO = overshoot(f, T6.tag, 5, 8);
  const [tx, ty] = toScr(150, 548);
  return (
    <>
      {layer === 'tone' && (
        <div style={table}>
          <div style={{ position: 'absolute', left: -800, top: -1100, width: 2680, height: 3500, background: `radial-gradient(ellipse at 50% 40%, ${tint({ BLUE: 0.015 })} 0%, ${tint({ BLUE: 0.07 })} 62%, ${tint({ BLUE: 0.12, INK: 0.02 })} 100%)` }} />
          <FaceOn which="pine_faceon" cx={PINE.cx} cy={PINE.cy} r={PINE.r} style={PINE_LOOK} />
          {RS.map((r, i) => <Receipt key={i} lines={CELL_RECEIPT(r.born, r.lvl, 'LOCKED')} f={f} start={0} printed x={r.x} y={r.y} scale={r.s} rot={r.rot} seed={40 + i} curl={0.8} shadow={0.7} />)}
          <Receipt lines={CELL_RECEIPT(TARGET.born, TARGET.lvl, 'LOCKED')} f={f} start={0} printed x={TARGET.x} y={TARGET.y} scale={TARGET.s} rot={TARGET.rot} seed={5} curl={0.8} shadow={0.7} example />
          {f >= T6.loupe - 8 && (
            <>
              {/* shadow first, offset by height */}
              <div style={{ position: 'absolute', left: lc[0] - LR + 16 + 60 * drop, top: lc[1] - LR + 22 + 70 * drop, width: 2 * LR, height: 2 * LR, borderRadius: '50%',
                background: `radial-gradient(circle, rgba(22,19,15,${0.34 - 0.2 * drop}) 55%, rgba(22,19,15,0) 72%)` }} />
              <div style={{ position: 'absolute', left: lc[0] - LR, top: lc[1] - LR, width: 2 * LR, height: 2 * LR, transform: `scale(${1 + 0.35 * drop})` }}>
                <div style={{ position: 'absolute', inset: 0, borderRadius: '50%', overflow: 'hidden', background: tint({ BLUE: 0.02 }) }}>
                  {/* the same receipt at 2x about the loupe centre */}
                  <div style={{ position: 'absolute', left: LR, top: LR, width: 0, height: 0 }}>
                    <Receipt lines={CELL_RECEIPT(TARGET.born, TARGET.lvl, 'LOCKED')} f={f} start={0} printed x={(TARGET.x - lc[0]) * MAG} y={(TARGET.y - lc[1]) * MAG} scale={TARGET.s * MAG} rot={TARGET.rot} seed={5} curl={0.8} shadow={0} example />
                  </div>
                  <div style={{ position: 'absolute', inset: 0, borderRadius: '50%', boxShadow: `inset 0 0 0 10px ${tint({ BLUE: 0.25 })}, inset 0 0 28px 12px rgba(22,19,15,0.16)` }} />
                </div>
                <div style={{ position: 'absolute', inset: -14, borderRadius: '50%', border: `16px solid ${C.INK}` }} />
              </div>
            </>
          )}
        </div>
      )}
      <Brackets layer={layer} f={f} start={T6.brk} x={bx - (tW * z) / 2 - 16} y={by - (tH * z) / 2 - 16} w={tW * z + 32} h={tH * z + 32} rot={TARGET.rot} />
      {layer === 'solid' && f >= sw0 && f < sw1 && (
        <div style={{ position: 'absolute', left: bx - (tW * z) / 2, top: by - (tH * z) / 2, width: tW * z, height: tH * z, transform: `rotate(${TARGET.rot}deg)`, overflow: 'hidden' }}>
          <div style={{ position: 'absolute', left: 0, right: 0, top: `${sweepY * 100}%`, height: 3, marginTop: -1.5, background: C.AMBER }} />
          <div style={{ position: 'absolute', left: 0, right: 0, top: `calc(${sweepY * 100}% ${pass === 0 ? '- 60px' : '+ 0px'})`, height: 60,
            background: `linear-gradient(${pass === 0 ? 'to bottom' : 'to top'}, rgba(255,90,31,0) 0%, rgba(255,90,31,0.22) 100%)` }} />
        </div>
      )}
      {/* year counter rolls in from 1999 and lands on the beat */}
      {layer === 'solid' && f >= T6.roll0 && (
        <div style={{ position: 'absolute', right: 140, top: 262, transform: `translateY(${(1 - overshoot(f, T6.roll0, 6, 8)) * 30}px)` }}>
          <Odometer value={1999 + 6 * easeOutCubic(seg(f, T6.roll0, T6.roll1))} digits={4} size={260} />
        </div>
      )}
      {layer === 'obj' && f >= T6.tag && (
        <div style={{ position: 'absolute', left: tx, top: ty - (1 - tagO) * 18, transformOrigin: '0 0', transform: `scale(${z}) rotate(-3deg)` }}>
          <div style={{ position: 'relative', padding: '12px 18px', background: C.PAPER_DEEP, boxShadow: '0 6px 10px rgba(22,19,15,0.22)', ...T.LABEL, fontSize: 28, lineHeight: 1.2, opacity: 1 }}>
            CALIBRATION:<br />SWEDISH PINE RINGS
            <div style={{ position: 'absolute', left: -9, top: 10, width: 18, height: 18, borderRadius: '50%', background: C.AMBER, border: `3px solid ${C.INK}` }} />
          </div>
        </div>
      )}
      <SourceChip layer={layer} f={f} start={beatAfter(T6.sc.start + 6)} text="Spalding, Frisén et al. · Cell · 2005" />
    </>
  );
};
