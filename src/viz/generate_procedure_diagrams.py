# -*- coding: utf-8 -*-
"""Schematic diagrams for the Westhill lab procedure doc.

Run:  python src/viz/generate_procedure_diagrams.py
Writes PNGs to figures/lab/procedure/.

These are drawings of the 14-tank plan (BENCH_PREREG.md amendments 1-4, amendment 4
still a draft; the procedure doc mirrored in notes/mitigation/PROCEDURES.md).
They contain no measurements.
"""
import math
import os
import random
from functools import lru_cache

import matplotlib
from PIL import Image, ImageChops

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.backends.backend_agg import RendererAgg  # noqa: E402
from matplotlib.font_manager import FontProperties  # noqa: E402
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "figures", "lab", "procedure")
FONT = "Segoe UI"
W = 6.5      # inches: the text width of a letter page, so point sizes are true in the doc
LHF = 1.3    # line height as a multiple of the font size
INK, MUTED, SLATE, LINE, WHITE = "#1b2a3a", "#5b6676", "#6b7280", "#667085", "#ffffff"
PALE = ("#eef2f6", "#cfd6df")
ALGAE = "#bfe3c0"
COL = {          # (fill, darker strip)
    "A": ("#c9d1ee", "#8d95b8"),      # untreated
    "B": ("#d7ebe8", "#9cc2bc"),      # forecast
    "C": ("#c9edf6", "#9ccbd8"),      # late
    "D": ("#b4f1df", "#74a898"),      # false alarm
    "P": ("#fde3c4", "#dcb382"),      # pilot
    "air": ("#d6ecf7", "#9cc4dc"),
    "per": ("#fbdcc4", "#e0a97f"),
    "warn": ("#fbd9d9", "#d99a9a"),
    "pale": PALE,
}


# ---------------------------------------------------------------- helpers
def fig_ax(h):
    fig = plt.figure(figsize=(W, h), dpi=300)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(0, h)
    ax.axis("off")
    return fig, ax


def save(fig, name):
    """Save at 300 dpi, then trim the empty white margin (the figures are drawn top-down)."""
    os.makedirs(OUT, exist_ok=True)
    path = os.path.normpath(os.path.join(OUT, name))
    fig.savefig(path, dpi=300, facecolor="white")
    plt.close(fig)
    im = Image.open(path).convert("RGB")
    bbox = ImageChops.difference(im, Image.new("RGB", im.size, (255, 255, 255))).getbbox()
    if bbox:
        pad = 24
        im = im.crop((max(bbox[0] - pad, 0), max(bbox[1] - pad, 0),
                      min(bbox[2] + pad, im.width), min(bbox[3] + pad, im.height)))
    im.save(path, dpi=(300, 300))
    print("wrote", path, im.size)


def lh(fs):
    return fs * LHF / 72.0


@lru_cache(maxsize=None)
def _fp(fs, weight, style):
    return FontProperties(family=FONT, size=fs, weight=weight, style=style)


_RENDERER = RendererAgg(8, 8, 300)   # measures text exactly as the PNG backend draws it


@lru_cache(maxsize=None)
def tw(s, fs, weight="normal", style="normal"):
    """Width of a string in inches (outer spaces ignored)."""
    if not s.strip():
        return 0.0
    w_, _, _ = _RENDERER.get_text_width_height_descent(s, _fp(fs, weight, style), False)
    return w_ / 300.0


def tws(s, fs, weight="normal", style="normal"):
    """Width of a string in inches, counting its outer spaces."""
    return tw("|" + s + "|", fs, weight, style) - tw("||", fs, weight, style)


def wrap(s, width, fs, weight="normal"):
    """Greedy word wrap against the measured width of each trial line."""
    out = []
    for para in s.split("\n"):
        cur = ""
        for word in para.split(" "):
            trial = (cur + " " + word).strip()
            if not cur or tw(trial, fs, weight) <= width:
                cur = trial
            else:
                out.append(cur)
                cur = word
        out.append(cur)
    return out


def put(ax, x, y, lines, fs, weight="normal", color=INK, ha="center", style="normal", z=6):
    """Draw lines of text with their top at y. Returns the y just below the block."""
    for i, ln in enumerate(lines):
        ax.text(x, y - i * lh(fs), ln, fontsize=fs, family=FONT, weight=weight, style=style,
                color=color, ha=ha, va="top", zorder=z)
    return y - len(lines) * lh(fs)


def rich(ax, cx, y, parts, fs, color=INK):
    """One centred line made of (text, weight, style) parts."""
    widths = [tws(t, fs, wt, st) for t, wt, st in parts]
    x = cx - sum(widths) / 2
    for (t, wt, st), w_ in zip(parts, widths):
        ax.text(x, y, t, fontsize=fs, family=FONT, weight=wt, style=st, color=color,
                ha="left", va="top", zorder=6)
        x += w_
    return y - lh(fs)


