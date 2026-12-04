// Kinetic transitions and the case tracker, from analysis/motion.json (the same table drives the foley in audio/mix.py).
import motionJson from './data/motion.json';
import { scene, cues, sceneAt } from './cues';

export type TrKind = 'whip' | 'zoom' | 'slide' | 'dots' | 'split' | 'slam';
export type Tr = { into: string; at: number; kind: TrKind; dir?: 'left' | 'right' | 'up' | 'down'; pre: number; post: number; angle?: number; ink?: 'INK' | 'BLUE'; focus?: [number, number] };
const M = motionJson as unknown as { transitions: Omit<Tr, 'at'>[]; exhibits: Record<string, string>; case_back_in_s14: number };
export const TRANSITIONS: Tr[] = M.transitions.map((t) => ({ pre: 0, post: 0, ...t, at: scene(t.into).start }));

export type TrState = { t: Tr; phase: 'out' | 'in'; u: number };
/** the picture transition acting on frame f: 'out' = the last `pre` frames of the outgoing scene, 'in' = the first `post`
 *  frames of the incoming one; u runs (0, 1] through each phase. Plate splits act in the print pass only (print/riso.ts). */
export const transitionAt = (f: number): TrState | null => {
  for (const t of TRANSITIONS) {
    if (t.kind === 'split') continue;
    if (t.pre > 0 && f >= t.at - t.pre && f < t.at) return { t, phase: 'out', u: (f - (t.at - t.pre) + 1) / t.pre };
    if (t.post > 0 && f >= t.at && f < t.at + t.post) return { t, phase: 'in', u: (f - t.at + 1) / t.post };
  }
  return null;
};
/** riso plate split: the three ink plates fly apart for 3 frames either side of the cut and snap back into register */
const SPLIT = [0.18, 0.45, 0.85, 1.0, 0.55, 0.25, 0.08];
export const splitAt = (f: number): number => {
  for (const t of TRANSITIONS) if (t.kind === 'split' && f - t.at >= -3 && f - t.at <= 3) return SPLIT[f - t.at + 3];
  return 0;
};
/** frames that land with a whole-frame hit (slams) */
export const SLAM_FRAMES = () => TRANSITIONS.filter((t) => t.kind === 'slam').map((t) => t.at);

/** the case tracker: CASE 14-C at both ends of the loop, EXHIBIT A to I in between; hidden in the designed silence */
export const trackerLabel = (f: number): string | null => {
  if (f >= cues.silence.start && f < cues.silence.match_cut) return null;
  const id = sceneAt(f);
  if (id === 'S14' && f - scene('S14').start >= M.case_back_in_s14) return M.exhibits.S01;
  return M.exhibits[id] ?? null;
};
/** the frame the tracker's current label arrived on (for its roll) */
export const trackerSince = (f: number): number => {
  let k = f;
  const cur = trackerLabel(f);
  while (k > 0 && trackerLabel(k - 1) === cur) k--;
  return k;
};
