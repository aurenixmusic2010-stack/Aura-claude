// The flat edit view: the three pass-1 layers stacked at 1080 x 1920, no riso print. It previews live (Remotion Studio,
// the shotcraft Motion Workbench), so text and timing can be changed and checked at once; the printed master comes from
// the two-pass render (tools/render_pass.mjs Layers, then BombClock).
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { C } from './tokens';
import { cues, sceneAt } from './cues';
import { useFonts, CaptionTape, Layer, FlatView } from './components/base';
import { SCENES } from './scenes';

const LAYERS: Layer[] = ['tone', 'solid', 'obj'];
const Stack: React.FC<{ id: string; f: number }> = ({ id, f }) => {
  const Scene = SCENES[id];
  if (!Scene) return null;
  return <>{LAYERS.map((l) => <AbsoluteFill key={l}><Scene f={f} layer={l} /></AbsoluteFill>)}</>;
};

/** one scene, placed at its absolute frames (`from` = the scene's first frame in the film) */
export const FlatShot: React.FC<{ scene: string; from: number }> = ({ scene, from }) => {
  useFonts();
  const f = useCurrentFrame() + from;
  return (
    <FlatView.Provider value>
      <AbsoluteFill style={{ background: C.PAPER, overflow: 'hidden' }}><Stack id={scene} f={f} /></AbsoluteFill>
    </FlatView.Provider>
  );
};

/** one caption on its torn tape; the clip's length is the caption's time on screen */
export const FlatCaption: React.FC<{ text: string; keyWord: string; seed: number }> = ({ text, keyWord, seed }) => {
  useFonts();
  return <AbsoluteFill><CaptionTape f={useCurrentFrame()} start={0} end={1e6} text={text} keyWord={keyWord} seed={seed} /></AbsoluteFill>;
};

/** captions as the film shows them: each leaves when the next one arrives */
export const CAPS = cues.captions.map((c, i) => ({ ...c, end: Math.min(c.end, cues.captions[i + 1]?.start ?? c.end) }));

/** the whole film, flat */
export const FlatMain: React.FC = () => {
  useFonts();
  const f = useCurrentFrame();
  return (
    <FlatView.Provider value>
      <AbsoluteFill style={{ background: C.PAPER, overflow: 'hidden' }}>
        <Stack id={sceneAt(f)} f={f} />
        {CAPS.map((c, i) => <CaptionTape key={i} f={f} start={c.start} end={c.end} text={c.text} keyWord={c.key} seed={i + 3} />)}
      </AbsoluteFill>
    </FlatView.Provider>
  );
};
