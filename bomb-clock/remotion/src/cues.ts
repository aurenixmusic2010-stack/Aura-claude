// Everything timed reads from analysis/cues.json (written by analysis/analyze_audio.py). No magic frame numbers.
import cuesJson from './data/cues.json';

export type Span = { start: number; end: number };
type Cues = {
  fps: number; frames: number; tempo: number; beat_frames_exact: number;
  beats: number[]; onsets: number[]; vo_rms: number[]; music_rms: number[];
  words: { w: string; line: string; start: number; end: number }[];
  phrases: { id: string; scene: string; text: string; start: number; end: number }[];
  captions: { text: string; key: string; start: number; end: number }[];
  marks: Record<string, Span>;
  scenes: { id: string; start: number; end: number; snap: string }[];
  heartbeat: number[]; kicks: number[]; blips: number[];
  silence: { start: number; end: number; match_cut: number };
};
export const cues = cuesJson as unknown as Cues;
export const FRAMES = cues.frames;

export const scene = (id: string): Span => {
  const s = cues.scenes.find((x) => x.id === id);
  if (!s) throw new Error(`no scene ${id}`);
  return { start: s.start, end: s.end };
};
export const mark = (name: string): Span => {
  const m = cues.marks[name];
  if (!m) throw new Error(`no mark ${name}`);
  return m;
};
/** first beat at or after frame f */
export const beatAfter = (f: number) => cues.beats.find((b) => b >= f) ?? f;
/** last beat at or before frame f */
export const beatBefore = (f: number) => [...cues.beats].reverse().find((b) => b <= f) ?? f;
export const nearestBeat = (f: number) => cues.beats.reduce((a, b) => (Math.abs(b - f) < Math.abs(a - f) ? b : a), cues.beats[0]);
export const beatsIn = (a: number, b: number) => cues.beats.filter((x) => x >= a && x < b);
export const voRms = (f: number) => cues.vo_rms[Math.max(0, Math.min(cues.vo_rms.length - 1, Math.round(f)))] ?? 0;
export const sceneAt = (f: number) => cues.scenes.find((s) => f >= s.start && f < s.end)?.id ?? 'S14';
