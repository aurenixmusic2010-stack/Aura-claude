import React, { Suspense } from 'react';
import { createRoot } from 'react-dom/client';
import { Canvas } from '@react-three/fiber';
import { Physics } from '@react-three/rapier';
import { SERVER, Stepper } from './common';
import { S08 } from './s08';
import { S07 } from './s07';
import { S04 } from './s04';
import { S11 } from './s11';

const SCENES: Record<string, { C: React.FC; gravity: [number, number, number]; frozen?: (c: any) => number; warmup?: number }> = {
  s08: { C: S08, gravity: [0, -30, 0] },
  s07: { C: S07, gravity: [0, -30, 0], warmup: 600 },
  s04: { C: S04, gravity: [0, -30, 0], warmup: 24 },
  s11: { C: S11, gravity: [0, -9.81, 0], frozen: (c) => { const sc = c.scenes.find((s: any) => s.id === 'S11'); return c.marks.S11_heart.end - sc.start; } },
};
const name = new URLSearchParams(location.search).get('scene') || 's08';
Promise.all([fetch(`${SERVER}/analysis/cues.json`).then((r) => r.json()), fetch(`${SERVER}/physics/data/figure.json`).then((r) => r.json())]).then(([cues, fig]) => {
  (window as any).__cues = cues; (window as any).__figure = fig;
  const def = SCENES[name];
  createRoot(document.getElementById('root')!).render(
    <Canvas frameloop="never" dpr={1} gl={{ preserveDrawingBuffer: true, alpha: true, antialias: true }} style={{ width: 1080, height: 1920 }}
      onCreated={({ gl }) => { gl.setClearColor(0x000000, 0); }}>
      <Suspense fallback={null}>
        <Physics paused interpolate={false} timeStep={1 / 60} gravity={def.gravity}>
          <def.C />
          <Stepper frozenAfter={def.frozen ? def.frozen(cues) : Infinity} warmup={def.warmup ?? 0} />
        </Physics>
      </Suspense>
    </Canvas>,
  );
});
