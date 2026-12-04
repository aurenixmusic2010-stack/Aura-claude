// The shared riso print pass: one WebGL2 fragment shader over the composed pass-1 frame.
// Pass-1 frame = three 1080x1920 panels side by side:  [ A: tone on PAPER | B: solid ink (RGBA) | C: paper objects (RGBA) ]
//  A is separated into three ink plates (log-space unmixing against the palette) and screened as halftone;
//  B prints as solid ink (type, lines, stamps, sprites never break into dots); C lies on top unscreened (receipts, tape).
import { C, FPS } from '../tokens';
import { cues, voRms } from '../cues';
import { mulberry32 } from '../lib/rand';
import { splitAt } from '../motion';

export const PITCH = 9.0;                      // px at 1080 wide
export const ANGLES = [45, 15, 75];            // INK, AMBER, BLUE (degrees)

const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16) / 255);
export const PAPER = hex(C.PAPER);
export const INKS = [hex(C.INK), hex(C.AMBER), hex(C.BLUE)];

/** Column-major inverse of M, where column k = log(ink_k / paper). */
export const sepInverse = (): Float32Array => {
  const M = [0, 1, 2].map((k) => [0, 1, 2].map((ch) => Math.log(INKS[k][ch] / PAPER[ch])));   // M[k] = column k
  const a = [[M[0][0], M[1][0], M[2][0]], [M[0][1], M[1][1], M[2][1]], [M[0][2], M[1][2], M[2][2]]];   // row-major
  const det = a[0][0] * (a[1][1] * a[2][2] - a[1][2] * a[2][1]) - a[0][1] * (a[1][0] * a[2][2] - a[1][2] * a[2][0]) + a[0][2] * (a[1][0] * a[2][1] - a[1][1] * a[2][0]);
  const inv = [
    [(a[1][1] * a[2][2] - a[1][2] * a[2][1]) / det, (a[0][2] * a[2][1] - a[0][1] * a[2][2]) / det, (a[0][1] * a[1][2] - a[0][2] * a[1][1]) / det],
    [(a[1][2] * a[2][0] - a[1][0] * a[2][2]) / det, (a[0][0] * a[2][2] - a[0][2] * a[2][0]) / det, (a[0][2] * a[1][0] - a[0][0] * a[1][2]) / det],
    [(a[1][0] * a[2][1] - a[1][1] * a[2][0]) / det, (a[0][1] * a[2][0] - a[0][0] * a[2][1]) / det, (a[0][0] * a[1][1] - a[0][1] * a[1][0]) / det],
  ];
  // column-major for GLSL
  return new Float32Array([inv[0][0], inv[1][0], inv[2][0], inv[0][1], inv[1][1], inv[2][1], inv[0][2], inv[1][2], inv[2][2]]);
};

const smooth = (seed: number, t: number) => {         // smooth 1D value noise in [-1, 1]
  const i = Math.floor(t), f = t - i, u = f * f * (3 - 2 * f);
  const h = (n: number) => mulberry32(seed * 7919 + n * 104729)() * 2 - 1;
  return h(i) * (1 - u) + h(i + 1) * u;
};

export type PrintParams = { off: number[]; weave: [number, number]; streak: [number, number, number, number]; pins: number[] };

/** Everything that changes per frame, as a pure function of the frame number (deterministic, any order). */
export const printParams = (frame: number, extraKick = 0): PrintParams => {
  // misregistration: a new seeded offset every 4 frames, 1.5-4 px between plates, louder voice = a little more
  const step = Math.floor(frame / 4);
  const rnd = mulberry32(14 * 1000003 + step);
  const loud = Math.min(1, voRms(step * 4) / 1.0);
  const mag = 1.5 + 2.5 * (0.25 + 0.75 * loud) + extraKick;
  const off: number[] = [];
  const base = [rnd() * Math.PI * 2, rnd() * Math.PI * 2, rnd() * Math.PI * 2];
  // INK is the key plate (small drift); AMBER and BLUE sit 1.5-4 px away from it
  off.push(Math.cos(base[0]) * 0.4, Math.sin(base[0]) * 0.4);
  for (let k = 1; k < 3; k++) {
    const m = mag * (0.75 + 0.25 * rnd());
    off.push(Math.cos(base[k]) * m, Math.sin(base[k]) * m * 0.6);   // mostly horizontal, a little vertical
  }
  // kinetic plate split at some cuts: INK, AMBER and BLUE fly apart (up to 46 px) and snap back into register
  const sp = splitAt(frame) * 46;
  if (sp > 0) { off[1] -= 0.3 * sp; off[2] += sp; off[3] += 0.2 * sp; off[4] -= sp; off[5] += 0.2 * sp; }
  // gate weave: the whole print drifts up to 0.6 px, smooth noise
  const t = frame / FPS;
  const weave: [number, number] = [0.6 * smooth(3, t * 1.7), 0.6 * smooth(5, t * 1.3)];
  // feed streak: one faint horizontal streak every 2-3 s, lasting 2 frames
  const r2 = mulberry32(777);
  let at = 0, streak: [number, number, number, number] = [0, 0, 0, 0];
  for (let k = 0; k < 40; k++) {
    at += Math.round((2 + r2()) * FPS);
    const y = 120 + r2() * 1680, h = 2 + r2() * 5, s = 0.16 + r2() * 0.12;
    if (frame >= at && frame < at + 2) { streak = [y, h, s, 1]; break; }
    if (at > frame) break;
  }
  // pinholes: 12 candidates per frame; the shader keeps only those that land in large ink fills
  const r3 = mulberry32(999 + frame * 31);
  const pins: number[] = [];
  for (let k = 0; k < 12; k++) pins.push(40 + r3() * 1000, 40 + r3() * 1840, 0.9 + r3() * 1.1, 1);
  return { off, weave, streak, pins };
};

