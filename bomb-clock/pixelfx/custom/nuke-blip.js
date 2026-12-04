// A toy-sized mushroom-cloud blip for a data timeline (The Bomb Clock in Your Eyes, S03). Pure effect, 48 x 48.
import { fit, clamp, smooth, ease, rand, TAU } from "../../core/index.js";

export const meta = {
  name: "Nuke Blip",
  desc: "A toy-sized test blip: a two-frame white pop, a fireball that lifts on a thin stem into a small rolling cap, a puff of dust along the floor, then it all thins away.",
  tags: ["explosion", "nuke", "mushroom", "small", "chart", "one-shot"],
  size: [48, 48],
  origin: [24, 44],
  duration: 1.3,
  loop: false,
  fps: 30,
  bg: "ground",
  options: { palette: ["#16130F", "#5B2D2A", "#FF5A1F", "#EFE8D8"], seed: 1955 },
};

export function draw(p, t, o) {
  const F = fit(o.palette, 4), s = o.seed ?? 1;
  const fade = 1 - smooth(0.78, 1.28, t);
  if (fade <= 0) return;
  if (t < 0.067) {                                   // the hero frame: a white pop with a hot rim
    const r = 5 + 4 * (t / 0.067);
    p.circle(0, -9, r + 1, F[2]);
    return p.circle(0, -9, r, F[3]);
  }
  const u = clamp((t - 0.067) / 0.85), e = ease.outCubic(u);
  const capY = -9 - 15 * e, rx = 4.5 + 6.5 * e, ry = 2.6 + 2.6 * e;
  // dust along the floor, widening fast then drifting
  const dw = 3 + 15 * ease.outExpo(clamp(t / 0.7));
  p.ellipse(0, -1, dw, 1.6, F[1], 0.85 * fade);
  p.ellipse(0, -1, dw * 0.55, 1.1, F[0], 0.7 * fade);
  // the stem, thinning as it feeds the cap
  if (u > 0.08) p.beam(0, -1, 0, capY + ry * 0.7, 1.1 + 1.1 * (1 - u), F[1], fade);
  // the cap: puffs rolling round a flat torus, lit on top, dark underneath
  const n = 10;
  for (let i = 0; i < n; i++) {
    const a = (i / n) * TAU + u * 2.4, sn = Math.sin(a);
    const x = Math.cos(a) * rx * 0.82, y = capY + sn * ry * 0.55;
    const r = 1.8 + rand(i, s) * 1.4 + 0.8 * e;
    p.disc(x, y, r, sn < -0.2 ? F[2] : sn < 0.4 ? F[1] : F[0], fade);
  }
  p.disc(-1, capY - 0.8, rx * 0.42, u < 0.25 ? F[3] : F[2], 0.95 * fade);   // hot crown, cooling
  p.ellipse(0, capY + ry * 0.55, rx * 0.6, 1.0, F[0], 0.8 * fade);           // the dark hollow under the cap
  p.glow(0, capY, 12, F[2], 0.22 * (1 - u) * fade);
}
