// S08 THE HEART: 100 blocks in an anatomical-ish, symmetrical heart silhouette. Pulses on the music's heartbeat kicks.
// Each counted year (25 -> 75) a block is replaced with probability = the real renewal rate x 6 (visibility; see BUILD_NOTES):
// the old block drops out under gravity, a new AMBER block slides into its socket.
import * as THREE from 'three';
import React, { useMemo, useRef } from 'react';
import { OrthographicCamera } from '@react-three/drei';
import { CuboidCollider, RigidBody, RapierRigidBody, interactionGroups } from '@react-three/rapier';
import { HEX, tint, toon, outline, mulberry32, useOnFrame, addProbe, useCues, useProject } from './common';

const CELL = 1.0, BLOCK = 0.9;
const ZOOM = 46;                       // px per unit
const HEART_X = -2.39, HEART_Y = -2.05; // heart centre in world units: left of centre (gauge on the right), below the counter + headline
export const RATE_SCALE = 1;   // the brief asked for 6x; at 6x ~89 % would be replaced by 75, contradicting F8 (see BUILD_NOTES)

/** 100 cells of a symmetric, anatomical-ish heart: two atria lobes, a ventricle cone, three vessel stubs. */
export const heartCells = (): [number, number][] => {
  const sdf = (x: number, y: number) => {
    const lobe = Math.min(Math.hypot(x - 2.7, y - 2.0) - 3.05, Math.hypot(x + 2.7, y - 2.0) - 3.05);
    // ventricle cone: from the lobes down to a pointed apex at y = -7.2
    const k = (y + 7.2) / 9.2;
    const cone = y < 3.2 && y > -7.2 ? Math.abs(x) - (0.25 + 5.55 * Math.pow(Math.max(0, k), 0.62)) : 99;
    const body = Math.min(lobe, cone);
    const aorta = Math.abs(x) <= 1.0 && y >= 3.5 && y <= 7.2 ? -0.5 : 99;
    const side = Math.abs(Math.abs(x) - 3.0) <= 0.5 && y >= 4.5 && y <= 6.2 ? -0.5 : 99;
    return Math.min(body, aorta, side);
  };
  const units: { cells: [number, number][]; d: number }[] = [];
  for (let iy = -8; iy <= 8; iy++) {
    units.push({ cells: [[0, iy]], d: sdf(0, iy) });
    for (let ix = 1; ix <= 8; ix++) units.push({ cells: [[ix, iy], [-ix, iy]], d: sdf(ix, iy) });
  }
  units.sort((a, b) => a.d - b.d || a.cells.length - b.cells.length);
  const out: [number, number][] = [];
  for (const u of units) {
    if (out.length + u.cells.length > 100) continue;
    if (u.d > 0.6) break;
    out.push(...u.cells);
    if (out.length === 100) break;
  }
  return out;
};

