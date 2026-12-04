"""Manim plates for The Bomb Clock in Your Eyes. Every keyed moment reads its frame from analysis/cues.json.

  manim --config_file manim/config.cfg -r 3400,1920 manim/scenes.py BombCurve   (S03 then S12: one scene, two cut points)
  manim --config_file manim/config.cfg manim/scenes.py RingClock                 (S02)
  manim --config_file manim/config.cfg manim/scenes.py CellToDNA                 (S05)

Each scene is driven by one frame tracker that runs linearly over the scene's film frames, so frame k of the
PNG sequence is film frame start + k. Text is never drawn here (labels live in the Remotion layers); no LaTeX.
Pixels: frame height 8 units = 1920 px -> 240 px per unit; stroke_width w draws about 2.4 * w px.
"""
import json, math, os
import numpy as np
from manim import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUES = json.load(open(os.path.join(ROOT, 'analysis', 'cues.json')))
SC = {s['id']: s for s in CUES['scenes']}
MK = CUES['marks']
BEATS = CUES['beats']
PAPER, PAPER_DEEP, INK, AMBER, BLUE = '#EFE8D8', '#D9CFBA', '#16130F', '#FF5A1F', '#2F5DA8'
PX = 240.0
SW = lambda px: px / 2.4                                  # stroke width for a line `px` pixels thick

def beat_after(f): return next((b for b in BEATS if b >= f), f)
def seg(x, a, b): return min(1.0, max(0.0, (x - a) / max(1e-9, b - a)))
def ease_out(u, p=3): return 1 - (1 - u) ** p
def smoothstep(u): return u * u * (3 - 2 * u)

def tint(**cov):
    """paper printed with inks at coverages (same model as the print pass), as a hex string"""
    h = lambda s: np.array([int(s[i:i + 2], 16) / 255 for i in (1, 3, 5)])
    P = h(PAPER); o = P.copy()
    for k, c in cov.items(): o = o * (h({'INK': INK, 'AMBER': AMBER, 'BLUE': BLUE}[k]) / P) ** c
    o = np.clip(o, 0, 1); return '#%02X%02X%02X' % tuple(int(round(v * 255)) for v in o)

class FrameScene(MovingCameraScene):
    """A scene whose every frame is a pure function of a film-frame tracker."""
    W_PX, H_PX = 1080, 1920
    def p(self, x, y):                                    # pixel coords (y down) -> scene coords
        return np.array([(x - self.W_PX / 2) / PX, (self.H_PX / 2 - y) / PX, 0.0])
    def run(self, n):
        self.frame_t = ValueTracker(0)
        self.build()
        self.play(self.frame_t.animate.set_value(n), run_time=n / 30.0, rate_func=linear)
    @property
    def f(self): return self.frame_t.get_value()

# ---------------------------------------------------------------------------------------------- the bomb curve
CURVE = json.load(open(os.path.join(ROOT, 'research', 'bomb_curve.json')))
YEARS = np.array(CURVE['year']); F14C = np.array(CURVE['F14C'])
CHART = {'w': 3400, 'h': 1920, 'x0': 100.0, 'px_per_year': 38.0, 'year0': 1940.0, 'y_at_09': 1180.0, 'y_at_20': 540.0}
def cx(year): return CHART['x0'] + (year - CHART['year0']) * CHART['px_per_year']
def cy(v): return CHART['y_at_09'] - (v - 0.9) / 1.1 * (CHART['y_at_09'] - CHART['y_at_20'])
def f14c(year): return float(np.interp(year, YEARS, F14C))
TOP = 1963.99                                              # the plotted curve tops out at the turn of 1963/64

def pen_keys():
    """(local frame, year) keys: 1955 on '1955', one year per Geiger blip, the top on a beat, then the fall in S12."""
    s3 = SC['S03']; n3 = s3['end'] - s3['start']
    a1955 = MK['S03_1955']['start'] - s3['start']
    blips = [b - s3['start'] for b in CUES['blips']]
    land = beat_after(CUES['blips'][-1] + 18) - s3['start']    # top of the curve lands on the next beat with room to climb
    keys = [(0, 1940.0), (a1955, 1955.0)]
    yrs = np.linspace(1955, 1963, len(blips)) if len(blips) > 1 else [1963]
    for b, y in zip(blips, yrs): keys.append((max(b, keys[-1][0] + 1), float(round(y))))
    keys.append((land, TOP))
    s12 = SC['S12']; n12 = s12['end'] - s12['start']
    keys.append((n3, TOP))
    keys.append((n3 + n12 - 8, 2025.0))
    return keys, land, n3, n12