def box(ax, x, y, w, h, fill, edge="none", lw=0.0, r=0.06, z=2, ls="-"):
    p = FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r,
                       boxstyle="round,pad=%g,rounding_size=%g" % (r, r),
                       fc=fill, ec=edge, lw=lw, zorder=z, linestyle=ls)
    ax.add_patch(p)
    return p


def card(ax, x, top, w, h, key, strip=0.1, r=0.06):
    """Pastel card with a darker strip along the bottom."""
    fill, dark = COL[key]
    p = box(ax, x, top - h, w, h, fill, r=r)
    s = Rectangle((x, top - h), w, strip, fc=dark, ec="none", zorder=3)
    ax.add_patch(s)
    s.set_clip_path(p)
    return p


def line(ax, xs, ys, lw=2.0, color=LINE, z=1, ls="-"):
    ax.plot(xs, ys, color=color, lw=lw, zorder=z, linestyle=ls,
            solid_capstyle="round", solid_joinstyle="round")


def arrow(ax, x1, y1, x2, y2, lw=1.6, color=LINE, ms=9):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), zorder=7,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, shrinkA=0, shrinkB=0,
                                mutation_scale=ms))


def tank(ax, cx, cy, w=0.18, h=0.14, water="#7fb7d9"):
    ax.add_patch(Rectangle((cx - w / 2, cy - h / 2), w, h * 0.7, fc=water, ec="none", zorder=4))
    ax.plot([cx - w / 2, cx - w / 2, cx + w / 2, cx + w / 2],
            [cy + h / 2, cy - h / 2, cy - h / 2, cy + h / 2],
            color=INK, lw=0.9, zorder=5, solid_joinstyle="round", solid_capstyle="round")


def flask(ax, cx, by, s=0.44, liquid=ALGAE, bubbles=0):
    """Erlenmeyer flask, s inches tall, standing on y = by."""
    bw, nw, nh = 0.8 * s, 0.26 * s, 0.3 * s
    ch = s - nh
    f = 0.6
    lt = bw - (bw - nw) * f
    liq = [(cx - bw / 2, by), (cx + bw / 2, by), (cx + lt / 2, by + ch * f), (cx - lt / 2, by + ch * f)]
    ax.add_patch(Polygon(liq, closed=True, fc=liquid, ec="none", zorder=4))
    pts = [(cx - bw / 2, by), (cx + bw / 2, by), (cx + nw / 2, by + ch), (cx + nw / 2, by + s),
           (cx - nw / 2, by + s), (cx - nw / 2, by + ch)]
    ax.add_patch(Polygon(pts, closed=True, fc="none", ec=INK, lw=0.8, zorder=5, joinstyle="round"))
    rnd = random.Random(int(cx * 997) + int(by * 331) + bubbles)
    for _ in range(bubbles):
        fy = rnd.uniform(0.12, 0.88) * ch * f
        half = (bw - (bw - nw) * (fy / ch)) / 2 - 0.03
        fx = rnd.uniform(-half, half)
        ax.add_patch(Circle((cx + fx, by + fy), 0.013, fc=WHITE, ec=INK, lw=0.4, zorder=6))


def tube(ax, cx, by, h=0.5, w=0.17, liquid=ALGAE, level=0.62):
    """Test tube with a round bottom, standing on y = by."""
    r = w / 2
    arc = [(cx + r * math.cos(t), by + r + r * math.sin(t))
           for t in [math.pi + i * math.pi / 19 for i in range(20)]]
    ytop, yl = by + h, by + h * level
    ax.add_patch(Polygon([(cx - r, yl)] + arc + [(cx + r, yl)], closed=True, fc=liquid, ec="none", zorder=4))
    ax.plot([cx - r] + [p[0] for p in arc] + [cx + r], [ytop] + [p[1] for p in arc] + [ytop],
            color=INK, lw=0.9, zorder=5, solid_joinstyle="round", solid_capstyle="round")
    ax.plot([cx - r - 0.02, cx + r + 0.02], [ytop, ytop], color=INK, lw=0.9, zorder=5, solid_capstyle="round")


def row_x(n, cw, gap):
    x0 = (W - (n * cw + (n - 1) * gap)) / 2
    return [x0 + i * (cw + gap) for i in range(n)]


N, I = ("normal", "normal"), ("normal", "italic")


