// S04 PLANTS, COWS, YOU: one 2.5D world, three framings cut on the beats.
// 1 plants: AMBER carbon balls rain onto paper-cutout leaves; a ball that touches a leaf shrinks into it, the leaf warms a step.
// 2 cows: a blocky toy cow (12 boxes) drops onto the shelf with a heavy landing and knocks the leaves loose.
// 3 you: the shelf opens and the cow, the leaves and the carbon pile into a generic human silhouette (capsule colliders).
import * as THREE from 'three';
import React, { useMemo, useRef } from 'react';
import { useThree } from '@react-three/fiber';
import { OrthographicCamera, Line } from '@react-three/drei';
import { BallCollider, CapsuleCollider, CuboidCollider, RigidBody, RapierRigidBody, interactionGroups, useRapier } from '@react-three/rapier';
import { HEX, tint, toon, outline, mulberry32, useOnFrame, addProbe, useCues, useProject } from './common';

const NB = 300, RB = 0.075;
const SHELF_Y = 4.6, SHELF_W = 2.9;
const G = { ball: 1, shelf: 2, body: 3, cow: 4, leaf: 5 };
const grp = (me: number, ...hits: number[]) => interactionGroups(me, hits);

// a generic, genderless head-and-shoulders silhouette, front view, open at the top of the head
const HUMAN = (() => {
  const pts: [number, number][] = [];
  const HX = 1.3, HY = 1.45, HC = 2.45;                    // a round head
  const head = (a: number) => [HX * Math.cos(a), HC + HY * Math.sin(a)] as [number, number];
  for (let a = 22; a >= -48; a -= 4) pts.push(head((a * Math.PI) / 180));
  pts.push([1.08, 0.95], [1.1, 0.62], [1.95, 0.36], [2.3, -0.02], [2.45, -0.9], [2.4, -3.1], [2.2, -4.45], [1.2, -5.05], [0, -5.15]);
  const right = pts;
  const left = right.map(([x, y]) => [-x, y] as [number, number]).reverse();
  // the open top of the head, drawn dashed (no collider): it reads as a head, and things still go in
  const lid: [number, number][] = [];
  for (let a = 22; a <= 158; a += 4) lid.push(head((a * Math.PI) / 180));
  return { right, left, lid };
})();

