import React from 'react';
import { Layer } from '../components/base';
import { S01, S01_STAMP } from './S01';
import { S02 } from './S02';
import { S03, S03_STAMP } from './S03';
import { S04 } from './S04';
import { S05 } from './S05';
import { S06 } from './S06';
import { S07 } from './S07';
import { S08 } from './S08';
import { S09 } from './S09';
import { S10, S10_STAMP } from './S10';
import { S11, S11_STAMP } from './S11';
import { S12 } from './S12';
import { S13 } from './S13';
import { S14 } from './S14';

export type SceneFC = React.FC<{ f: number; layer: Layer }>;
export const SCENES: Record<string, SceneFC | undefined> = { S01, S02, S03, S04, S05, S06, S07, S08, S09, S10, S11, S12, S13, S14 };

/** every frame a stamp lands on (for the 2-frame frame shake) */
export const STAMP_FRAMES = () => [S01_STAMP(), S03_STAMP(), S10_STAMP(), S11_STAMP()];

/** captions hide where a headline, label or big number already says the same words (the caption chunks in
 *  analysis/script.json were chosen so this never happens; kept as the single switch if a headline changes) */
export const captionHidden = (_start: number, _end: number) => false;
