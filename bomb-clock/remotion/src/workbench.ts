// video-shotcraft Motion Workbench manifest (references/workbench.md). Open with, from the video-shotcraft checkout:
//   node workbench/scripts/open.mjs /path/to/bomb-clock/remotion
// Shots are the 14 scenes of the flat edit view, captions are editable (text and the AMBER marker word), the mix is the
// music track. Times are absolute frames and come from analysis/cues.json, the same table the film is built from.
import { FlatShot, FlatCaption, FlatMain, CAPS } from './Flat';
import { cues } from './cues';
import { C } from './tokens';

export const WORKBENCH = {
  name: 'The Bomb Clock in Your Eyes (flat edit view)',
  fps: cues.fps,
  width: 1080,
  height: 1920,
  total: cues.frames,
  background: C.PAPER,
  shots: cues.scenes.map((s) => ({
    id: s.id, label: s.id, from: s.start, duration: s.end - s.start,
    component: FlatShot, props: { scene: s.id, from: s.start }, cardId: 'bomb-clock-scene', cardName: 'Scene (flat view)',
  })),
  captions: CAPS.map((c, i) => ({
    id: `cap${i + 1}`, label: c.text, from: c.start, duration: c.end - c.start,
    component: FlatCaption, props: { text: c.text, keyWord: c.key, seed: i + 3 },
    schema: [
      { type: 'text' as const, key: 'text', label: 'Caption', default: c.text },
      { type: 'text' as const, key: 'keyWord', label: 'Marker word', default: c.key },
    ],
    cardId: 'caption-tape', cardName: 'Caption tape',
  })),
  bgm: [{ from: 0, duration: cues.frames, src: 'audio/mix.wav', volume: 1, label: 'mix: VO + score + foley' }],
  original: FlatMain,
};