export const VERT = `#version 300 es
in vec2 aPos; void main(){ gl_Position = vec4(aPos, 0.0, 1.0); }`;

export const FRAG = `#version 300 es
precision highp float;
uniform sampler2D uTex;
uniform vec2 uRes;
uniform float uFrame;
uniform vec2 uOff[3];
uniform vec2 uWeave;
uniform vec4 uStreak;
uniform vec4 uPins[12];
uniform mat3 uSepInv;
uniform vec3 uPaper;
uniform vec3 uInk[3];
uniform float uTrap;
uniform float uPanels;          // 3.0 normally
out vec4 outColor;
const float PITCH = ${PITCH.toFixed(1)};
const vec3 ANG = vec3(${ANGLES.map((a) => (a * Math.PI / 180).toFixed(6)).join(', ')});

float hash12(vec2 p){ vec3 p3 = fract(vec3(p.xyx) * .1031); p3 += dot(p3, p3.yzx + 33.33); return fract((p3.x + p3.y) * p3.z); }
float vnoise(vec2 p){ vec2 i = floor(p), f = fract(p); vec2 u = f*f*(3.-2.*f);
  return mix(mix(hash12(i), hash12(i+vec2(1,0)), u.x), mix(hash12(i+vec2(0,1)), hash12(i+vec2(1,1)), u.x), u.y); }

vec4 panel(float k, vec2 p){
  vec2 q = clamp(p, vec2(0.5), uRes - 0.5);
  return texture(uTex, vec2((q.x + k * uRes.x) / (uRes.x * uPanels), q.y / uRes.y));
}
// Separation with gray-component replacement: INK takes the neutral darkness first, AMBER and BLUE solve the rest
// (non-negative least squares), and a few alternating passes settle it. A plain 3x3 unmix is ill-conditioned here,
// because AMBER + BLUE is almost INK.
uniform vec3 uVInk; uniform vec3 uVAmb; uniform vec3 uVBlu;
vec3 separate(vec3 c){
  vec3 x = log(max(c, vec3(1.0/255.0)) / uPaper);
  float k = 0.0, a = 0.0, b = 0.0;
  for (int it = 0; it < 5; it++) {
    vec3 rk = (x - a * uVAmb - b * uVBlu) / uVInk;
    k = clamp(min(rk.x, min(rk.y, rk.z)), 0.0, 1.0);
    vec3 r = x - k * uVInk;
    float aa = dot(uVAmb, uVAmb), bb = dot(uVBlu, uVBlu), ab = dot(uVAmb, uVBlu);
    float ra = dot(uVAmb, r), rb = dot(uVBlu, r);
    float det = aa * bb - ab * ab;
    a = (bb * ra - ab * rb) / det; b = (aa * rb - ab * ra) / det;
    if (a < 0.0) { a = 0.0; b = rb / bb; }
    if (b < 0.0) { b = 0.0; a = max(0.0, ra / aa); }
    a = clamp(a, 0.0, 1.0); b = clamp(b, 0.0, 1.0);
  }
  return vec3(k, a, b);
}
float screenDot(float c, vec2 p, float ang, float k){
  if (c < 0.004) return 0.0;
  if (c > 0.965) return 1.0;
  float s = sin(ang), co = cos(ang);
  vec2 q = mat2(co, s, -s, co) * p / PITCH;
  float spot = 0.5 + 0.25 * (cos(6.2831853 * q.x) + cos(6.2831853 * q.y));
  // irregular dot edges: fixed paper tooth + a little per-print boil
  float n = (vnoise(p * 0.85 + k * 31.7) - 0.5) * 0.11 + (hash12(p * 0.71 + vec2(uFrame * 1.37, k * 9.1)) - 0.5) * 0.035;
  float t = 1.0 - pow(c, 0.82) + n;
  float w = fwidth(spot) * 0.8 + 1e-4;
  return smoothstep(t - w, t + w, spot);
}
float inkAt(vec2 p){   // total coverage (any plate) at p, used to find large fills for pinholes
  vec3 a = separate(panel(0.0, p).rgb); vec4 b = panel(1.0, p);
  vec3 cb = separate(b.rgb) * b.a;
  return max(max(max(a.x, a.y), a.z), max(max(cb.x, cb.y), cb.z));
}
// how dark the tone plate is around p (INK plus most of BLUE; AMBER counts as light so INK type stays on it)
float darkAt(vec2 p){
  float d = 0.0;
  for (int i = 0; i < 5; i++) {
    vec2 o = i == 1 ? vec2(10., 0.) : (i == 2 ? vec2(-10., 0.) : (i == 3 ? vec2(0., 10.) : (i == 4 ? vec2(0., -10.) : vec2(0.))));
    vec3 sp = separate(panel(0.0, p + o).rgb);
    d += sp.x + 0.75 * sp.z;
  }
  return d / 5.0;
}
void main(){
  vec2 px = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y);
  vec2 p = px + uWeave;
  vec3 cov;
  for (int k = 0; k < 3; k++) {
    vec2 pk = p - uOff[k];
    vec3 ta = panel(0.0, pk).rgb;
    vec3 ca = all(lessThan(abs(ta - uPaper), vec3(0.6 / 255.0))) ? vec3(0.0) : separate(ta);
    vec4 b = panel(1.0, pk);
    // auto-knockout type: pure green = INK glyph, pure cyan = AMBER glyph (see tokens.KO)
    bool special = b.a > 0.003 && b.g > 0.55 && b.r < 0.4;
    float koI = (special && b.b < 0.45) ? b.a : 0.0;
    float koA = (special && b.b >= 0.45) ? b.a : 0.0;
    vec3 cb = (special || b.a < 0.002) ? vec3(0.0) : separate(b.rgb) * b.a;
    float tone = ca[k], solid = cb[k];
    if (special) {
      float t = smoothstep(0.30, 0.50, darkAt(pk));   // dark ground: knock the glyph out to paper
      tone *= 1.0 - max(koI, koA) * t;
      if (k == 0) solid = koI * (1.0 - t);             // light ground: print it in INK
      if (k == 1) solid = koA;                         // AMBER always prints (on the knocked-out paper when dark)
    }
    float sc = screenDot(tone, pk, ANG[k], float(k));
    cov[k] = 1.0 - (1.0 - sc) * (1.0 - solid);
  }
  // uneven ink laydown (fixed per plate) and trapping: blue laid over amber takes a little less
  cov.x *= 1.0 - 0.05 * vnoise(p / 37.0 + 3.0);
  cov.y *= 1.0 - 0.06 * vnoise(p / 43.0 + 11.0);
  cov.z *= (1.0 - 0.06 * vnoise(p / 41.0 + 23.0)) * mix(1.0, uTrap, cov.y);
  // feed streak: a faint horizontal band of starved ink, 2 frames every 2-3 s
  if (uStreak.w > 0.5) { float d = abs(p.y - uStreak.x); cov *= 1.0 - uStreak.z * (1.0 - smoothstep(0.0, uStreak.y, d)); }
  // pinholes: tiny paper specks, only inside large ink fills
  for (int i = 0; i < 12; i++) {
    vec4 pin = uPins[i];
    float d = length(p - pin.xy);
    if (d < pin.z + 1.0) {
      float big = min(min(inkAt(pin.xy + vec2(6., 0.)), inkAt(pin.xy - vec2(6., 0.))), min(inkAt(pin.xy + vec2(0., 6.)), inkAt(pin.xy - vec2(0., 6.))));
      float hole = smoothstep(pin.z + 0.6, pin.z - 0.6, d) * step(0.88, big);
      cov *= 1.0 - hole;
    }
  }
  // paper: fixed mottling (8 %) and fresh grain every frame (6 %), both multiply
  float mott = 0.6 * vnoise(p / 170.0) + 0.4 * vnoise(p / 55.0 + 7.0);
  float grain = hash12(px + vec2(uFrame * 17.31, uFrame * 9.13));
  vec3 paper = uPaper * (1.0 - 0.08 * mott) * (1.0 - 0.06 * grain);
  vec3 col = paper;
  for (int k = 0; k < 3; k++) col *= mix(vec3(1.0), uInk[k] / uPaper, cov[k]);
  // paper objects (receipts, tape) lie on top, unscreened, sharing a little of the sheet's grain
  vec4 o = panel(2.0, px + uWeave);
  vec3 oc = o.rgb * (1.0 - 0.035 * grain) * (1.0 - 0.03 * mott);
  col = mix(col, oc, o.a);
  outColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}`;
