// Shared physics-capture harness: palette, toon + outline materials, seeded RNG, deterministic manual stepping.
import * as THREE from 'three';
import React, { useEffect, useMemo, useRef } from 'react';
import { useThree } from '@react-three/fiber';
import { useRapier } from '@react-three/rapier';

export const SERVER = 'http://127.0.0.1:8787';
export const HEX = { PAPER: '#EFE8D8', PAPER_DEEP: '#D9CFBA', INK: '#16130F', AMBER: '#FF5A1F', BLUE: '#2F5DA8' } as const;
const rgb = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
const P = rgb(HEX.PAPER);
/** sRGB colour of paper printed with inks at coverages (same model as the riso print pass) */
export const tint = (cov: Partial<Record<'INK' | 'AMBER' | 'BLUE', number>>) => {
  let o = [...P];
  for (const [k, c] of Object.entries(cov)) { const ink = rgb(HEX[k as 'INK']); o = o.map((v, i) => v * Math.pow(ink[i] / P[i], c as number)); }
  return new THREE.Color().setRGB(o[0], o[1], o[2], THREE.SRGBColorSpace);
};

export const mulberry32 = (seed: number) => { let a = seed | 0; return () => { a = (a + 0x6d2b79f5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; };

// ------------------------------------------------------------------ materials
let gradient: THREE.DataTexture | null = null;
const gradientMap = () => {
  if (gradient) return gradient;
  const d = new Uint8Array([70, 70, 70, 255, 160, 160, 160, 255, 255, 255, 255, 255]);   // 3-step toon ramp
  gradient = new THREE.DataTexture(d, 3, 1, THREE.RGBAFormat); gradient.minFilter = gradient.magFilter = THREE.NearestFilter; gradient.needsUpdate = true;
  return gradient;
};
/** Flat toon: three light steps. The colours are ink tints; the print pass screens them. */
export const toon = (color: THREE.Color) => new THREE.MeshToonMaterial({ color, gradientMap: gradientMap() });
/** Inverted-hull INK outline: back faces pushed out along the normal. */
export const outline = (thick = 0.045, color = HEX.INK) => {
  const m = new THREE.MeshBasicMaterial({ color: new THREE.Color(color), side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    sh.uniforms.uThick = { value: thick };
    sh.vertexShader = 'uniform float uThick;\n' + sh.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n transformed += normalize(normal) * uThick;');
  };
  return m;
};

// ------------------------------------------------------------------ deterministic stepping
export type FrameHook = (f: number) => void;
const hooks: FrameHook[] = [];
export const onFrame = (h: FrameHook) => { hooks.push(h); return () => { const i = hooks.indexOf(h); if (i >= 0) hooks.splice(i, 1); }; };
export const useOnFrame = (h: FrameHook) => { const r = useRef(h); r.current = h; useEffect(() => onFrame((f) => r.current(f)), []); };
const probes: Record<string, (f: number) => unknown> = {};
export const addProbe = (name: string, fn: (f: number) => unknown) => { probes[name] = fn; };

/** Exposes window.renderFrame(n): hooks for frame n, two 1/60 s steps, render. Frames must be requested in order. */
export const Stepper: React.FC<{ frozenAfter?: number; stepsPerFrame?: number; warmup?: number }> = ({ frozenAfter = Infinity, stepsPerFrame = 2, warmup = 0 }) => {
  const { step } = useRapier();
  const { gl, scene, camera } = useThree();
  const cur = useRef(-1);
  const warmed = useRef(false);
  useEffect(() => {
    (window as any).renderFrame = async (n: number) => {
      if (!warmed.current) {                 // pre-roll: the scene opens already moving / already settled
        warmed.current = true;
        for (const h of hooks) h(-1);
        for (let k = 0; k < warmup; k++) step(1 / 60);
      }
      while (cur.current < n) {
        cur.current++;
        for (const h of hooks) h(cur.current);
        if (cur.current <= frozenAfter) for (let k = 0; k < stepsPerFrame; k++) step(1 / 60);
      }
      gl.render(scene, camera);
      const out: Record<string, unknown> = {};
      for (const [k, fn] of Object.entries(probes)) out[k] = fn(cur.current);
      return out;
    };
    (window as any).physicsReady = true;
  }, [gl, scene, camera, step, frozenAfter, stepsPerFrame, warmup]);
  return null;
};

/** Project a world point to film pixels (1080x1920, y down). */
export const useProject = () => {
  const { camera } = useThree();
  return (v: THREE.Vector3) => { const p = v.clone().project(camera); return [Math.round((p.x + 1) * 540 * 100) / 100, Math.round((1 - p.y) * 960 * 100) / 100]; };
};

export const useCues = () => (window as any).__cues as any;
export const useMemoOnce = <T,>(f: () => T) => useMemo(f, []);
