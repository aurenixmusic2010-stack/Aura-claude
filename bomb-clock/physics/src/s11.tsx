// S11 THE MYTH: a body of ~3,900 cubes (voxelised generic mannequin). On "seven years" every free cube blasts out from the
// chest; new cubes rise from below and rebuild the body over 30 frames. Three groups are `fixed` bodies and never move:
// both eye lenses, the occipital cortex and about half of the heart (AMBER). On "didn't get the memo" everything freezes.
import * as THREE from 'three';
import React, { useEffect, useMemo, useRef } from 'react';
import { PerspectiveCamera } from '@react-three/drei';
import { CuboidCollider, InstancedRigidBodies, InstancedRigidBodyProps, RigidBody, RapierRigidBody } from '@react-three/rapier';
import { tint, toon, mulberry32, useOnFrame, addProbe, useCues, useProject } from './common';

const TURN = (18 * Math.PI) / 180;
const rotY = (p: number[]) => [p[0] * Math.cos(TURN) + p[2] * Math.sin(TURN), p[1], -p[0] * Math.sin(TURN) + p[2] * Math.cos(TURN)];

export const S11: React.FC = () => {
  const cues = useCues();
  const fig = (window as any).__figure;
  const sc = cues.scenes.find((s: any) => s.id === 'S11');
  const rel = (f: number) => f - sc.start;
  const BLAST = rel(cues.beats.find((b: number) => b >= cues.marks.S11_seven_years.start - 2));
  const FREEZE = rel(cues.marks.S11_heart.end);
  const REB0 = FREEZE - 15, REB_LEN = 30;
  const project = useProject();
  const h = fig.voxel * 0.92;
  const cubes = useMemo(() => fig.cubes.map((c: any) => ({ p: rotY([c[0], c[1], c[2]]), g: c[3] as string })), []);
  const free = useMemo(() => cubes.filter((c: any) => c.g === 'free' || c.g === 'heart_new'), [cubes]);
  const kept = useMemo(() => cubes.filter((c: any) => !(c.g === 'free' || c.g === 'heart_new')), [cubes]);
  const chest = rotY(fig.chest);
  const freeApi = useRef<RapierRigidBody[]>(null);
  const freeMesh = useRef<THREE.InstancedMesh>(null);
  const keptMesh = useRef<THREE.InstancedMesh>(null);
  const reb = useRef<THREE.InstancedMesh>(null);
  const geo = useMemo(() => new THREE.BoxGeometry(h, h, h), []);
  const mats = useMemo(() => ({ base: toon(new THREE.Color(1, 1, 1)), amber: toon(tint({ AMBER: 0.92 })), fresh: toon(tint({ BLUE: 0.3, INK: 0.04 })) }), []);
  const instances = useMemo<InstancedRigidBodyProps[]>(() => free.map((c: any, i: number) => ({ key: 'f' + i, position: c.p as any, type: 'fixed' })), [free]);
  const keptInst = useMemo<InstancedRigidBodyProps[]>(() => kept.map((c: any, i: number) => ({ key: 'k' + i, position: c.p as any })), [kept]);
  useEffect(() => {
    const r = mulberry32(7); const m = freeMesh.current!;
    const shades = [0.42, 0.26, 0.13].map((c) => tint({ INK: c }));
    for (let i = 0; i < free.length; i++) m.setColorAt(i, shades[Math.floor(r() * 3)]);
    m.instanceColor!.needsUpdate = true;
  }, []);
  // rebuild: bottom-up, each cube rises 0.9 m over 12 frames, staggered by its height across 18 frames
  const rebT = useMemo(() => free.map((c: any) => REB0 + (c.p[1] / 1.8) * 18), [free]);
  const dummy = useMemo(() => new THREE.Object3D(), []);
  useOnFrame((f) => {
    if (f < 0) return;
    if (f === BLAST && freeApi.current) {
      const r = mulberry32(1963);
      freeApi.current.forEach((b, i) => {
        const p = free[i].p; const d = new THREE.Vector3(p[0] - chest[0], p[1] - chest[1], p[2] - chest[2]);
        const dist = d.length(); d.normalize();
        const k = 2.1 / (0.3 + dist);
        b.setBodyType(0, true);
        b.setLinvel({ x: d.x * k + (r() - 0.5) * 0.6, y: d.y * k + 1.1 + r() * 0.8, z: d.z * k + 0.9 * (r() - 0.3) }, true);
        b.setAngvel({ x: (r() - 0.5) * 18, y: (r() - 0.5) * 18, z: (r() - 0.5) * 18 }, true);
      });
    }
    const ff = Math.min(f, FREEZE);                          // the rebuild freezes with the rest
    const m = reb.current; if (!m) return;
    for (let i = 0; i < free.length; i++) {
      const u = Math.max(0, Math.min(1, (ff - rebT[i]) / 12)); const e = 1 - Math.pow(1 - u, 3);
      const p = free[i].p;
      dummy.position.set(p[0], p[1] - 0.9 * (1 - e), p[2]);
      dummy.scale.setScalar(u <= 0 ? 0 : 0.55 + 0.45 * e);
      dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix);
    }
    m.instanceMatrix.needsUpdate = true;
  });
  const P = (v: number[]) => project(new THREE.Vector3(v[0], v[1], v[2]));
  addProbe('chest_px', () => P(chest));
  addProbe('heart_px', () => P(rotY(fig.heart)));
  addProbe('eyes_px', () => fig.eyes.map((e: number[]) => P(rotY(e))));
  addProbe('occipital_px', () => P(rotY([0, 1.6, -0.09])));
  addProbe('events', () => ({ BLAST, FREEZE, REB0 }));
  return (
    <>
      <PerspectiveCamera makeDefault position={[0, 1.3, 3.11]} fov={54.4} near={0.05} far={50} />
      <ambientLight intensity={0.95} />
      <directionalLight position={[-2, 4, 4]} intensity={2.1} />
      <RigidBody type="fixed" colliders={false}><CuboidCollider args={[4, 0.25, 4]} position={[0, -0.25, 0]} friction={0.8} /></RigidBody>
      <InstancedRigidBodies ref={freeApi} instances={instances} colliders="cuboid" linearDamping={0.05} angularDamping={0.2}>
        <instancedMesh ref={freeMesh} args={[geo, mats.base, free.length]} frustumCulled={false} />
      </InstancedRigidBodies>
      <InstancedRigidBodies instances={keptInst} type="fixed" colliders="cuboid">
        <instancedMesh ref={keptMesh} args={[geo, mats.amber, kept.length]} frustumCulled={false} />
      </InstancedRigidBodies>
      <instancedMesh ref={reb} args={[geo, mats.fresh, free.length]} frustumCulled={false} />
    </>
  );
};