export const S08: React.FC = () => {
  const cues = useCues();
  const sc = cues.scenes.find((s: any) => s.id === 'S08');
  const N = sc.end - sc.start;
  const cells = useMemo(heartCells, []);
  const project = useProject();
  const yr0 = cues.marks.S08_one_percent.start - sc.start;
  const yr1 = Math.min(N - 10, cues.marks.S08_replaced.end - sc.start);
  const beats: number[] = cues.heartbeat.map((h: number) => h - sc.start);
  const pulse = (f: number) => {
    let s = 1;
    for (const b of beats) { const t = f - b; if (t >= 0 && t <= 8) s = Math.max(s, 1 + 0.06 * Math.sin((Math.PI * t) / 8)); }
    return s;
  };
  // the replacement schedule (seeded): year y happens at frame yr0 + (y-25)/50 * (yr1-yr0)
  const swaps = useMemo(() => {
    const r = mulberry32(8); const alive = cells.map((_, i) => i); const ev: { i: number; f: number; year: number }[] = [];
    for (let y = 26; y <= 75; y++) {
      const rate = (0.01 + (0.0045 - 0.01) * (y - 25) / 50) * RATE_SCALE;
      const f = Math.round(yr0 + ((y - 25) / 50) * (yr1 - yr0));
      for (const i of [...alive]) if (r() < rate) { ev.push({ i, f, year: y }); alive.splice(alive.indexOf(i), 1); }
    }
    return ev;
  }, [cells]);
  const swapOf = useMemo(() => new Map(swaps.map((s) => [s.i, s])), [swaps]);
  const shade = useMemo(() => { const r = mulberry32(5); return cells.map(() => [0.42, 0.26, 0.14][Math.floor(r() * 3)]); }, [cells]);
  const sock = useRef<(RapierRigidBody | null)[]>([]);
  const newb = useRef<(RapierRigidBody | null)[]>([]);
  const fall = useRef<(RapierRigidBody | null)[]>([]);
  const home = (i: number, f: number) => {
    const s = pulse(f); const [cx, cy] = cells[i];
    return { x: HEART_X + cx * CELL * s, y: HEART_Y + cy * CELL * s, z: 0 };
  };
  useOnFrame((f) => {
    cells.forEach((_, i) => {
      const sw = swapOf.get(i);
      const h = home(i, f);
      if (!sw || f < sw.f) {
        sock.current[i]?.setNextKinematicTranslation(h);
      } else {
        sock.current[i]?.setNextKinematicTranslation({ x: 0, y: -500, z: 0 });
        const t = Math.min(1, (f - sw.f) / 8); const e = 1 - Math.pow(1 - t, 3);
        newb.current[i]?.setNextKinematicTranslation({ x: h.x + (1 - e) * 9, y: h.y + (1 - e) * 0.6, z: 0.2 });
        const fb = fall.current[i];
        if (fb && f === sw.f) {
          fb.setTranslation({ x: h.x, y: h.y, z: 1.2 }, true); fb.setGravityScale(1, true);
          const r = mulberry32(i * 31)();
          fb.setLinvel({ x: (h.x - HEART_X) * 0.8 + (r - 0.5) * 2, y: 2 + r * 2, z: 0 }, true); fb.setAngvel({ x: 0, y: 0, z: (r - 0.5) * 8 }, true);
        }
      }
    });
  });
  addProbe('year', (f) => 25 + 50 * Math.min(1, Math.max(0, (f - yr0) / (yr1 - yr0))));
  addProbe('replaced', (f) => swaps.filter((s) => s.f <= f).length);
  addProbe('heart_bbox_px', () => {
    const xs = cells.map((c) => HEART_X + c[0]), ys = cells.map((c) => HEART_Y + c[1]);
    const a = project(new THREE.Vector3(Math.min(...xs) - 0.5, Math.max(...ys) + 0.5, 0)), b = project(new THREE.Vector3(Math.max(...xs) + 0.5, Math.min(...ys) - 0.5, 0));
    return [a[0], a[1], b[0], b[1]];
  });
  const box = useMemo(() => new THREE.BoxGeometry(BLOCK, BLOCK, BLOCK), []);
  const mats = useMemo(() => ({ amber: toon(tint({ AMBER: 0.92 })), line: outline(0) }), []);
  const greys = useMemo(() => [0.42, 0.26, 0.14].map((c) => toon(tint({ INK: c }))), []);
  const FLOOR_Y = -18.33;
  const groupsHeart = interactionGroups(0, []);          // sockets collide with nothing
  const groupsFall = interactionGroups(1, [1, 2]);       // fallen blocks: each other + floor
  return (
    <>
      <OrthographicCamera makeDefault position={[0, 0, 50]} zoom={ZOOM} near={0.1} far={200} />
      <ambientLight intensity={0.9} />
      <directionalLight position={[-6, 9, 10]} intensity={2.2} />
      {cells.map((c, i) => {
        const h = home(i, 0); const g = greys[[0.42, 0.26, 0.14].indexOf(shade[i])];
        return (
          <React.Fragment key={i}>
            <RigidBody ref={(r) => { sock.current[i] = r; }} type="kinematicPosition" position={[h.x, h.y, 0]} colliders={false} collisionGroups={groupsHeart}>
              <mesh geometry={box} material={g} /><mesh geometry={box} material={mats.line} scale={1.13} />
            </RigidBody>
            {swapOf.has(i) && (
              <>
                <RigidBody ref={(r) => { newb.current[i] = r; }} type="kinematicPosition" position={[30, 0, 0.2]} colliders={false} collisionGroups={groupsHeart}>
                  <mesh geometry={box} material={mats.amber} /><mesh geometry={box} material={mats.line} scale={1.13} />
                </RigidBody>
                <RigidBody ref={(r) => { fall.current[i] = r; }} type="dynamic" position={[-40 - i, 40, 1.2]} gravityScale={0} colliders={false}
                  enabledTranslations={[true, true, false]} enabledRotations={[false, false, true]} collisionGroups={groupsFall} linearDamping={0.05}>
                  <CuboidCollider args={[BLOCK / 2, BLOCK / 2, BLOCK / 2]} restitution={0.15} friction={0.8} />
                  <mesh geometry={box} material={g} /><mesh geometry={box} material={mats.line} scale={1.13} />
                </RigidBody>
              </>
            )}
          </React.Fragment>
        );
      })}
      {/* floor and walls for the pile of replaced blocks (invisible) */}
      <RigidBody type="fixed" collisionGroups={interactionGroups(2, [1])}>
        <CuboidCollider args={[12, 0.5, 3]} position={[0, FLOOR_Y, 1.2]} />
        <CuboidCollider args={[0.5, 10, 3]} position={[-12.2, FLOOR_Y + 9, 1.2]} />
        <CuboidCollider args={[0.5, 10, 3]} position={[12.2, FLOOR_Y + 9, 1.2]} />
      </RigidBody>
    </>
  );
};