# ---------------------------------------------------------------- 1. tanks and groups
def fig_tanks():
    fig, ax = fig_ax(7.2)
    top = 7.1
    rw, rh = 3.6, 0.78
    box(ax, (W - rw) / 2, top - rh, rw, rh, SLATE, r=0.05)
    put(ax, W / 2, top - 0.13, ["14 tanks, 6 L of seawater each"], 11.5, "bold", WHITE)
    put(ax, W / 2, top - 0.46, ["One run of 45 days, plus 2 spare boxes"], 8.3, color=WHITE)

    y = top - rh - 0.22
    put(ax, W / 2, y, ["9 treated tanks of the dinoflagellate mix: one tank in each box"], 9.4, "bold")
    y -= 0.3
    lw_, m, g = 1.3, 0.2, 0.07
    cw = (W - 2 * m - lw_ - 3 * g) / 3

    def hx(c):
        return m + lw_ + g + c * (cw + g)

    heads = [("Air and peroxide", "air on the whole time, one dose a day", "B"),
             ("Air only", "24 hours at a time", "air"),
             ("Peroxide only", "one 0.8 mg/L dose a day, 3 at most", "per")]
    hh = 0.62
    for c, (t, s, key) in enumerate(heads):
        card(ax, hx(c), y, cw, hh, key, strip=0.07, r=0.05)
        yy = put(ax, hx(c) + cw / 2, y - 0.07, [t], 8.6, "bold")
        put(ax, hx(c) + cw / 2, yy - 0.01, wrap(s, cw - 0.14, 6.9), 6.9)
    y -= hh + g
    rows = [("At forecast", "starts the day the forecast fires"),
            ("3 days later", "starts 3 days after it fires"),
            ("At bloom", "starts when the tank passes 10 µg/L")]
    rh2 = 0.62
    for nm, sub in rows:
        box(ax, m, y - rh2, lw_, rh2, PALE[0], r=0.05)
        yy = put(ax, m + 0.09, y - 0.1, [nm], 8.4, "bold", ha="left")
        put(ax, m + 0.09, yy - 0.01, wrap(sub, lw_ - 0.16, 6.8), 6.8, color=MUTED, ha="left")
        for c, (_, _, key) in enumerate(heads):
            box(ax, hx(c), y - rh2, cw, rh2, "#f3f5f8", r=0.05, z=1)
            tank(ax, hx(c) + cw / 2, y - rh2 / 2, w=0.34, h=0.26, water=COL[key][1])
        y -= rh2 + g
    put(ax, W / 2, y - 0.04,
        wrap("Down a column: what starting earlier does for one treatment. Across a row: which treatment "
             "did the most at one start time.", W - 0.6, 7.4), 7.4, color=MUTED)

    y -= 0.62
    put(ax, W / 2, y, ["The other 5 tanks"], 9.4, "bold")
    ctop = y - 0.3
    cw3, gap3 = 1.98, 0.1
    xs = row_x(3, cw3, gap3)
    groups = [
        ("A", "Untreated", "3 tanks", [("one of each alga", "normal", "normal")],
         "Dinoflagellate mix, Nannochloropsis and Thalassiosira. Never treated. Each is the baseline "
         "for the treated tanks of the same alga.", 3),
        ("per", "Peroxide", "1 tank", [("Nannochloropsis", "normal", "italic")],
         "A small alga. Peroxide only, starting the day the forecast fires.", 1),
        ("air", "Air", "1 tank", [("Thalassiosira", "normal", "italic")],
         "A diatom. Air only, starting the day the forecast fires.", 1),
    ]
    pad, fs_t, fs_s, fs_b = 0.1, 8.8, 7.4, 7.2
    bodies = [wrap(g_[4], cw3 - 2 * pad, fs_b) for g_ in groups]
    n = max(len(b) for b in bodies)
    icon_h, strip = 0.3, 0.1
    ch = 0.1 + lh(fs_t) + lh(fs_s) + lh(fs_s) + 0.05 + n * lh(fs_b) + 0.08 + icon_h + strip
    for x, g_, body in zip(xs, groups, bodies):
        cx = x + cw3 / 2
        card(ax, x, ctop, cw3, ch, g_[0], strip=strip)
        yy = put(ax, cx, ctop - 0.1, [g_[1]], fs_t, "bold")
        yy = put(ax, cx, yy, [g_[2]], fs_s, color=MUTED)
        yy = rich(ax, cx, yy, g_[3], fs_s)
        put(ax, cx, yy - 0.05, body, fs_b)
        iy = ctop - ch + strip + icon_h / 2 + 0.02
        for j in range(g_[5]):
            tank(ax, cx + (j - (g_[5] - 1) / 2) * 0.26, iy, water=COL[g_[0]][1])
    foot = ("9 + 3 + 2 = 14 tanks. They all sit under the same light and get the same nutrients on "
            "the same days.")
    put(ax, W / 2, ctop - ch - 0.14, wrap(foot, W - 0.6, 7.6), 7.6, color=MUTED)
    save(fig, "tanks_and_groups.png")


