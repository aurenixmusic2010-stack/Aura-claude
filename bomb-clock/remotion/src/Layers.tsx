// Pass 1: the composed film as three 1080x1920 panels side by side (tone | solid | objects).
// The print pass (print/RisoPrint.tsx) turns them into one riso print. Kinetic transitions (motion.ts) act on the scene
// inside each panel; captions and the case tracker are interface and stay put.
import React from 'react';
import { AbsoluteFill, useCurrentFrame } from 'remotion';
import { C } from './tokens';
import { cues, sceneAt } from './cues';
import { Panel, useFonts, CaptionTape, stampShake, Layer } from './components/base';
import { SCENES, STAMP_FRAMES, captionHidden, SceneFC } from './scenes';
import { transitionAt, TrState, SLAM_FRAMES } from './motion';
import { Tracker } from './components/tracker';
import { easeInCubic, easeOutCubic } from './lib/motion';

// a caption leaves when the next one arrives, so two tapes never stack
const CAPS = cues.captions.map((c, i) => ({ ...c, end: Math.min(c.end, cues.captions[i + 1]?.start ?? c.end) }));
const Captions: React.FC<{ f: number }> = ({ f }) => (
  <>
    {CAPS.map((c, i) => (captionHidden(c.start, c.end) ? null : <CaptionTape key={i} f={f} start={c.start} end={c.end} text={c.text} keyWord={c.key} seed={i + 3} />))}
  </>
);

const nextScene = (id: string) => { const i = cues.scenes.findIndex((s) => s.id === id); return cues.scenes[i + 1]?.id ?? id; };
const fill: React.CSSProperties = { position: 'absolute', inset: 0 };
const ink = (k?: string) => (k === 'BLUE' ? C.BLUE : C.INK);
const rgba = (hex: string, a: number) => `rgba(${[1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16)).join(',')},${a})`;

