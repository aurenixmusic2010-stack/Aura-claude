import { useEffect, useRef, useState } from 'react';
import { continueRender, delayRender, useCurrentFrame } from 'remotion';
export const GLTest: React.FC = () => {
  const ref = useRef<HTMLCanvasElement>(null); const f = useCurrentFrame();
  const [h] = useState(() => delayRender('gl'));
  useEffect(() => {
    const gl = ref.current!.getContext('webgl2', { preserveDrawingBuffer: true });
    if (!gl) { document.title = 'NO WEBGL2'; continueRender(h); return; }
    const vs = `#version 300 es\nin vec2 p; void main(){ gl_Position = vec4(p,0.,1.); }`;
    const fs = `#version 300 es\nprecision highp float; out vec4 o; uniform float t; void main(){ vec2 u = gl_FragCoord.xy/vec2(1080.,1920.); float d = step(0.5, fract(u.x*20.+t)); o = vec4(u.x, u.y, d, 1.); }`;
    const sh = (type: number, src: string) => { const s = gl.createShader(type)!; gl.shaderSource(s, src); gl.compileShader(s); if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s) || ''); return s; };
    const pr = gl.createProgram()!; gl.attachShader(pr, sh(gl.VERTEX_SHADER, vs)); gl.attachShader(pr, sh(gl.FRAGMENT_SHADER, fs)); gl.linkProgram(pr); gl.useProgram(pr);
    const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 1,-1, -1,1, 1,1]), gl.STATIC_DRAW);
    const loc = gl.getAttribLocation(pr, 'p'); gl.enableVertexAttribArray(loc); gl.vertexAttribPointer(loc, 2, gl.FLOAT, false, 0, 0);
    gl.uniform1f(gl.getUniformLocation(pr, 't'), f * 0.1); gl.viewport(0, 0, 1080, 1920); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); gl.finish();
    continueRender(h);
  }, [f]);
  return <canvas ref={ref} width={1080} height={1920} style={{ width: 1080, height: 1920 }} />;
};