# ---------------------------------------------------------------- 2. tank run timeline
def fig_timeline():
    fig, ax = fig_ax(4.6)
    top = 4.5
    x0, x1 = 0.3, 6.2

    def X(d):
        return x0 + d * (x1 - x0) / 45.0

    put(ax, W / 2, top, ["The tank run, day by day (45 days)"], 10.5, "bold")
    cw, gap = 1.17, 0.075
    xs = row_x(5, cw, gap)
    events = [
        (0, "A", "Day 0", "Fill the 14 tanks, add the algae, take the first sensor reading."),
        (14, "B", "Days 14 to 21", "Each tank's normal level is measured. This is its warm-up mean."),
        (21, "per", "Day 21",
         "Nutrients go into every tank. The device starts deciding for the 11 treated tanks."),
        (40, "C", "Day 40", "Cool-down starts. Readings continue, and no new treatments are started."),
        (45, "D", "Day 45", "Last readings. Then bleach everything and clean up."),
    ]
    pad, fs_t, fs_b = 0.09, 8.6, 7.2
    bodies = [wrap(e[3], cw - 2 * pad, fs_b) for e in events]
    n = max(len(b) for b in bodies)
    strip = 0.08
    ch = 0.1 + lh(fs_t) + 0.04 + n * lh(fs_b) + 0.09 + strip
    ctop = top - 0.34
    ye = ctop - ch - 0.2
    bar_top, bar_h = ctop - ch - 0.46, 0.36
    for x, e, body in zip(xs, events, bodies):
        cx = x + cw / 2
        card(ax, x, ctop, cw, ch, e[1], strip=strip)
        yy = put(ax, cx, ctop - 0.1, [e[2]], fs_t, "bold")
        put(ax, cx, yy - 0.04, body, fs_b)
        xd = X(e[0])
        line(ax, [cx, cx, xd, xd], [ctop - ch, ye, ye, bar_top], lw=1.4)
        ax.add_patch(Circle((xd, bar_top), 0.045, fc=INK, ec="none", zorder=8))

    segs = [(0, 21, COL["A"][0], "Warm-up: 21 days, no nutrients added", 7.6),
            (21, 40, COL["per"][0], "Bloom phase: 19 days", 7.6),
            (40, 45, COL["D"][0], "Cool-down", 6.6)]
    for a, b, c, lab, fs in segs:
        ax.add_patch(Rectangle((X(a), bar_top - bar_h), X(b) - X(a), bar_h, fc=c, ec=WHITE, lw=1.2, zorder=3))
        ax.text((X(a) + X(b)) / 2, bar_top - bar_h / 2, lab, ha="center", va="center", fontsize=fs,
                family=FONT, weight="bold", color=INK, zorder=5)

    yb = bar_top - bar_h
    for d, date in [(0, "Dec 21"), (14, "Jan 4"), (21, "Jan 11"), (40, "Jan 30"), (45, "Feb 4")]:
        line(ax, [X(d), X(d)], [yb, yb - 0.06], lw=1.0)
        ha = "left" if d == 0 else ("right" if d == 45 else "center")
        put(ax, X(d), yb - 0.09, ["Day %d" % d], 7.4, "bold", ha=ha)
        put(ax, X(d), yb - 0.09 - lh(7.4), [date], 7.0, color=MUTED, ha=ha)

    ys = yb - 0.52
    box(ax, 0.3, ys - 0.3, W - 0.6, 0.3, PALE[0], r=0.05)
    put(ax, W / 2, ys - 0.075, ["Every day, in every tank: sensor reading, pH, temperature and oxygen"],
        7.8, "bold")
    put(ax, W / 2, ys - 0.37, ["Dates assume day 0 is Dec 21. If the start slips, every date slides with it."],
        6.8, color=MUTED)
    save(fig, "tank_run_timeline.png")


