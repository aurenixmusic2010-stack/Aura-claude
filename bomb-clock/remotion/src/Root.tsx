import React from 'react';
import { Composition } from 'remotion';
import { Layers } from './Layers';
import { RisoPrint } from './print/RisoPrint';
import { FRAMES } from './cues';
import { FlatMain } from './Flat';

export const Root: React.FC = () => (
  <>
    {/* pass 1: tone | solid | objects panels */}
    <Composition id="Layers" component={Layers} durationInFrames={FRAMES} fps={30} width={3240} height={1920} />
    {/* pass 2: the shared riso print over pass 1 */}
    <Composition id="BombClock" component={RisoPrint} durationInFrames={FRAMES} fps={30} width={1080} height={1920} />
    {/* flat edit view (no print): live preview for text and timing changes */}
    <Composition id="BombClockFlat" component={FlatMain} durationInFrames={FRAMES} fps={30} width={1080} height={1920} />
  </>
);
