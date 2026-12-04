// Pass 2: the shared riso print. Loads the pass-1 frame (three panels) and prints it with one WebGL2 shader.
import React, { useLayoutEffect, useRef } from 'react';
import { cancelRender, continueRender, delayRender, useCurrentFrame, getInputProps } from 'remotion';
import { FRAG, VERT, PAPER, INKS, sepInverse, printParams } from './riso';
import { SERVER } from '../tokens';
import { STAMP_FRAMES } from '../scenes';
import { S11_FREEZE } from '../scenes/S11';

// riso-print-hits: the press jolts (extra plate misregistration for 2 frames) when a stamp lands and on the S11 freeze
const KICKS = [...STAMP_FRAMES(), S11_FREEZE()];
const kick = (f: number) => (KICKS.some((k) => f - k >= 0 && f - k < 2) ? 3.5 : 0);

type GLState = { gl: WebGL2RenderingContext; prog: WebGLProgram; tex: WebGLTexture; loc: Record<string, WebGLUniformLocation | null> };
const states = new WeakMap<HTMLCanvasElement, GLState>();

const init = (cv: HTMLCanvasElement): GLState => {
  const gl = cv.getContext('webgl2', { preserveDrawingBuffer: true, premultipliedAlpha: false, antialias: false })!;
  if (!gl) throw new Error('WebGL2 unavailable (render with --gl=swangle)');
  const sh = (t: number, src: string) => {
    const s = gl.createShader(t)!; gl.shaderSource(s, src); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s) || 'shader');
    return s;
  };
  const prog = gl.createProgram()!;
  gl.attachShader(prog, sh(gl.VERTEX_SHADER, VERT)); gl.attachShader(prog, sh(gl.FRAGMENT_SHADER, FRAG)); gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(prog) || 'link');
  gl.useProgram(prog);
  const buf = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, buf);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
  const ap = gl.getAttribLocation(prog, 'aPos'); gl.enableVertexAttribArray(ap); gl.vertexAttribPointer(ap, 2, gl.FLOAT, false, 0, 0);
  const tex = gl.createTexture()!; gl.bindTexture(gl.TEXTURE_2D, tex);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
  const names = ['uTex', 'uRes', 'uFrame', 'uOff', 'uWeave', 'uStreak', 'uPins', 'uSepInv', 'uPaper', 'uInk', 'uTrap', 'uPanels', 'uVInk', 'uVAmb', 'uVBlu'];
  const loc: GLState['loc'] = {};
  for (const n of names) loc[n] = gl.getUniformLocation(prog, n) ?? gl.getUniformLocation(prog, n + '[0]');
  gl.uniformMatrix3fv(loc.uSepInv, false, sepInverse());
  gl.uniform3fv(loc.uPaper, new Float32Array(PAPER));
  gl.uniform3fv(loc.uInk, new Float32Array(INKS.flat()));
  const v = (k: number) => new Float32Array([0, 1, 2].map((ch) => Math.log(INKS[k][ch] / PAPER[ch])));
  gl.uniform3fv(loc.uVInk, v(0)); gl.uniform3fv(loc.uVAmb, v(1)); gl.uniform3fv(loc.uVBlu, v(2));
  gl.uniform1f(loc.uTrap, 0.82); gl.uniform1f(loc.uPanels, 3);
  gl.uniform2f(loc.uRes, 1080, 1920); gl.uniform1i(loc.uTex, 0);
  const st = { gl, prog, tex, loc }; states.set(cv, st); return st;
};

export const RisoPrint: React.FC = () => {
  const frame = useCurrentFrame();
  const ref = useRef<HTMLCanvasElement>(null);
  const { pass1Dir = 'out/pass1', offset = 0 } = getInputProps() as { pass1Dir?: string; offset?: number };
  useLayoutEffect(() => {
    const handle = delayRender(`riso print ${frame}`, { timeoutInMilliseconds: 120000 });
    const cv = ref.current!;
    const st = states.get(cv) ?? init(cv);
    const { gl, loc, tex } = st;
    const f = frame + offset;
    fetch(`${SERVER}/${pass1Dir}/${String(f).padStart(5, '0')}.png`)
      .then((r) => { if (!r.ok) throw new Error(`pass-1 frame ${f} missing`); return r.blob(); })
      .then((b) => createImageBitmap(b, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }))
      .then((bmp) => {
        gl.bindTexture(gl.TEXTURE_2D, tex);
        gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, bmp);
        const p = printParams(f, kick(f));
        gl.uniform1f(loc.uFrame, f);
        gl.uniform2fv(loc.uOff, new Float32Array(p.off));
        gl.uniform2f(loc.uWeave, p.weave[0], p.weave[1]);
        gl.uniform4fv(loc.uStreak, new Float32Array(p.streak));
        gl.uniform4fv(loc.uPins, new Float32Array(p.pins));
        gl.viewport(0, 0, 1080, 1920);
        gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
        gl.finish();
        bmp.close();
        continueRender(handle);
      })
      .catch((e) => cancelRender(e));
  }, [frame, pass1Dir, offset]);
  return <canvas ref={ref} width={1080} height={1920} style={{ width: 1080, height: 1920, display: 'block' }} />;
};