# ---------------------------------------------------------------- 3. how the device decides
def fig_decide():
    fig, ax = fig_ax(9.0)
    top = 8.9
    put(ax, W / 2, top, ["How the device decides for a treated tank"], 10.5, "bold")
    x0, w, pad = 1.0, 3.5, 0.1
    cx = x0 + w / 2
    fs_t, fs_b = 9.0, 7.5
    nodes = [
        ("B", False, "Every day",
         "Read the tank: chlorophyll sensor, oxygen, temperature and salinity. Run the forecast."),
        ("A", True, "Has this tank's start come?",
         "The forecast fires the first day it reaches 0.45. Each arm then waits a different time "
         "(see the box). Backup rule: the reading went up 2 days in a row and is more than 2 times "
         "normal, and the forecast is still quiet 2 days later."),
        ("per", False, "Treatment ON",
         "Air: 24 hours of air. Peroxide: one 0.8 mg/L dose, given only if 0.5 mg/L or less is left "
         "in the water. Air and peroxide: the air stays on, with a dose at 0, 24 and 48 hours."),
        ("C", False, "Check again", "24 hours later."),
        ("A", True, "Time to switch off?",
         "Yes if all three are true: the forecast is under 0.36, the reading is under 10 µg/L, and the "
         "reading is not rising. Also yes at the limit (192 hours of air or 3 doses), or if the reading "
         "stays under 80% of normal for 2 days."),
        ("D", False, "Treatment OFF", "Keep reading the tank every day."),
    ]
    gapy = 0.34
    y = top - 0.36
    geo = []
    for key, dec, title, body in nodes:
        bl = wrap(body, w - 2 * pad, fs_b)
        h = pad + lh(fs_t) + 0.03 + len(bl) * lh(fs_b) + pad
        box(ax, x0, y - h, w, h, COL[key][0], edge=(COL[key][1] if dec else "none"),
            lw=(1.8 if dec else 0.0), r=0.07)
        yy = put(ax, cx, y - pad, [title], fs_t, "bold")
        put(ax, cx, yy - 0.03, bl, fs_b)
        geo.append((y, y - h))
        y -= h + gapy

    def mid(i):
        return (geo[i][0] + geo[i][1]) / 2

    for i in range(5):
        arrow(ax, cx, geo[i][1], cx, geo[i + 1][0])
    for i in (1, 4):
        ax.text(cx + 0.09, (geo[i][1] + geo[i + 1][0]) / 2, "Yes", ha="left", va="center", fontsize=7.6,
                family=FONT, weight="bold", color=MUTED, zorder=6)

    lane1, lane2 = 0.68, 0.3

    def side(xl, ya, yb_, text):
        ax.text(xl - 0.075, (ya + yb_) / 2, text, rotation=90, ha="center", va="center", fontsize=7.2,
                family=FONT, weight="bold", color=MUTED, zorder=6)

    line(ax, [x0, lane1, lane1], [mid(1), mid(1), mid(0) - 0.09], lw=1.6)
    arrow(ax, lane1, mid(0) - 0.09, x0, mid(0) - 0.09)
    side(lane1, mid(1), mid(0), "No: keep watching")
    line(ax, [x0, lane1, lane1], [mid(4), mid(4), mid(2)], lw=1.6)
    arrow(ax, lane1, mid(2), x0, mid(2))
    side(lane1, mid(4), mid(2), "No: another round")
    line(ax, [x0, lane2, lane2], [mid(5), mid(5), mid(0) + 0.09], lw=1.6)
    arrow(ax, lane2, mid(0) + 0.09, x0, mid(0) + 0.09)
    side(lane2, mid(5), mid(0), "If the forecast climbs again, a new round starts")

    nx = x0 + w + 0.22
    nw = W - nx - 0.1

    def note(ytop, key, title, paras):
        bl = []
        for s in paras:
            bl += wrap(s, nw - 0.18, 7.0)
        h = 0.09 + lh(8.0) + 0.03 + len(bl) * lh(7.0) + 0.09
        box(ax, nx, ytop - h, nw, h, COL[key][0], r=0.06)
        yy = put(ax, nx + 0.09, ytop - 0.09, [title], 8.0, "bold", ha="left")
        put(ax, nx + 0.09, yy - 0.03, bl, 7.0, ha="left")
        return ytop - h

    b1 = note(geo[0][0], "pale", "When each arm starts",
              ["At forecast: the day the forecast fires.",
               "3 days later: 3 days after it fires, or the day the tank passes 10 µg/L if that "
               "comes first.",
               "At bloom: the first day the tank reads above 10 µg/L, whatever the forecast said."])
    y2 = min(geo[2][0], b1 - 0.14)
    b2 = note(y2, "warn", "Safety stop, any time",
              ["• Oxygen under 4 mg/L: peroxide off, air stays on", "• pH outside the safe range",
               "• Peroxide left over 2.8 mg/L",
               "The stop is logged and the tank stays in its group."])
    line(ax, [x0 + w, nx], [mid(2), mid(2)], lw=1.2, color=COL["warn"][1], ls=(0, (3, 2)))
    note(min(geo[4][0], b2 - 0.14), "pale", "What the words mean",
         ["Normal: the tank's own average reading from day 14 to day 21.",
          "10 µg/L: the bloom line, the same chlorophyll level the forecast model was trained on."])
    save(fig, "how_the_device_decides.png")