def pen_year(k, keys):
    """step-ups with a 3-frame ease after each blip; smooth elsewhere; S12 follows the timeline-travel curve."""
    if k <= keys[0][0]: return keys[0][1]
    for (f0, y0), (f1, y1) in zip(keys[:-1], keys[1:]):
        if k <= f1:
            if f1 - f0 <= 12 and y1 - y0 <= 1.01:            # a blip step: quick ease-out
                u = ease_out(seg(k, f0, f0 + 3), 2)
            elif y0 >= TOP - 1e-6 and y1 > y0:                 # S12 truck: slow start, sprint, brake (shotcraft timeline-travel)
                u = seg(k, f0, f1); u = np.interp(u, [0, .15, .88, 1], [0, .055, .9, 1])
            elif y1 == TOP:                                    # the final climb to the top: ease-out
                u = ease_out(seg(k, f0, f1), 2.2)
            else:
                u = smoothstep(seg(k, f0, f1))
            return y0 + (y1 - y0) * u
    return keys[-1][1]

class BombCurve(FrameScene):
    W_PX, H_PX = CHART['w'], CHART['h']
    def build(self):
        keys, land, n3, n12 = pen_keys()
        self.keys, self.land, self.n3 = keys, land, n3
        P = lambda year, v: self.p(cx(year), cy(v))
        axes = VGroup(
            Line(self.p(cx(1940), cy(0.9)), self.p(cx(2025) + 24, cy(0.9)), stroke_width=SW(1.5), color=INK),
            Line(self.p(cx(1940), cy(0.9)), self.p(cx(1940), cy(2.0)), stroke_width=SW(1.5), color=INK))
        for y in range(1940, 2026, 5):
            L = 12 if y % 10 == 0 else 6
            axes.add(Line(self.p(cx(y), cy(0.9)), self.p(cx(y), cy(0.9) + L), stroke_width=SW(1.5), color=INK))
        for v in (1.0, 1.5, 2.0):
            axes.add(Line(self.p(cx(1940) - 10, cy(v)), self.p(cx(1940), cy(v)), stroke_width=SW(1.5), color=INK))
        self.add(axes)
        def curve():
            y = pen_year(self.f, keys)
            g = VGroup()
            for lo, hi, col in ((1940.0, min(y, TOP), INK), (TOP, y, BLUE)):
                if hi <= lo + 1e-6: continue
                ys = np.concatenate([YEARS[(YEARS > lo) & (YEARS < hi)], [hi]]); ys = np.concatenate([[lo], ys])
                pts = [P(t, f14c(t)) for t in ys]
                m = VMobject(stroke_width=SW(3), color=col); m.set_points_as_corners(pts); g.add(m)
            return g
        def pen():
            y = pen_year(self.f, keys)
            return Dot(P(y, f14c(y)), radius=6 / PX, color=INK)
        def peak():
            t = self.f - land
            if t < 0: return VGroup()
            s = 1.35 - 0.35 * ease_out(seg(t, 0, 4)) if t < 4 else 1.0 + 0.04 * math.exp(-(t - 4) / 3) * math.sin((t - 4) * 1.4)
            return Dot(P(TOP, f14c(TOP)), radius=11 * s / PX, color=AMBER)
        def baseline():                                         # S12: a small dashed baseline at 1.0 lights up at the 2021 crossing
            k = self.f - n3
            cross = next(i for i in range(n12 + 60) if pen_year(n3 + i, keys) >= CURVE['cross_1_0_year']) if k >= 0 else 1e9
            if k < cross - 2: return VGroup()
            u = ease_out(seg(k, cross - 2, cross + 6))
            return DashedLine(self.p(cx(2009), cy(1.0)), self.p(cx(2009) + (cx(2025.5) - cx(2009)) * u, cy(1.0)),
                              dash_length=10 / PX, dashed_ratio=0.55, stroke_width=SW(2), color=INK)
        self.add(always_redraw(curve), always_redraw(baseline), always_redraw(pen), always_redraw(peak))

    def construct(self):
        s3, s12 = SC['S03'], SC['S12']
        n = (s3['end'] - s3['start']) + (s12['end'] - s12['start'])
        keys, land, n3, n12 = pen_keys()
        cross = next(i for i in range(n12 + 60) if pen_year(n3 + i, keys) >= CURVE['cross_1_0_year'])
        json.dump({**CHART, 'top_year': TOP, 'top_value': f14c(TOP), 'land_frame': SC['S03']['start'] + land,
                   'pen': [round(pen_year(k, keys), 4) for k in range(n)], 's03': [s3['start'], s3['end']], 's12': [s12['start'], s12['end']],
                   'cross_frame': s12['start'] + cross, 'cross_year': CURVE['cross_1_0_year']},
                  open(os.path.join(ROOT, 'manim', 'bombcurve_layout.json'), 'w'))
        self.run(n)