export const S04: React.FC = () => {
  const cues = useCues();
  const sc = cues.scenes.find((s: any) => s.id === 'S04');
  const N = sc.end - sc.start;
  const rel = (f: number) => f - sc.start;
  const cowsBeat = cues.beats.find((b: number) => Math.abs(b - cues.marks.S04_cows.start) <= 6) ?? cues.marks.S04_cows.start - 2;
  const youCut = cues.beats.find((b: number) => Math.abs(b - cues.marks.S04_you.start) <= 3) ?? cues.marks.S04_you.start - 2;
  const B = rel(cowsBeat), C = rel(youCut);
  const { camera } = useThree();
  const { world } = useRapier();
  const project = useProject();
  const balls = useRef<(RapierRigidBody | null)[]>([]);
  const ballMesh = useRef<(THREE.Mesh | null)[]>([]);
  const leaves = useRef<(RapierRigidBody | null)[]>([]);
  const leafMesh = useRef<(THREE.Mesh | null)[]>([]);
  const cow = useRef<RapierRigidBody | null>(null);
  const shelfL = useRef<RapierRigidBody | null>(null), shelfR = useRef<RapierRigidBody | null>(null);
  const stem = useRef<RapierRigidBody | null>(null);
  // the "you" set: after the hard cut the same props, scaled to keep their size in the wider framing, drop into the head
  const K = 1.15, NB2 = 120;
  const cow2 = useRef<RapierRigidBody | null>(null);
  const leaves2 = useRef<(RapierRigidBody | null)[]>([]);
  const balls2 = useRef<(RapierRigidBody | null)[]>([]);
  const r2 = useMemo(() => mulberry32(63), []);
  const you = useMemo(() => ({
    leaves: Array.from({ length: 7 }, (_, j) => ({ x: (j % 2 ? 0.3 : -0.3) + (r2() - 0.5) * 0.15, y: 6.2 + j * 0.7, a: (r2() - 0.5) * 1.0 })),
    balls: Array.from({ length: NB2 }, (_, i) => ({ x: -0.85 + (i % 10) * 0.19 + (r2() - 0.5) * 0.04, y: 11.4 + Math.floor(i / 10) * 0.22 })),
  }), []);
  const r = useMemo(() => mulberry32(1955), []);
  const ballStart = useMemo(() => Array.from({ length: NB }, () => [(r() - 0.5) * 2.6, 8.5 + r() * 22, 0] as [number, number, number]), []);
  // a little plant: a stem with seven leaves
  const LEAVES = useMemo(() => [[-0.55, 5.35, 0.5], [0.55, 5.6, -0.45], [-0.5, 6.05, 0.62], [0.52, 6.35, -0.6], [-0.38, 6.8, 0.8], [0.4, 7.05, -0.75], [0.0, 7.45, 0.0]]
    .map(([x, y, a]) => ({ x, y, a, w: 0.95, h: 0.42 })), []);
  const absorbed = useRef<Map<number, number>>(new Map());
  const warmth = useRef<number[]>(LEAVES.map(() => 0));
  const leafMats = useMemo(() => Array.from({ length: 6 }, (_, k) => toon(tint({ BLUE: 0.48, INK: 0.05, AMBER: 0.045 * k }))), []);
  const mats = useMemo(() => ({ amber: toon(tint({ AMBER: 0.92 })), line: outline(0), stem: toon(tint({ INK: 0.7 })),
    cowBody: toon(tint({ INK: 0.06 })), cowDark: toon(tint({ INK: 0.78 })), shelf: toon(tint({ INK: 0.22, BLUE: 0.1 })) }), []);
  const ballGeo = useMemo(() => new THREE.SphereGeometry(RB, 16, 10), []);
  const box = useMemo(() => new THREE.BoxGeometry(1, 1, 1), []);
  let landed = -1;
  const setCam = (f: number) => {
    const cam = camera as THREE.OrthographicCamera;
    if (f < B) { cam.position.set(0, 6.0, 50); cam.zoom = 210; }
    else if (f < C) { cam.position.set(0.3, 5.7, 50); cam.zoom = 175; }
    else { cam.position.set(0, 0.35, 50); cam.zoom = 128; }
    cam.updateProjectionMatrix();
  };
  useOnFrame((f) => {
    if (f < 0) { setCam(0); return; }
    setCam(f);
    // absorption: a ball that touches a leaf shrinks into it over 4 frames; the leaf warms a step every 4 balls
    balls.current.forEach((b, i) => {
      if (!b) return;
      const a0 = absorbed.current.get(i);
      if (a0 !== undefined) {
        const s = Math.max(0, 1 - (f - a0) / 4); ballMesh.current[i]?.scale.setScalar(s);
        if (f - a0 === 4) { b.setTranslation({ x: 50 + i * 0.3, y: -50, z: 0 }, true); b.setGravityScale(0, true); b.setLinvel({ x: 0, y: 0, z: 0 }, true); }
        return;
      }
      if (f >= B) return;                                       // only the plant beat absorbs
      const t = b.translation();
      LEAVES.forEach((L, j) => {
        const lb = leaves.current[j]; const lt = lb ? lb.translation() : { x: L.x, y: L.y };
        const ang = lb ? new THREE.Euler().setFromQuaternion(new THREE.Quaternion(lb.rotation().x, lb.rotation().y, lb.rotation().z, lb.rotation().w)).z : L.a;
        const dx = t.x - lt.x, dy = t.y - lt.y, c = Math.cos(-ang), s = Math.sin(-ang);
        const lx = dx * c - dy * s, ly = dx * s + dy * c;
        if (!absorbed.current.has(i) && Math.abs(lx) < L.w / 2 + RB && Math.abs(ly) < L.h / 2 + RB) {
          absorbed.current.set(i, f); b.setLinvel({ x: 0, y: 0, z: 0 }, true); b.setGravityScale(0, true);
          warmth.current[j]++;
          const m = leafMesh.current[j]; if (m) m.material = leafMats[Math.min(5, Math.floor(warmth.current[j] / 4))];
        }
      });
    });
    // the cow: parked until the cows beat, already falling at the cut, heavy landing on the shelf
    const cw = cow.current;
    if (cw && f === B - 6) { cw.setTranslation({ x: 1.85, y: 9.2, z: 0 }, true); cw.setGravityScale(1, true); cw.setLinvel({ x: 0, y: -4, z: 0 }, true); }
    if (cw && f > B - 6 && f < C && landed < 0 && cw.translation().y < SHELF_Y + 1.05) {
      landed = f;
      stem.current?.setBodyType(0, true); stem.current?.applyImpulse({ x: -0.02, y: 0.02, z: 0 }, true);
      cw.setEnabledRotations(false, false, true, true);
      leaves.current.forEach((lb, j) => { if (!lb) return; lb.setBodyType(0, true); lb.applyImpulse({ x: 0.035 + 0.01 * (j % 3), y: 0.05, z: 0 }, true); lb.applyTorqueImpulse({ x: 0, y: 0, z: (j % 2 ? 1 : -1) * 0.004 }, true); });
    }
    if (f === C) {
      world.gravity = { x: 0, y: -75, z: 0 };                 // the you beat is 26 frames: everything drops fast
      const park = (b: RapierRigidBody | null, k: number) => { if (!b) return; b.setBodyType(0, true); b.setTranslation({ x: 60 + k * 0.5, y: 60, z: 0 }, true); b.setGravityScale(0, true); b.setLinvel({ x: 0, y: 0, z: 0 }, true); };
      park(cow.current, 0); park(stem.current, 1); leaves.current.forEach((b, j) => park(b, 2 + j)); balls.current.forEach((b, i) => park(b, 10 + i));
      shelfL.current?.setNextKinematicTranslation({ x: -60, y: 80, z: 0 }); shelfR.current?.setNextKinematicTranslation({ x: 60, y: 80, z: 0 });
      cow2.current?.setTranslation({ x: 0.05, y: 4.6, z: 0 }, true); cow2.current?.setGravityScale(1, true); cow2.current?.setLinvel({ x: 0, y: -7, z: 0 }, true);
      leaves2.current.forEach((b, j) => { if (!b) return; b.setTranslation({ x: you.leaves[j].x, y: you.leaves[j].y, z: 0 }, true); b.setGravityScale(1, true); b.setLinvel({ x: 0, y: -7, z: 0 }, true); });
      balls2.current.forEach((b, i) => { if (!b) return; b.setTranslation({ x: you.balls[i].x, y: you.balls[i].y, z: 0 }, true); b.setGravityScale(1, true); b.setLinvel({ x: 0, y: -9, z: 0 }, true); });
    }
    // the shelf opens like a trapdoor at the you beat

  });
  addProbe('cow_landed', () => landed);
  addProbe('cow_px', () => { const t = cow.current?.translation(); return t ? project(new THREE.Vector3(t.x, t.y - 0.45, 0)) : null; });
  addProbe('cuts', () => ({ B, C }));
  addProbe('plant_px', () => project(new THREE.Vector3(0, 6.2, 0)));
  addProbe('human_px', () => ({ head: project(new THREE.Vector3(0, 2.55, 0)), chest: project(new THREE.Vector3(0, -1.2, 0)) }));
  const capsChain = (pts: [number, number][], key: string) => pts.slice(0, -1).map((p, i) => {
    const q = pts[i + 1]; const mx = (p[0] + q[0]) / 2, my = (p[1] + q[1]) / 2; const len = Math.hypot(q[0] - p[0], q[1] - p[1]);
    const a = Math.atan2(q[1] - p[1], q[0] - p[0]) - Math.PI / 2;
    return <CapsuleCollider key={key + i} args={[len / 2, 0.08]} position={[mx, my, 0]} rotation={[0, 0, a]} />;
  });
  return (
    <>
      <OrthographicCamera makeDefault position={[0, 6, 50]} zoom={210} near={0.1} far={200} />
      <ambientLight intensity={0.95} />
      <directionalLight position={[-5, 9, 10]} intensity={2.0} />
      {/* the human silhouette container: capsule colliders along a front-view outline, drawn as an INK line */}
      <RigidBody type="fixed" colliders={false} collisionGroups={grp(G.body, G.ball, G.cow, G.leaf)}>
        {capsChain(HUMAN.right, 'r')}{capsChain(HUMAN.left, 'l')}
      </RigidBody>
      <Line points={HUMAN.right.map(([x, y]) => [x, y, 0.5] as [number, number, number])} color={HEX.INK} lineWidth={6} />
      <Line points={HUMAN.left.map(([x, y]) => [x, y, 0.5] as [number, number, number])} color={HEX.INK} lineWidth={6} />
      <Line points={HUMAN.lid.map(([x, y]) => [x, y, 0.5] as [number, number, number])} color={HEX.INK} lineWidth={4} dashed dashSize={0.16} gapSize={0.13} />
      {/* the shelf: two kinematic halves hinged at the outer ends */}
      {[-1, 1].map((sd) => (
        <RigidBody key={sd} ref={sd < 0 ? shelfL : shelfR} type="kinematicPosition" position={[sd * SHELF_W, SHELF_Y, 0]} colliders={false} collisionGroups={grp(G.shelf, G.ball, G.cow, G.leaf)}>
          <CuboidCollider args={[SHELF_W / 2, 0.25, 1]} position={[-sd * SHELF_W / 2, -0.16, 0]} />
          <mesh geometry={box} material={mats.shelf} position={[-sd * SHELF_W / 2, 0, 0]} scale={[SHELF_W, 0.18, 0.6]} />
          <mesh geometry={box} material={mats.line} position={[-sd * SHELF_W / 2, 0, 0]} scale={[SHELF_W + 0.05, 0.23, 0.62]} />
        </RigidBody>
      ))}
      <RigidBody ref={stem} type="kinematicPosition" position={[0, 6.1, -0.1]} colliders={false} enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]} collisionGroups={grp(G.leaf, G.shelf, G.body, G.cow, G.leaf)}>
        <CuboidCollider args={[0.04, 1.45, 0.04]} />
        <mesh geometry={box} material={mats.stem} scale={[0.07, 3.0, 0.07]} />
      </RigidBody>
      {LEAVES.map((L, j) => (
        <RigidBody key={'leaf' + j} ref={(b) => { leaves.current[j] = b; }} type="kinematicPosition" position={[L.x, L.y, 0]} rotation={[0, 0, L.a]} colliders={false}
          enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]} collisionGroups={grp(G.leaf, G.shelf, G.body, G.cow, G.leaf)} gravityScale={1}>
          <CuboidCollider args={[L.w / 2, L.h / 2, 0.05]} friction={0.7} />
          <mesh ref={(m) => { leafMesh.current[j] = m; }} geometry={box} material={leafMats[0]} scale={[L.w, L.h, 0.06]} />
          <mesh geometry={box} material={mats.line} scale={[L.w + 0.05, L.h + 0.05, 0.065]} />
        </RigidBody>
      ))}
      {/* the toy cow: 12 boxes, one rigid body */}
      <RigidBody ref={cow} position={[30, 30, 0]} gravityScale={0} colliders={false} enabledTranslations={[true, true, false]} enabledRotations={[false, false, false]}
        collisionGroups={grp(G.cow, G.shelf, G.body, G.leaf, G.ball)} linearDamping={0.1}>
        {([
          ['cowBody', [0, 0, 0], [1.1, 0.55, 0.55]], ['cowBody', [0.66, 0.12, 0], [0.34, 0.34, 0.4]], ['cowDark', [0.86, 0.06, 0], [0.08, 0.2, 0.3]],
          ['cowDark', [-0.4, -0.45, 0.17], [0.15, 0.36, 0.15]], ['cowDark', [0.38, -0.45, 0.17], [0.15, 0.36, 0.15]], ['cowDark', [-0.4, -0.45, -0.17], [0.15, 0.36, 0.15]], ['cowDark', [0.38, -0.45, -0.17], [0.15, 0.36, 0.15]],
          ['cowDark', [-0.15, 0.06, 0.28], [0.32, 0.26, 0.02]], ['cowDark', [0.25, -0.1, 0.28], [0.2, 0.16, 0.02]], ['cowDark', [0.6, 0.34, 0.13], [0.06, 0.12, 0.06]],
          ['cowDark', [0.6, 0.34, -0.13], [0.06, 0.12, 0.06]], ['cowDark', [-0.6, 0.05, 0], [0.06, 0.38, 0.06]],
        ] as [string, number[], number[]][]).map(([m, p, s], i) => (
          <React.Fragment key={i}>
            <mesh geometry={box} material={(mats as any)[m]} position={p as any} scale={s as any} />
            <mesh geometry={box} material={mats.line} position={p as any} scale={(s as number[]).map((v) => v + 0.04) as any} />
          </React.Fragment>
        ))}
        <CuboidCollider args={[0.55, 0.28, 0.28]} position={[0, 0, 0]} restitution={0.05} friction={0.9} />
        <CuboidCollider args={[0.2, 0.18, 0.2]} position={[0.66, 0.12, 0]} />
        <CuboidCollider args={[0.5, 0.2, 0.25]} position={[0, -0.45, 0]} friction={1.2} restitution={0} />
      </RigidBody>

      {/* the you-set (parked until the cut) */}
      <RigidBody ref={cow2} position={[-40, 40, 0]} gravityScale={0} colliders={false} enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]}
        collisionGroups={grp(G.cow, G.body, G.leaf, G.ball, G.cow)} linearDamping={0.1}>
        <group scale={1.0}>
        {([
          ['cowBody', [0, 0, 0], [1.1, 0.55, 0.55]], ['cowBody', [0.66, 0.12, 0], [0.34, 0.34, 0.4]], ['cowDark', [0.86, 0.06, 0], [0.08, 0.2, 0.3]],
          ['cowDark', [-0.4, -0.45, 0.17], [0.15, 0.36, 0.15]], ['cowDark', [0.38, -0.45, 0.17], [0.15, 0.36, 0.15]], ['cowDark', [-0.4, -0.45, -0.17], [0.15, 0.36, 0.15]], ['cowDark', [0.38, -0.45, -0.17], [0.15, 0.36, 0.15]],
          ['cowDark', [-0.15, 0.06, 0.28], [0.32, 0.26, 0.02]], ['cowDark', [0.25, -0.1, 0.28], [0.2, 0.16, 0.02]], ['cowDark', [0.6, 0.34, 0.13], [0.06, 0.12, 0.06]],
          ['cowDark', [0.6, 0.34, -0.13], [0.06, 0.12, 0.06]], ['cowDark', [-0.6, 0.05, 0], [0.06, 0.38, 0.06]],
        ] as [string, number[], number[]][]).map(([m, p, s], i) => (
          <React.Fragment key={i}>
            <mesh geometry={box} material={(mats as any)[m]} position={p as any} scale={s as any} />
            <mesh geometry={box} material={mats.line} position={p as any} scale={(s as number[]).map((v) => v + 0.04) as any} />
          </React.Fragment>
        ))}
        </group>
        <CuboidCollider args={[0.55, 0.28, 0.28]} friction={0.6} />
        <CuboidCollider args={[0.2, 0.18, 0.2]} position={[0.66, 0.12, 0]} />
        <CuboidCollider args={[0.5, 0.2, 0.25]} position={[0, -0.45, 0]} friction={0.6} />
      </RigidBody>
      {you.leaves.map((L, j) => (
        <RigidBody key={'y' + j} ref={(b) => { leaves2.current[j] = b; }} position={[-50 - j, 50, 0]} rotation={[0, 0, L.a]} gravityScale={0} colliders={false} ccd
          enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]} collisionGroups={grp(G.leaf, G.body, G.cow, G.leaf, G.ball)}>
          <CuboidCollider args={[0.95 * K / 2, 0.42 * K / 2, 0.05]} friction={0.7} />
          <mesh geometry={box} material={leafMats[2 + (j % 3)]} scale={[0.95 * K, 0.42 * K, 0.06]} />
          <mesh geometry={box} material={mats.line} scale={[0.95 * K + 0.06, 0.42 * K + 0.06, 0.065]} />
        </RigidBody>
      ))}
      {you.balls.map((b, i) => (
        <RigidBody key={'yb' + i} ref={(r) => { balls2.current[i] = r; }} position={[-70 - i * 0.3, 70, 0]} gravityScale={0} colliders={false} ccd
          enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]} collisionGroups={grp(G.ball, G.body, G.cow, G.ball, G.leaf)} linearDamping={0.2}>
          <BallCollider args={[RB * K]} restitution={0.1} friction={0.5} />
          <mesh geometry={ballGeo} material={mats.amber} scale={K} />
        </RigidBody>
      ))}
      {ballStart.map((p, i) => (
        <RigidBody key={'b' + i} ref={(b) => { balls.current[i] = b; }} position={p} colliders={false} ccd enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]}
          collisionGroups={grp(G.ball, G.shelf, G.body, G.cow, G.ball)} linearDamping={0.2}>
          <BallCollider args={[RB]} restitution={0.15} friction={0.5} />
          <mesh ref={(m) => { ballMesh.current[i] = m; }} geometry={ballGeo} material={mats.amber} />
        </RigidBody>
      ))}
    </>
  );
};