# ---------------------------------------------------------------- 4 and 5. screen layouts
def screen(name, title, heads, rows, has, liquid, bubbles, highlight, foot):
    ncol = len(heads)
    fig, ax = fig_ax(5.6)
    top = 5.5
    put(ax, W / 2, top, [title], 10.3, "bold")
    lw_, m, g = 1.36, 0.12, 0.06
    cw = (W - 2 * m - lw_ - g * ncol) / ncol

    def hx(c):
        return m + lw_ + g + c * (cw + g)

    hy, hh = top - 0.36, 0.54
    for c, (t, s, colr) in enumerate(heads):
        box(ax, hx(c), hy - hh, cw, hh, colr, r=0.05)
        yy = put(ax, hx(c) + cw / 2, hy - 0.08, [t], 8.6, "bold")
        put(ax, hx(c) + cw / 2, yy - 0.01, wrap(s, cw - 0.1, 6.9), 6.9)
    rh = 0.76
    step = min(0.42, cw / 3.3)
    fsize = min(0.46, step / 0.9)
    y = hy - hh - g
    for r, (nm, sub, italic) in enumerate(rows):
        ymid = y - rh / 2
        ax.text(m + 0.04, ymid + 0.01, nm, ha="left", va="bottom", fontsize=8.4, family=FONT,
                weight="bold", style=("italic" if italic else "normal"), color=INK, zorder=6)
        ax.text(m + 0.04, ymid - 0.03, sub, ha="left", va="top", fontsize=7.0, family=FONT,
                color=MUTED, zorder=6)
        for c in range(ncol):
            box(ax, hx(c), y - rh, cw, rh, "#f3f5f8", r=0.05, z=1)
            if has(r, c):
                for j in range(3):
                    flask(ax, hx(c) + cw / 2 + (j - 1) * step, y - rh + (rh - fsize) / 2, s=fsize,
                          liquid=liquid(r, c), bubbles=bubbles(r, c))
            else:
                ax.text(hx(c) + cw / 2, ymid, "not run", ha="center", va="center", fontsize=6.8,
                        family=FONT, color="#98a2b3", zorder=6)
            if (r, c) in highlight:
                box(ax, hx(c) + 0.02, y - rh + 0.02, cw - 0.04, rh - 0.04, "none", edge=INK, lw=1.1,
                    r=0.05, z=6, ls=(0, (3, 2)))
        y -= rh + g
    fy = y - 0.05
    for para in foot:
        fy = put(ax, m + 0.04, fy, wrap(para, W - 2 * m - 0.08, 7.4), 7.4, color=MUTED, ha="left") - 0.05
    save(fig, name)


def fig_aeration_screen():
    heads = [("Still", "no air", "#e4e7f5"), ("Gentle", "a few bubbles a second", "#cfeaf5"),
             ("High", "300 mL of air a minute", "#9fd0ea")]
    rows = [("Nannochloropsis", "small", True), ("Thalassiosira", "medium, a diatom", True),
            ("Dinoflagellate mix", "three kinds, swimmers", False)]
    screen("aeration_screen_layout.png", "Aeration screen: 3 airflows × 3 algae × 3 flasks = 27 flasks",
           heads, rows, has=lambda r, c: True, liquid=lambda r, c: ALGAE,
           bubbles=lambda r, c: (0, 2, 7)[c], highlight={(2, 0), (2, 2)},
           foot=["Each flask holds 500 mL of culture in a 1 L flask. The air runs for 48 hours, then stays "
                 "off for 48 hours. Sensor readings every day, from 0 to 96 hours.",
                 "Dashed boxes are the main comparison: the dinoflagellate mix, high against still. It needs at least a "
                 "30% cut, and Thalassiosira has to be cut by less than 20%."])


def fig_peroxide_screen():
    dose = ["#bfe3c0", "#fde3c4", "#f9c79b", "#f2a66f", "#fde3c4"]
    heads = [("0 mg/L", "control", dose[0]), ("0.8 mg/L", "one dose", dose[1]),
             ("1.6 mg/L", "one dose", dose[2]), ("3.2 mg/L", "one dose", dose[3]),
             ("0.8 mg/L × 3", "days 0, 1 and 2", dose[4])]
    rows = [("Nannochloropsis", "small", True), ("Thalassiosira", "medium, a diatom", True),
            ("Dinoflagellate mix", "three kinds, swimmers", False), ("Seawater only", "half-life test, no algae", False)]

    def has(r, c):
        return (r < 3 and (c < 4 or r == 0)) or (r == 3 and c == 1)

    screen("peroxide_screen_layout.png", "Peroxide screen: 39 flasks, plus 3 half-life flasks",
           heads, rows, has=has, liquid=lambda r, c: ("#d6ecf7" if r == 3 else dose[c]),
           bubbles=lambda r, c: 0, highlight={(0, 0), (0, 4)},
           foot=["Each flask holds 200 mL in a 250 mL flask. Sensor readings at 0, 24, 48 and 72 hours. "
                 "A regrowth tube from every algae flask at 72 hours.",
                 "Dashed boxes are the main comparison: Nannochloropsis, three doses of 0.8 mg/L against "
                 "no peroxide. It needs a 50% cut in the sensor reading and a 25% regrowth cut."])


