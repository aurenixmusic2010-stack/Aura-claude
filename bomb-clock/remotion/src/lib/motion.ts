// Motion helpers adapted from video-shotcraft assets/lib/helpers/motion.ts (pure functions of the frame).
export const clamp = (x: number, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const seg = (f: number, a: number, b: number) => clamp((f - a) / Math.max(1e-6, b - a));
export const lerp = (a: number, b: number, t: number) => a + (b - a) * t;
export const easeOutCubic = (t: number) => 1 - Math.pow(1 - t, 3);
export const easeInCubic = (t: number) => t * t * t;
export const easeOutQuart = (t: number) => 1 - Math.pow(1 - t, 4);
export const easeOutExpo = (t: number) => (t >= 1 ? 1 : 1 - Math.pow(2, -10 * t));
/** Closed-form damped oscillation for recoil/settle tails (shotcraft dampedSettle). */
export const dampedSettle = (t: number, freq: number, damping: number) => (t <= 0 ? 0 : Math.exp(-damping * t) * Math.sin(2 * Math.PI * freq * t));
/** Entrance with ~6 % overshoot and an 8-frame settle (style §5): 0 -> 1.06 -> 1. */
export const overshoot = (f: number, start: number, inF = 7, settle = 8) => {
  if (f < start) return 0;
  const t = f - start;
  if (t < inF) return easeOutCubic(t / inF) * 1.06;
  const u = clamp((t - inF) / settle);
  return 1.06 - 0.06 * (u * u * (3 - 2 * u));
};
/** Step a frame to "twos" (15 drawings per second) for hand-drawn marks. */
export const onTwos = (f: number) => Math.floor(f / 2) * 2;
