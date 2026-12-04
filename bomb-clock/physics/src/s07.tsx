// S07 FAT CELLS: a glass jar of exactly 100 soft paper-coloured spheres (2.5D: z locked, ortho front view).
// "one in ten": 10 seeded spheres flash AMBER and pop, 10 new ones drop in. "they shrink": every sphere deflates to 60 %
// (colliders too) and the pile settles lower. The count never changes.
import * as THREE from 'three';
import React, { useMemo, useRef } from 'react';
import { OrthographicCamera, Line } from '@react-three/drei';
import { BallCollider, CuboidCollider, RigidBody, RapierRigidBody } from '@react-three/rapier';
import { HEX, tint, outline, mulberry32, useOnFrame, addProbe, useCues, useProject } from './common';

const ZOOM = 72, R0 = 0.42, N = 100;
const XL = -4.2, XR = 4.2, YB = -5.97, YT = 4.3;          // jar inner box (world units)

const softToon = (color: THREE.Color) => {
  const d = new Uint8Array([196, 196, 196, 255, 228, 228, 228, 255, 255, 255, 255, 255]);
  const g = new THREE.DataTexture(d, 3, 1, THREE.RGBAFormat); g.minFilter = g.magFilter = THREE.NearestFilter; g.needsUpdate = true;
  return new THREE.MeshToonMaterial({ color, gradientMap: g });
};