# ---------------------------------------------------------------- 6. order of the experiments
def fig_order():
    fig, ax = fig_ax(3.2)
    top = 3.1
    put(ax, W / 2, top, ["The order of the experiments"], 10.5, "bold")
    steps = [
        ("B", "Calibrate the sensor", "1 to 2 afternoons",
         "Makes my sensor agree with the school spectrophotometer, in µg/L."),
        ("air", "Aeration screen", "4 days, 27 flasks", "Shows which algae bubbling slows down."),
        ("per", "Peroxide screen and half-life", "3 to 4 days, 42 flasks",
         "Finds the peroxide dose for the tanks."),
        ("A", "Dosing pump test", "1 afternoon", "Has to pass before the tanks start."),
        ("D", "Tank run", "45 days, 14 tanks", "The main experiment, with the device in charge."),
    ]
    cw, gap, pad = 1.1, 0.2, 0.08
    xs = row_x(5, cw, gap)
    fs_t, fs_s, fs_b = 8.4, 7.0, 7.0
    titles = [wrap(s[1], cw - 2 * pad, fs_t, "bold") for s in steps]
    bodies = [wrap(s[3], cw - 2 * pad, fs_b) for s in steps]
    nt, nb = max(len(t) for t in titles), max(len(b) for b in bodies)
    strip = 0.08
    ch = 0.21 + nt * lh(fs_t) + 0.02 + lh(fs_s) + 0.05 + nb * lh(fs_b) + 0.09 + strip
    ctop = top - 0.5
    for i, (x, s) in enumerate(zip(xs, steps)):
        cx = x + cw / 2
        card(ax, x, ctop, cw, ch, s[0], strip=strip)
        ax.add_patch(Circle((cx, ctop), 0.13, fc=INK, ec=WHITE, lw=1.2, zorder=8))
        ax.text(cx, ctop - 0.006, str(i + 1), ha="center", va="center", fontsize=8.5, family=FONT,
                weight="bold", color=WHITE, zorder=9)
        put(ax, cx, ctop - 0.21, titles[i], fs_t, "bold")
        yy = ctop - 0.21 - nt * lh(fs_t) - 0.02
        yy = put(ax, cx, yy, [s[2]], fs_s, color=MUTED)
        put(ax, cx, yy - 0.05, bodies[i], fs_b)
        if i < 4:
            arrow(ax, x + cw + 0.035, ctop - ch / 2, x + cw + gap - 0.035, ctop - ch / 2, lw=1.8, ms=10)
    put(ax, W / 2, ctop - ch - 0.12,
        ["The screens are short tests that choose the settings. The tank run is the main experiment."],
        7.4, color=MUTED)
    save(fig, "experiment_order.png")


