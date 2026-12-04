// status/frozen acted out on a disc instead of the stock character: frost over the lens nucleus (S10).
// node pixelfx/render_custom.mjs   (uses the pixelfx checkout's own render library)
import { loadEffect, renderFrames, spriteSheet, contactSheet, save } from '/home/user/repos/pixelfx/tools/lib/fxlib.mjs';
const R = 15;                                        // disc radius in px (matches the nucleus at 2x display)
const w = 2 * R + 1, h = 2 * R + 1, data = new Uint8Array(w * h), pixels = new Uint32Array(w * h);
const AMBER = 0xff1f5aff;                            // ABGR little-endian of #FF5A1F (the disc's own colour, recoloured by the effect)
for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if ((x - R) ** 2 + (y - R) ** 2 <= R * R) { data[y * w + x] = 1; }   // empty pixels: only the frost is drawn, the nucleus itself stays in the plate
const actor = { mask: { w, h, data }, pixels, x: -R, y: -h, w, h, k: 2, head: [0, -h], chest: [0, -R] };
const fx = await loadEffect('status/frozen');
const r = renderFrames(fx, { seed: 10, options: { palette: ['#16130F', '#2F5DA8', '#EFE8D8'], actor } });
const dir = '/home/user/bomb-clock/pixelfx/sheets/status/frozen-disc';
const s = spriteSheet(fx, r, 'frozen-disc');
save(`${dir}/frozen-disc.png`, s.png); save(`${dir}/frozen-disc.json`, JSON.stringify(s.json, null, 1));
save(`${dir}/contact.png`, contactSheet(fx, r, { max: 12 }));
console.log('frozen-disc', r.n, 'frames', r.w + 'x' + r.h);