export const S07: React.FC = () => {
  const cues = useCues();
  const sc = cues.scenes.find((s: any) => s.id === 'S07');
  const rel = (f: number) => f - sc.start;
  const FLASH = rel(cues.marks.S07_one_in_ten.start);
  const POP = rel(cues.beats.find((b: number) => b >= cues.marks.S07_one_in_ten.start + 8));
  const DROP = POP + 8;
  const SHRINK = rel(cues.marks.S07_lose_weight.start);
  const project = useProject();
  const r = useMemo(() => mulberry32(10), []);
  const popped = useMemo(() => { const ids = Array.from({ length: N }, (_, i) => i); const out: number[] = []; const rr = mulberry32(10);
    while (out.length < 10) { const k = Math.floor(rr() * ids.length); out.push(ids.splice(k, 1)[0]); } return out; }, []);
  const popIdx = useMemo(() => new Map(popped.map((id, k) => [id, k])), [popped]);
  const start = useMemo(() => Array.from({ length: N }, (_, i) => {           // poured in loosely: an irregular heap, not a lattice
    return [XL + R0 + 0.02 + r() * (XR - XL - 2 * R0 - 0.04), YB + R0 + 0.2 + i * 0.36 + r() * 0.3, 0] as [number, number, number];
  }), []);
  const drops = useMemo(() => { const rr = mulberry32(11); return Array.from({ length: 10 }, (_, k) => ({ x: -2.6 + rr() * 5.2, f: DROP + k * 2 })); }, []);
  const bodies = useRef<(RapierRigidBody | null)[]>([]);
  const fresh = useRef<(RapierRigidBody | null)[]>([]);
  const meshes = useRef<(THREE.Group | null)[]>([]);
  const freshMeshes = useRef<(THREE.Group | null)[]>([]);
  const mats = useMemo(() => ({ paper: softToon(tint({ INK: 0.06 })), amber: softToon(tint({ AMBER: 0.9 })), line: outline(0) }), []);
  const geo = useMemo(() => new THREE.SphereGeometry(R0, 32, 20), []);
  const scaleAt = (f: number) => {
    if (f < SHRINK) return 1;
    const u = Math.min(1, (f - SHRINK) / 24), e = 1 - Math.pow(1 - u, 3);
    return 1 - 0.4 * e + 0.035 * Math.sin((f - SHRINK) * 0.9) * (1 - u);       // a slight deflate wobble
  };
  const popPos: Record<number, number[]> = {};
  useOnFrame((f) => {
    if (f < 0) return;
    const s = scaleAt(f);
    const all = [...bodies.current.map((b, i) => [b, meshes.current[i]] as const), ...fresh.current.map((b, i) => [b, freshMeshes.current[i]] as const)];
    for (const [b, m] of all) {
      if (!b) continue;
      if (f >= SHRINK && f <= SHRINK + 30) { b.collider(0)?.setRadius(R0 * s); b.wakeUp(); }
      if (m) m.scale.setScalar(s);
    }
    popped.forEach((id, k) => {
      const b = bodies.current[id]; const m = meshes.current[id];
      const pf = POP + Math.floor(k * 0.7);
      if (m) (m.children[0] as THREE.Mesh).material = f >= FLASH && f < pf ? mats.amber : mats.paper;
      if (b && f === pf) {
        const t = b.translation(); popPos[id] = project(new THREE.Vector3(t.x, t.y, 0));
        b.setTranslation({ x: 40 + k * 3, y: 40, z: 0 }, true); b.setLinvel({ x: 0, y: 0, z: 0 }, true); b.setGravityScale(0, true);
      }
    });
    drops.forEach((d, k) => {
      const b = fresh.current[k];
      if (b && f === d.f) { b.setTranslation({ x: d.x, y: YT + 1.2, z: 0 }, true); b.setGravityScale(1, true); b.setLinvel({ x: 0, y: -6, z: 0 }, true); }
    });
  });
  addProbe('pops', () => popped.map((id, k) => ({ k, frame: POP + Math.floor(k * 0.7), at: popPos[id] ?? null })));
  addProbe('drops', () => drops.map((d) => ({ frame: d.f, at: project(new THREE.Vector3(d.x, YT + 1.2, 0)) })));
  addProbe('jar_px', () => ({ topRight: project(new THREE.Vector3(XR, YT, 0)), topLeft: project(new THREE.Vector3(XL, YT, 0)), bottom: project(new THREE.Vector3(0, YB, 0)) }));
  addProbe('events', () => ({ FLASH, POP, DROP, SHRINK }));
  // the jar's outline: straight walls, shoulders curving into a neck, a lip
  const jar = useMemo(() => {
    const pts: [number, number, number][] = [];
    const W = XR + 0.12, NECK = 3.1, SH = 2.6;
    pts.push([-NECK - 0.35, YT + 0.95, 0.6], [-NECK, YT + 0.95, 0.6], [-NECK, YT + 0.55, 0.6]);
    for (let i = 0; i <= 12; i++) { const a = (i / 12) * Math.PI / 2; pts.push([-NECK - (W - NECK) * Math.sin(a), YT + 0.55 - (YT + 0.55 - SH) * (1 - Math.cos(a)), 0.6]); }
    pts.push([-W, YB + 0.5, 0.6]);
    for (let i = 0; i <= 8; i++) { const a = (i / 8) * Math.PI / 2; pts.push([-W + 0.5 * (1 - Math.cos(a)), YB + 0.5 - 0.62 * Math.sin(a), 0.6]); }
    const right = pts.map(([x, y, z]) => [-x, y, z] as [number, number, number]).reverse();
    return [...pts, ...right];
  }, []);
  return (
    <>
      <OrthographicCamera makeDefault position={[0, 0, 50]} zoom={ZOOM} near={0.1} far={200} />
      <ambientLight intensity={1.0} />
      <directionalLight position={[-5, 8, 10]} intensity={2.0} />
      {/* glass: a faint blue body behind the cells */}
      <mesh position={[0, (YB + YT) / 2 + 0.2, -1.2]}><planeGeometry args={[XR * 2 + 0.2, YT - YB + 1.3]} /><meshBasicMaterial color={tint({ BLUE: 0.1 })} /></mesh>
      <Line points={jar} color={HEX.INK} lineWidth={5} />
      <RigidBody type="fixed" colliders={false}>
        <CuboidCollider args={[XR + 1, 0.3, 2]} position={[0, YB - 0.3, 0]} />
        <CuboidCollider args={[0.3, 9, 2]} position={[XL - 0.3, YB + 8, 0]} />
        <CuboidCollider args={[0.3, 9, 2]} position={[XR + 0.3, YB + 8, 0]} />
      </RigidBody>
      {start.map((p, i) => (
        <RigidBody key={i} ref={(b) => { bodies.current[i] = b; }} position={p} colliders={false} enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]} linearDamping={0.4} angularDamping={0.6}>
          <BallCollider args={[R0]} restitution={0.05} friction={0.6} />
          <group ref={(g) => { meshes.current[i] = g; }}><mesh geometry={geo} material={mats.paper} /><mesh geometry={geo} material={mats.line} scale={1.08} /></group>
        </RigidBody>
      ))}
      {drops.map((d, k) => (
        <RigidBody key={'n' + k} ref={(b) => { fresh.current[k] = b; }} position={[-30 - k * 2, 30, 0]} gravityScale={0} colliders={false} enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]} linearDamping={0.4}>
          <BallCollider args={[R0]} restitution={0.05} friction={0.6} />
          <group ref={(g) => { freshMeshes.current[k] = g; }}><mesh geometry={geo} material={mats.paper} /><mesh geometry={geo} material={mats.line} scale={1.08} /></group>
        </RigidBody>
      ))}
    </>
  );
};