# ---------------------------------------------------------------- 7. regrowth test
def fig_regrowth():
    fig, ax = fig_ax(5.0)
    top = 4.9
    put(ax, W / 2, top, ["The regrowth test: are the cells really dead?"], 10.5, "bold")
    cw, gap, pad = 1.42, 0.2, 0.09
    xs = row_x(4, cw, gap)
    stages = [
        ("C", "1. Take a sample", "5 mL from the treated flask or tank, after mixing it gently."),
        ("B", "2. Give it fresh food", "Add it to 45 mL of fresh f/2 medium. That is a 1 to 10 dilution."),
        ("P", "3. Wait a week", "Under the culture light, at room temperature. Sensor reading on days 0, 2, 4 and 7, and once more on day 14."),
        ("D", "4. Compare",
         "How many times each tube grew by day 7, against the untreated sample. Growing means the cells "
         "were alive. Flat means no regrowth within 7 days."),
    ]
    fs_t, fs_b = 8.6, 7.2
    bodies = [wrap(s[2], cw - 2 * pad, fs_b) for s in stages]
    n = max(len(b) for b in bodies)
    icon_h, strip = 0.72, 0.08
    ch = 0.08 + icon_h + lh(fs_t) + 0.04 + n * lh(fs_b) + 0.09 + strip
    ctop = top - 0.38
    for i, (x, s) in enumerate(zip(xs, stages)):
        cx = x + cw / 2
        card(ax, x, ctop, cw, ch, s[0], strip=strip)
        ib = ctop - 0.08 - icon_h + 0.1          # baseline for the icons
        if i == 0:
            flask(ax, cx - 0.2, ib, s=0.5)
            arrow(ax, cx + 0.02, ib + 0.25, cx + 0.3, ib + 0.25, lw=1.4, ms=8)
            ax.text(cx + 0.16, ib + 0.3, "5 mL", ha="center", va="bottom", fontsize=6.8, family=FONT,
                    weight="bold", color=INK, zorder=6)
        elif i == 1:
            tube(ax, cx, ib, h=0.52, w=0.19, liquid="#e3f3e3", level=0.7)
            ax.text(cx + 0.17, ib + 0.2, "45 mL", ha="left", va="center", fontsize=6.8, family=FONT,
                    weight="bold", color=INK, zorder=6)
        elif i == 2:
            greens = ["#e3f3e3", "#cdeacd", "#a9d9aa", "#7cc47e"]
            for j, (gcol, d) in enumerate(zip(greens, ["0", "2", "4", "7"])):
                tx = cx + (j - 1.5) * 0.27
                tube(ax, tx, ib + 0.1, h=0.42, w=0.14, liquid=gcol, level=0.7)
                ax.text(tx, ib + 0.06, d, ha="center", va="top", fontsize=6.4, family=FONT,
                        color=MUTED, zorder=6)
            ax.text(cx - 1.5 * 0.27 - 0.13, ib + 0.06, "day", ha="right", va="top", fontsize=6.4,
                    family=FONT, color=MUTED, zorder=6)
        else:
            gx0, gx1, gy0, gy1 = cx - 0.48, cx + 0.2, ib, ib + 0.52
            line(ax, [gx0, gx0, gx1], [gy1, gy0, gy0], lw=1.0, color=INK, z=5)
            px = [gx0 + 0.04 + k * (gx1 - gx0 - 0.08) / 3 for k in range(4)]
            line(ax, px, [gy0 + 0.07, gy0 + 0.13, gy0 + 0.27, gy0 + 0.46], lw=1.6, color="#3f9a55", z=6)
            line(ax, px, [gy0 + 0.07, gy0 + 0.075, gy0 + 0.07, gy0 + 0.075], lw=1.6, color="#8a94a3", z=6)
            ax.text(gx1 + 0.04, gy0 + 0.46, "alive", ha="left", va="center", fontsize=6.6, family=FONT,
                    weight="bold", color="#2f7d43", zorder=6)
            ax.text(gx1 + 0.04, gy0 + 0.075, "dead", ha="left", va="center", fontsize=6.6, family=FONT,
                    weight="bold", color=MUTED, zorder=6)
        yy = put(ax, cx, ctop - 0.08 - icon_h, [s[1]], fs_t, "bold")
        put(ax, cx, yy - 0.04, bodies[i], fs_b)
        if i < 3:
            arrow(ax, x + cw + 0.035, ctop - ch / 2, x + cw + gap - 0.035, ctop - ch / 2, lw=1.8, ms=10)

    y = ctop - ch - 0.2
    put(ax, W / 2, y, ["Every batch also has three check tubes"], 8.6, "bold")
    y -= 0.26
    kw, kg = 2.02, 0.1
    kxs = row_x(3, kw, kg)
    checks = [("warn", "Heat-killed sample", "Must show no regrowth.", "#f0d9d9"),
              ("D", "Untreated sample", "Must reach at least 4 times its day 0 reading.", "#7cc47e"),
              ("pale", "Blank", "Fresh medium only. Its reading is subtracted from the others.", "#f4f7f4")]
    kb = [wrap(c[2], kw - 0.5, 7.0) for c in checks]
    kh = 0.09 + lh(8.2) + 0.03 + max(len(b) for b in kb) * lh(7.0) + 0.1
    for x, c, b in zip(kxs, checks, kb):
        box(ax, x, y - kh, kw, kh, COL[c[0]][0], r=0.06)
        tube(ax, x + 0.2, y - kh + (kh - 0.4) / 2, h=0.4, w=0.14, liquid=c[3], level=0.7)
        yy = put(ax, x + 0.4, y - 0.09, [c[1]], 8.2, "bold", ha="left")
        put(ax, x + 0.4, yy - 0.03, b, 7.0, ha="left")
    put(ax, W / 2, y - kh - 0.1,
        wrap("If the heat-killed tube grows, or the untreated tube doesn't, every result in that batch "
             "is marked inconclusive.", W - 0.6, 7.4), 7.4, color=MUTED)
    save(fig, "regrowth_test.png")


if __name__ == "__main__":
    fig_tanks()
    fig_timeline()
    fig_decide()
    fig_aeration_screen()
    fig_peroxide_screen()
    fig_order()
    fig_regrowth()