# ---------------------------------------------------------------------------------------------- the ring clock (S02)
RING = {'cx': 540.0, 'cy': 1010.0, 'r': 430.0}                 # the face-on lens as Remotion places it in S02
class RingClock(FrameScene):
    def build(self):
        s2 = SC['S02']; st = s2['start']; n = s2['end'] - st
        a = MK['S02_its_also_a']['start'] - st; clock = MK['S02_clock']['start'] - st
        sweep0 = n - 20                                          # the hand sweeps once in 20 frames, linear, ending on the cut
        C = self.p(RING['cx'], RING['cy'])
        def ticks():
            k = math.floor(self.f / 2) * 2                       # drawn on twos
            m = int(np.clip((k - a) / max(1, (clock - a)) * 12, 0, 12))
            g = VGroup()
            for i in range(m):
                ang = math.pi / 2 - i * math.tau / 12
                r0, r1 = RING['r'] + 18, RING['r'] + (64 if i % 3 == 0 else 44)
                jit = (hash((i, k // 2)) % 7 - 3) * 0.35          # a hand-drawn tremble on each drawing
                g.add(Line(C + np.array([math.cos(ang), math.sin(ang), 0]) * r0 / PX, C + np.array([math.cos(ang + jit / 400), math.sin(ang + jit / 400), 0]) * r1 / PX,
                           stroke_width=SW(7 if i % 3 == 0 else 4.5), color=INK))
            return g
        def hand():
            k = self.f
            if k < sweep0 - 4: return VGroup()
            ang = math.pi / 2 - math.tau * seg(k, sweep0, sweep0 + 20)
            tip = C + np.array([math.cos(ang), math.sin(ang), 0]) * (RING['r'] - 40) / PX
            # an INK hand with a paper edge, so it reads on the dark lens (the paper is a knockout in print)
            return VGroup(Line(C, tip, stroke_width=SW(13), color=PAPER), Line(C, tip, stroke_width=SW(5), color=INK),
                          Dot(C, radius=13 / PX, color=PAPER), Dot(C, radius=9 / PX, color=INK))
        self.add(always_redraw(ticks), always_redraw(hand))
    def construct(self):
        s2 = SC['S02']; self.run(s2['end'] - s2['start'])

# ---------------------------------------------------------------------------------------------- the cell becomes DNA (S05)
class CellToDNA(FrameScene):
    def build(self):
        s5 = SC['S05']; st = s5['start']; n = s5['end'] - st
        born = MK['S05_born']['start'] - st                       # the split completes on "born"
        div0 = born - 20
        dive0, dive1 = born + 4, born + 18                         # camera dives into the right daughter
        lock0 = MK['S05_locks']['start'] - st; dna = MK['S05_dna']['start'] - st
        rungs0 = dive1 + 1
        FILL = tint(INK=.16, BLUE=.22); NUC = tint(INK=.35, BLUE=.3)
        C = self.p(540, 880); R = 230 / PX
        def cell():
            k = self.f
            if k >= dive1:                                          # inside the daughter: its membrane rings the frame
                return VGroup(Circle(radius=640 / PX, stroke_width=SW(6), color=INK, fill_color=tint(INK=.08, BLUE=.12), fill_opacity=1).move_to(self.p(540, 900)))
            u = seg(k, div0, born)
            e = u ** 2.2                                            # ease in, then a wobble on the split
            wob = 0.0 if k < born else 0.06 * math.exp(-(k - born) / 4) * math.sin((k - born) * 1.9)
            d = (0.0 + 1.05 * e) * R
            g = VGroup()
            if u < 1:                                               # one cell pinching: two circles joined by a waist
                for sgn in (-1, 1):
                    g.add(Circle(radius=R * (1 - 0.18 * e), stroke_width=SW(5), color=INK, fill_color=FILL, fill_opacity=1).move_to(C + np.array([sgn * d, 0, 0])))
                if e < 0.95:
                    g.add(Ellipse(width=2 * d + 0.2, height=2 * R * (1 - 0.95 * e) * 0.9, stroke_width=0, fill_color=FILL, fill_opacity=1).move_to(C))
            else:
                for sgn in (-1, 1):
                    g.add(Ellipse(width=2 * R * 0.82 * (1 + wob), height=2 * R * 0.82 * (1 - wob), stroke_width=SW(5), color=INK, fill_color=FILL, fill_opacity=1)
                          .move_to(C + np.array([sgn * 1.05 * R, 0, 0])))
            for sgn in (-1, 1):                                    # nuclei
                g.add(Circle(radius=R * 0.26, stroke_width=SW(3), color=INK, fill_color=NUC, fill_opacity=1).move_to(C + np.array([sgn * max(d, 0.0001) * 1.0, 0, 0]) if u > 0 else C))
            return g
        def ladder():
            k = self.f
            if k < rungs0: return VGroup()
            kk = math.floor(k / 2) * 2                              # drawn on twos
            nr = int(np.clip((kk - rungs0) / 2.2, 0, 16))
            g = VGroup(); top = 470; step = 58
            for i in range(nr):
                y = top + i * step
                ph = i * 0.62
                xl, xr = 540 - 190 * math.cos(ph), 540 + 190 * math.cos(ph)
                g.add(Line(self.p(xl, y), self.p(xr, y), stroke_width=SW(5), color=INK))
                g.add(Dot(self.p(xl, y), radius=9 / PX, color=INK), Dot(self.p(xr, y), radius=9 / PX, color=INK))
                if k >= lock0 + i * 1.6:                            # AMBER atoms click in on "locks", each locked rung gets a padlock
                    g.add(Dot(self.p(540, y), radius=12 / PX, color=AMBER))
                    px = max(xl, xr) + 34
                    lock = VGroup(Rectangle(width=22 / PX, height=17 / PX, stroke_width=SW(3), color=INK, fill_color=INK, fill_opacity=1).move_to(self.p(px, y + 4)),
                                  Arc(radius=7.5 / PX, start_angle=0, angle=PI, stroke_width=SW(3.2), color=INK).move_to(self.p(px, y - 8)))
                    g.add(lock)
            # the two backbones
            if nr > 1:
                for sgn in (-1, 1):
                    pts = [self.p(540 - sgn * 190 * math.cos(i * 0.62), top + i * step) for i in range(nr)]
                    m = VMobject(stroke_width=SW(7), color=BLUE); m.set_points_smoothly(pts); g.add(m)
            return g
        self.add(always_redraw(cell), always_redraw(ladder))
        # the dive: camera into the right daughter, then the DNA fills the view
        cam = self.camera.frame
        target = C + np.array([1.05 * R, 0, 0])
        def cam_upd(m):
            k = self.f
            u = smoothstep(seg(k, dive0, dive1))
            m.move_to(C + (target - C) * u)
            m.set(height=8 * (1 - 0.86 * u) if u < 1 else 8 * 0.14)
            if k >= dive1:                                         # inside: reset the view to the DNA (full frame)
                m.move_to(self.p(540, 960)); m.set(height=8)
        cam.add_updater(cam_upd)
        self.dive = (dive0, dive1)
    def construct(self):
        s5 = SC['S05']; self.run(s5['end'] - s5['start'])