/** one layer of the scene(s) on screen at frame f, with the transition applied */
const SceneLayer: React.FC<{ f: number; layer: Layer }> = ({ f, layer }) => {
  const id = sceneAt(f);
  const Scene = SCENES[id] as SceneFC | undefined;
  if (!Scene) return null;
  const tr = transitionAt(f);
  const plain = <div style={fill}><Scene f={f} layer={layer} /></div>;
  if (!tr) return plain;
  const { t, phase, u } = tr;
  const fid = `tr-${layer}`;
  switch (t.kind) {
    case 'whip': {
      // shotcraft shot-transitions B (whip pan): accelerate out with a directional smear, decelerate in from the far side
      const v = { left: [-1, 0], right: [1, 0], up: [0, -1], down: [0, 1] }[t.dir ?? 'left'];
      const D = v[0] ? 760 : 1200;
      const d = phase === 'out' ? easeInCubic(u) * D : -(1 - easeOutCubic(u)) * D * 0.6;
      const blur = phase === 'out' ? 6 + 52 * u * u : 46 * (1 - u) * (1 - u);
      return (
        <div style={{ ...fill, transform: `translate(${v[0] * d}px, ${v[1] * d}px)`, filter: `url(#${fid})` }}>
          <svg width="0" height="0" style={{ position: 'absolute' }}><filter id={fid} x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation={v[0] ? `${blur.toFixed(1)} 0` : `0 ${blur.toFixed(1)}`} /></filter></svg>
          <Scene f={f} layer={layer} />
        </div>
      );
    }
    case 'zoom': {
      // zoom-through: push into the outgoing frame's focus point, the incoming frame grows into place
      const [fx, fy] = t.focus ?? [540, 960];
      const s = phase === 'out' ? 1 + 0.9 * easeInCubic(u) : 0.72 + 0.28 * easeOutCubic(u);
      const b = phase === 'out' ? 16 * u * u : 12 * (1 - u) * (1 - u);
      return <div style={{ ...fill, transformOrigin: phase === 'out' ? `${fx}px ${fy}px` : '540px 960px', transform: `scale(${s})`, filter: b > 0.2 ? `blur(${b.toFixed(1)}px)` : undefined }}><Scene f={f} layer={layer} /></div>;
    }
    case 'slam': {
      const s = 1 + 0.16 * (1 - easeOutCubic(u));
      return <div style={{ ...fill, transformOrigin: '540px 960px', transform: `scale(${s})` }}><Scene f={f} layer={layer} /></div>;
    }
    case 'slide': {
      // the next exhibit arrives as a new sheet slid up over the stack, with a printed shadow along its top edge
      const Next = SCENES[nextScene(id)] as SceneFC;
      const y = 1920 * (1 - easeOutCubic(u));
      return (
        <>
          <div style={{ ...fill, clipPath: `inset(0px 0px ${(1920 - y).toFixed(1)}px 0px)` }}><Scene f={f} layer={layer} /></div>
          <div style={{ ...fill, transform: `translateY(${y.toFixed(1)}px)` }}>
            {layer === 'tone' && <div style={{ position: 'absolute', left: 0, right: 0, top: -46, height: 46, background: `linear-gradient(to top, ${rgba(C.INK, 0.42)}, ${rgba(C.INK, 0)})` }} />}
            {layer === 'tone' && <div style={{ ...fill, background: C.PAPER }} />}
            <div style={{ ...fill, overflow: 'hidden' }}><Next f={f} layer={layer} /></div>
          </div>
        </>
      );
    }
    case 'dots': {
      // ink flood: a ramp of ink coverage sweeps across; the riso screen prints it as dots that grow, merge, then shrink away
      const a = t.angle ?? 135, rad = (a * Math.PI) / 180;
      const L = Math.abs(1080 * Math.sin(rad)) + Math.abs(1920 * Math.cos(rad)), R = 380;
      const col = ink(t.ink);
      if (phase === 'out') {
        const p = u * (L + R);
        return (
          <>
            <div style={{ ...fill, WebkitMaskImage: layer === 'tone' ? undefined : `linear-gradient(${a}deg, transparent ${p - R * 0.45}px, black ${p}px)`, maskImage: layer === 'tone' ? undefined : `linear-gradient(${a}deg, transparent ${p - R * 0.45}px, black ${p}px)` }}><Scene f={f} layer={layer} /></div>
            {layer === 'tone' && <div style={{ ...fill, background: `linear-gradient(${a}deg, ${col} ${p - R}px, ${rgba(col, 0)} ${p}px)` }} />}
          </>
        );
      }
      const p = u * (L + R) - R;
      return (
        <>
          <div style={{ ...fill, WebkitMaskImage: layer === 'tone' ? undefined : `linear-gradient(${a}deg, black ${p + R * 0.55}px, transparent ${p + R}px)`, maskImage: layer === 'tone' ? undefined : `linear-gradient(${a}deg, black ${p + R * 0.55}px, transparent ${p + R}px)` }}><Scene f={f} layer={layer} /></div>
          {layer === 'tone' && <div style={{ ...fill, background: `linear-gradient(${a}deg, ${rgba(col, 0)} ${p}px, ${col} ${p + R}px)` }} />}
        </>
      );
    }
    default:
      return plain;
  }
};

export const Layers: React.FC = () => {
  useFonts();
  const f = useCurrentFrame();
  const [dx, dy] = stampShake(f, [...STAMP_FRAMES(), ...SLAM_FRAMES()]);
  return (
    <AbsoluteFill style={{ background: 'transparent' }}>
      <Panel x={0} bg={C.PAPER} dx={dx} dy={dy}><SceneLayer f={f} layer="tone" /><Tracker f={f} layer="tone" /></Panel>
      <Panel x={1080} dx={dx} dy={dy}><SceneLayer f={f} layer="solid" /><Tracker f={f} layer="solid" /></Panel>
      <Panel x={2160} dx={dx} dy={dy}><SceneLayer f={f} layer="obj" /><Captions f={f} /></Panel>
    </AbsoluteFill>
  );
};
export type { TrState };
