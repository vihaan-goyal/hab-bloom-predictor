"""
simulate.py -- dry run of the treatment housings on the computer, before any plastic is printed
================================================================================================
Run make_housings.py first. This script reads the STL files it wrote and tries four things on them:

  1. PRINT      Builds each file up in 0.2 mm layers, the way a printer does. Every bit of plastic must rest
                on the layer below (within 45 degrees) or be a short bridge held at both ends. It reports
                anything that would be printed in mid-air and any wall too thin for the nozzle, and it
                estimates the filament at 4 walls and 20% infill.
  2. ASSEMBLY   Moves each bought part from outside the case to its seat in a straight line (down from the
                top, or in through the front wall for the dosing pump) and checks that it never passes
                through plastic or through a part that is already in. It also tries the wrong order.
  3. TOLERANCE  Keeps the cases as printed and makes each bought part bigger (and the valve port higher and
                lower) until it stops fitting: how wrong can a seller's number be?
  4. WATER      Depth of 6 L in the tank box, and how far the holder's arm stays above it.

What it cannot test: the real shape of a bought part (each one is a plain block or cylinder here), hose
bends, wires, heat, and how well a real printer bridges. A slicer gives the real print time and filament.

Run from repo root:  python hardware/treatment_housings/simulate.py      (about 5 minutes)
Prints a report, writes simulation.png next to this script, and exits with an error if a check fails.
"""
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import make_housings as mh  # noqa: E402

# ---- print
LAYER, PIX = 0.2, 0.2                  # layer height and pixel size (mm): one pixel sideways per layer is 45 degrees
BRIDGE_MAX = 10.0                      # longest bridge allowed (mm)
LEDGE_MAX = 2.0                        # longest ledge held on one side only, such as the roof of a small round hole
THIN = 0.8                             # a wall needs two lines of a 0.4 mm nozzle
WALLS, WALL_W = 4, 0.45                # print settings from README.md: 4 walls of 0.45 mm lines,
BOTTOM_LAYERS, TOP_LAYERS, INFILL = 4, 5, 0.20   # solid skins, 20% infill
PETG = 1.27                            # g per cm3
FLOW = 8.0                             # mm3 of PETG per second a print averages: only for a rough print time
# ---- fit
FIT_CLR = 0.3                          # a part "fits" if it has this much room all round (mm)
STEP = 2.0                             # how far a part moves between collision checks (mm)
# ---- tank box (Sterilite 12 qt, seller's page; the box is not bought yet)
BOX_BOTTOM = (352.4, 231.8)            # inside bottom, long x short
BOX_SLOPES = (0.0, 17.0, 25.0)         # how far each wall leans out from bottom to rim: not published, so three guesses
LITRES = 6.0

NAMES = ("case_air", "lid_air", "case_peroxide", "lid_peroxide", "case_combo",
         "holder_air", "holder_peroxide", "holder_combo", "intake_screen")
DOWN, IN, ALONG = np.array((0.0, 0.0, -1.0)), np.array((0.0, 1.0, 0.0)), np.array((1.0, 0.0, 0.0))
EIGHT = np.ones((3, 3), bool)


def load(name):
    m = trimesh.load(os.path.join(HERE, name + ".stl"), force="mesh")
    assert m.is_watertight, f"{name}.stl is not a closed solid"
    return m


def check_fresh(meshes):
    """The STL files must be the ones the numbers in make_housings.py produce."""
    want = {"case_air": (mh.POD_OUT[0] + 28, mh.POD_OUT[1], mh.CASE_H),
            "case_peroxide": (mh.X0 + mh.TRAY_OUT[0], mh.TRAY_OUT[1], mh.CASE_H),
            "case_combo": (mh.X0 + mh.TRAY_OUT[0], mh.TRAY_OUT[1] + 0.4 + mh.POD_OUT[1], mh.CASE_H)}
    for name, ex in want.items():
        assert np.allclose(meshes[name].extents, ex, atol=0.05), \
            f"{name}.stl does not match the numbers in make_housings.py: run make_housings.py first"


# ---------------------------------------------------------------------------------------------------------
# 1. PRINT

def raster(mesh, z, org, shape):
    """Cross-section of the mesh at height z as an image: a pixel is plastic if its centre is inside.
    Scanline fill: every boundary segment flips inside/outside for the pixels to its right (even-odd)."""
    seg = trimesh.intersections.mesh_plane(mesh, plane_normal=(0, 0, 1), plane_origin=(0, 0, z))
    if len(seg) == 0:
        return np.zeros(shape, bool)
    a, b = (seg[:, 0, :2] - org) / PIX - 0.5, (seg[:, 1, :2] - org) / PIX - 0.5   # pixel centres on whole numbers
    y0, y1 = a[:, 1], b[:, 1]
    lo = np.clip(np.ceil(np.minimum(y0, y1)).astype(int), 0, shape[0])           # the segment crosses rows lo .. hi-1
    hi = np.clip(np.ceil(np.maximum(y0, y1)).astype(int), 0, shape[0])
    n = hi - lo
    e = np.repeat(np.arange(len(n)), n)
    r = lo[e] + np.arange(n.sum()) - np.repeat(np.cumsum(n) - n, n)
    x = a[e, 0] + (r - y0[e]) * (b[e, 0] - a[e, 0]) / (y1[e] - y0[e])
    c = np.clip(np.ceil(x).astype(int), 0, shape[1])                             # first pixel centre right of the crossing
    flips = np.bincount(r * (shape[1] + 1) + c, minlength=shape[0] * (shape[1] + 1)).reshape(shape[0], shape[1] + 1)
    return (np.cumsum(flips, axis=1)[:, :shape[1]] & 1).astype(bool)


def held_span(uns, sup):
    """For each unsupported pixel: the shorter of its row run and column run, counting only runs that end on
    supported plastic at BOTH ends (a bridge). Infinite where no run is held."""
    out = np.full(uns.shape, np.inf)
    for flip in (False, True):
        u, s = (uns.T, sup.T) if flip else (uns, sup)
        o = np.full(u.shape, np.inf)
        for r in np.flatnonzero(u.any(axis=1)):
            edge = np.diff(np.concatenate(([0], u[r].astype(np.int8), [0])))
            for a, b in zip(np.flatnonzero(edge == 1), np.flatnonzero(edge == -1)):   # the run is pixels a .. b-1
                if a > 0 and b < u.shape[1] and s[r, a - 1] and s[r, b]:
                    o[r, a:b] = b - a
        out = np.minimum(out, o.T if flip else o)
    return out


def print_sim(name, mesh):
    lo, hi = mesh.bounds
    org = lo[:2] - 3.13 * PIX                                # 0.13: keeps straight edges off the pixel boundaries
    shape = (int(np.ceil((hi[1] - lo[1]) / PIX)) + 7, int(np.ceil((hi[0] - lo[0]) / PIX)) + 7)
    nz = int(np.ceil((hi[2] - lo[2]) / LAYER - 1e-6))
    thin_el = np.ones((int(round(THIN / PIX)),) * 2, bool)
    n_wall = int(round(WALLS * WALL_W / PIX))
    res = dict(name=name, layers=nz, bridge=(0.0, None), ledge=(0.0, None), island=(0.0, None), thin=(0.0, None))
    foot, marks = np.zeros(shape, bool), np.zeros(shape, np.float32)
    layers, inner = [], []                                   # packed images: plastic / plastic deeper than the walls
    prev = prev_inner = None

    def where(r, c, z):
        return (round(float(org[0] + (c + 0.5) * PIX), 1), round(float(org[1] + (r + 0.5) * PIX), 1), round(float(z), 1))

    for k in range(nz):
        z = lo[2] + (k + 0.5) * LAYER + 0.0031                 # mid-layer, and never exactly on a corner of the mesh
        cur = raster(mesh, z, org, shape)
        if prev is not None and np.array_equal(cur, prev):   # same shape as the layer below: nothing new to check
            cur_inner = prev_inner
        else:
            foot |= cur
            cur_inner = ndi.binary_erosion(cur, structure=EIGHT, iterations=n_wall)
            lab, n = ndi.label(cur & ~ndi.binary_opening(cur, structure=thin_el), structure=EIGHT)
            if n:
                area = np.asarray(ndi.sum(cur, lab, np.arange(1, n + 1))) * PIX * PIX
                i = int(area.argmax())
                if area[i] > res["thin"][0]:
                    res["thin"] = (float(area[i]), where(*ndi.center_of_mass(cur, lab, i + 1), z))
            if prev is not None:
                sup = cur & ndi.binary_dilation(prev, structure=EIGHT)
                uns = cur & ~sup
                lab, n = ndi.label(uns, structure=EIGHT)
                for i, sl in enumerate(ndi.find_objects(lab), 1):
                    r0, r1 = max(sl[0].start - 1, 0), min(sl[0].stop + 1, shape[0])
                    c0, c1 = max(sl[1].start - 1, 0), min(sl[1].stop + 1, shape[1])
                    u, s = lab[r0:r1, c0:c1] == i, sup[r0:r1, c0:c1]
                    span = held_span(u, s)
                    held = u & np.isfinite(span)
                    free = u & ~held
                    # + 2 and + 1 pixels: the 45-degree rule already counts the first pixel past each anchor as held
                    b = (float(span[held].max()) + 2) * PIX if held.any() else 0.0
                    l = 0.0
                    if free.any():
                        l = (float(ndi.distance_transform_edt(~s)[free].max()) + 1) * PIX if s.any() else max(u.shape) * PIX
                    spot = where((r0 + r1) / 2, (c0 + c1) / 2, z)
                    if b > res["bridge"][0]:
                        res["bridge"] = (b, spot)
                    if l > res["ledge"][0]:
                        res["ledge"] = (l, spot)
                    view = marks[r0:r1, c0:c1]
                    view[u] = np.maximum(view[u], max(b, l))
                lab, n = ndi.label(cur, structure=EIGHT)     # a piece of this layer with nothing at all under it
                if n:
                    idx = np.arange(1, n + 1)
                    rests = np.asarray(ndi.maximum(sup, lab, idx))
                    area = np.asarray(ndi.sum(cur, lab, idx)) * PIX * PIX
                    for i in np.flatnonzero(rests == 0):
                        if area[i] > res["island"][0]:
                            res["island"] = (float(area[i]), where(*ndi.center_of_mass(cur, lab, int(i) + 1), z))
        layers.append(np.packbits(cur))
        inner.append(np.packbits(cur_inner))
        prev, prev_inner = cur, cur_inner

    def unpack(p):
        return np.unpackbits(p, count=shape[0] * shape[1]).reshape(shape).astype(bool)

    # Filament: walls and the top/bottom skins are solid, the rest is infill.
    below, skins = np.zeros(shape, np.uint16), []
    for k in range(nz):
        cur = unpack(layers[k])
        below = (below + 1) * cur                            # layers of plastic in a row, up to this one
        skins.append(np.packbits(cur & (~unpack(inner[k]) | (below <= BOTTOM_LAYERS))))
    above, solid, full = np.zeros(shape, np.uint16), 0, 0
    for k in range(nz - 1, -1, -1):
        cur = unpack(layers[k])
        above = (above + 1) * cur
        s = unpack(skins[k]) | (cur & (above <= TOP_LAYERS))
        solid += int(s.sum())
        full += int(cur.sum())
    px = PIX * PIX * LAYER / 1000.0                          # cm3 per pixel
    res["volume"] = full * px
    res["grams"] = (solid + INFILL * (full - solid)) * px * PETG
    res["hours"] = (solid + INFILL * (full - solid)) * px * 1000.0 / FLOW / 3600.0
    res["foot"], res["marks"], res["org"] = foot, marks, org
    assert abs(res["volume"] - mesh.volume / 1000.0) < 0.03 * mesh.volume / 1000.0, \
        f"{name}: the layers add up to {res['volume']:.1f} cm3 but the file holds {mesh.volume / 1000:.1f}"
    return res


# ---------------------------------------------------------------------------------------------------------
# 2. ASSEMBLY

def moved(m, d):
    c = m.copy()
    c.apply_translation(d)
    return c


def path(solids, movers, direction, travel):
    """Bring the movers to their seats from `travel` mm back along `direction`. Returns None if the way is
    clear, else (mm from the seat, what it hit). solids and movers are lists of (name, mesh)."""
    for s in np.arange(travel, -1e-9, -STEP):
        for mname, m in movers:
            mm = moved(m, -direction * s)
            for sname, solid in solids:
                if mh.overlap(solid, mm) > (1.0 if sname == "the case" else 0.5):
                    return float(s), f"{mname} hits {sname}"
    return None


def assemble(case, parts, steps, label):
    """steps: (names moved together, direction, travel, words). Returns the list of problems found."""
    placed, bad = [("the case", case)], []
    placed += [(n, m) for n, (m, _, _) in parts.items() if n.startswith("PG7 nut")]   # cable glands are fitted first
    for names, direction, travel, words in steps:
        hit = path(placed, [(n, parts[n][0]) for n in names], direction, travel)
        print(f"    {names[0]:<22} {words:<26} " +
              ("clear" if hit is None else f"BLOCKED: {hit[1]}, {hit[0]:.0f} mm from its seat"), flush=True)
        if hit is not None:
            bad.append(f"{label}: {hit[1]}")
        placed += [(n, parts[n][0]) for n in names]
    return bad


VALVE_SET = ("air valve (+5%)", "barb adapter, inlet", "barb adapter, outlet", "airline, inlet", "airline, outlet")
DROP = mh.CASE_H + 6.0                                       # start with the part wholly above the case


def pod_steps():
    return [(VALVE_SET, DOWN, DROP, "down, tubes already on")]


def tray_steps():
    return [(("circulation pump",), DOWN, DROP, "down"),
            (("hose, lower barb", "hose, upper barb"), ALONG, 40.0, "through the wall slot"),
            (("dosing pump motor",), IN, mh.MOTOR_LEN + mh.WALL + 6.0, "in through the front wall"),
            (("peroxide bottle",), DOWN, DROP, "down into the cup")]


# ---------------------------------------------------------------------------------------------------------
# 3. TOLERANCE

def standins(builder, over):
    """The stand-ins the script would draw if these numbers were different. The printed case is not rebuilt."""
    old = {k: getattr(mh, k) for k in over}
    try:
        for k, v in over.items():
            setattr(mh, k, v)
        return builder()
    finally:
        for k, v in old.items():
            setattr(mh, k, v)


class Pocket:
    """A printed case with its lid on, ready to have stand-ins of other sizes tried in it."""

    def __init__(self, case, lids, builder):
        self.case, self.lids, self.builder = case, lids, builder
        self.walls = mh.level(case, mh.FLOOR + 0.5, mh.CASE_H + 10)
        self.base = standins(builder, {"VALVE_TOL": 1.0})

    def fits(self, over):
        parts = standins(self.builder, dict(over, VALVE_TOL=1.0))
        changed = [n for n in parts if not np.allclose(parts[n][0].bounds, self.base[n][0].bounds, atol=1e-6)]
        for n in changed:
            m, need, _ = parts[n]
            if mh.overlap(self.case, m) >= 1.0 or any(mh.overlap(l, m) >= 1e-3 for l in self.lids):
                return False
            if any(mh.overlap(parts[o][0], m) >= 1e-3 for o in parts if o != n):
                return False
            if need is not None:
                body = mh.level(m, 0, mh.CASE_H - 1) if n == "peroxide bottle" else m
                if min([mh.gap(self.walls, body, 200)] + [mh.gap(l, m, 200) for l in self.lids]) < FIT_CLR:
                    return False
        if "MOTOR_D" in over:                                # the motor must also pass through its hole
            d = over["MOTOR_D"] + 2 * FIT_CLR
            m = mh.rod(d / 2, mh.MOTOR_LEN, "y", (mh.XM, mh.WALL + 1.0 + mh.MOTOR_LEN / 2, mh.ZM))
            if path([("the case", self.case)], [("motor", m)], IN, mh.MOTOR_LEN + mh.WALL + 6.0) is not None:
                return False
        return True


def limit(fits, base, far, tol=0.2):
    """The value nearest `far` that still fits, searching from `base` (which fits). Second value: True if even
    `far` fits, so the real limit is beyond the search."""
    if fits(far):
        return far, True
    ok, bad = base, far
    while abs(bad - ok) > tol:
        mid = (ok + bad) / 2
        ok, bad = (mid, bad) if fits(mid) else (ok, mid)
    return ok, False


def tolerance(pod, tray):
    rows = []                                                # (words, seller's number, lowest that fits, highest that fits)

    def one(words, pocket, key, far, index=None, low=None):
        base = getattr(mh, key)
        value = base if index is None else base[index]

        def fits(v):
            return pocket.fits({key: v if index is None else tuple(v if i == index else b for i, b in enumerate(base))})
        assert fits(value), f"{words}: does not fit even at the seller's number"
        hi = limit(fits, value, far)
        lo = limit(fits, value, low) if low is not None else None
        rows.append((words, value, lo, hi))
        print(f"    {words:<44} {value:6.1f}   " + (f"{lo[0]:5.1f} to " if lo else "   up to ") +
              f"{hi[0]:5.1f}{'+' if hi[1] else ' '}   room {hi[0] - value:4.1f}{'+' if hi[1] else ''}", flush=True)

    one("air valve: length, port to port", pod, "VALVE_L", 60.0)
    one("air valve: width", pod, "VALVE_W", 55.0)
    one("air valve: height", pod, "VALVE_H", 85.0)
    one("air valve: port centre above its base", pod, "PORT_Z", 60.0, low=0.0)
    one("barb adapter: how far it sticks out", pod, "ADAPT_OUT", 50.0)
    one("barb adapter: hex across corners", pod, "ADAPT_HEX", 30.0)
    one("airline: outside diameter", pod, "AIR_OD", 9.0)
    one("peroxide bottle: diameter", tray, "BOTTLE_D", 66.0)
    one("dosing pump: motor diameter", tray, "MOTOR_D", 34.0)
    one("dosing pump: motor length behind the wall", tray, "MOTOR_LEN", 80.0)
    one("circulation pump: length", tray, "CIRC", 112.0, index=0)
    one("circulation pump: width", tray, "CIRC", 62.0, index=1)
    one("circulation pump: height", tray, "CIRC", 60.0, index=2)
    one("circulation pump: gap between its two barbs", tray, "BARB_GAP", 40.0, low=4.0)
    one("water hose: outside diameter", tray, "HOSE_OD", 16.0)
    return rows


# ---------------------------------------------------------------------------------------------------------
# 4. WATER

def water_depth(litres, slope):
    """Depth of water in a box whose four walls each lean out `slope` mm between the bottom and the rim."""
    h = np.linspace(0.0, mh.TANK_DEPTH, 2415)
    grow = 2 * slope * h / mh.TANK_DEPTH
    area = (BOX_BOTTOM[0] + grow) * (BOX_BOTTOM[1] + grow)
    vol = np.concatenate(([0.0], np.cumsum((area[1:] + area[:-1]) / 2 * np.diff(h)))) / 1e6
    return float(np.interp(litres, vol, h)), float(vol[-1])


# ---------------------------------------------------------------------------------------------------------

def picture(pr, meshes, pod, tray):
    ink, soft, mark = "#191919", "#666666", "#257de0"
    fig, axs = plt.subplots(1, 3, figsize=(19, 6.6), gridspec_kw=dict(width_ratios=(1.15, 1, 1)))

    ax = axs[0]                                              # every spot printed over air, from above
    r = pr["case_combo"]
    img = np.ones(r["foot"].shape + (3,))
    img[r["foot"]] = matplotlib.colors.to_rgb("#d5dade")
    img[r["marks"] >= 0.6] = matplotlib.colors.to_rgb(mark)
    ext = (r["org"][0], r["org"][0] + r["foot"].shape[1] * PIX, r["org"][1], r["org"][1] + r["foot"].shape[0] * PIX)
    ax.imshow(img, origin="lower", extent=ext, interpolation="nearest")
    ax.set_title("1. Virtual print of case_combo, from above", fontsize=11, color=ink, loc="left")
    notes = [f"mm.  Blue = plastic laid over air (the zip-tie grooves and the tops of slots and holes).\n"
             f"Longest bridge {r['bridge'][0]:.1f} mm (limit {BRIDGE_MAX:.0f}); longest one-sided ledge {r['ledge'][0]:.1f} mm "
             f"(limit {LEDGE_MAX:.0f}).\nNothing is printed in mid-air, so no supports."]

    ax = axs[1]                                              # the valve dropping into the pod, seen from the front
    L, W = mh.POD_OUT
    mh.outline(ax, meshes["case_air"], (0, W / 2 + 6.0, 0), (0, 1, 0), 0, 2)
    sill = mh.AIR_NOTCH_Z - mh.AIR_SLOT_W / 2
    for x in (0.0, L - mh.WALL):                             # the open notches in the end walls
        ax.add_patch(plt.Rectangle((x - 0.6, sill), mh.WALL + 1.2, mh.CASE_H - sill + 1, fc="white", ec="#c2c2c2", ls=(0, (3, 2)), lw=0.8, zorder=3))
    for lift, alpha in ((92.0, 0.3), (0.0, 0.75)):
        for n in VALVE_SET:
            lo, hi = pod[n][0].bounds
            ax.add_patch(plt.Rectangle((lo[0], lo[2] + lift), hi[0] - lo[0], hi[2] - lo[2], color=pod[n][2], alpha=alpha, lw=0, zorder=4))
    ax.annotate("", xy=(L / 2, mh.CASE_H - 2), xytext=(L / 2, mh.CASE_H + 16), arrowprops=dict(arrowstyle="-|>", color=ink, lw=1.4), zorder=6)
    ax.annotate("valve", (L / 2, mh.FLOOR + 40), ha="center", fontsize=8.5, color=ink, zorder=6)
    ax.annotate("open notch", (L + 6, mh.CASE_H - 14), ha="left", va="center", fontsize=8, color=soft)
    ax.annotate("airline", (-16, mh.FLOOR + mh.PORT_Z + 8), ha="left", fontsize=8, color=soft)
    ax.set_xlim(-22, L + 44)
    ax.set_ylim(-6, mh.CASE_H + 100)
    ax.set_title("2. Assembly: the valve drops in with its tubes on", fontsize=11, color=ink, loc="left")
    notes.append("mm.  case_air from the front. The airline passes down the open notches in the end walls.\n"
                 "The whole path was checked every 2 mm; nothing touches.")

    ax = axs[2]                                              # the dosing tray from the side, cut through the motor's axis
    mh.outline(ax, meshes["case_peroxide"], (mh.XM, 0, 0), (1, 0, 0), 1, 2)
    lo, hi = tray["circulation pump"][0].bounds
    ax.add_patch(plt.Rectangle((lo[1], lo[2]), hi[1] - lo[1], hi[2] - lo[2], color=tray["circulation pump"][2], alpha=0.6, lw=0))
    ax.annotate("circulation\npump", ((lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2), ha="center", va="center", fontsize=8.5, color=ink)
    ax.annotate("", xy=((lo[1] + hi[1]) / 2, hi[2] + 3), xytext=((lo[1] + hi[1]) / 2, mh.CASE_H + 18), arrowprops=dict(arrowstyle="-|>", color=ink, lw=1.2))
    lo, hi = tray["dosing pump motor"][0].bounds
    ax.add_patch(plt.Rectangle((lo[1], lo[2]), hi[1] - lo[1], hi[2] - lo[2], color=tray["dosing pump motor"][2], alpha=0.6, lw=0))
    ax.add_patch(plt.Rectangle((-2 - mh.HEAD_LEN, mh.ZM - mh.HEAD_D / 2), mh.HEAD_LEN + 2, mh.HEAD_D, color=tray["dosing pump motor"][2], alpha=0.35, lw=0))
    ax.annotate("dosing pump", ((hi[1] - 2 - mh.HEAD_LEN) / 2, mh.ZM), ha="center", va="center", fontsize=8.5, color=ink)
    ax.annotate("", xy=(-4 - mh.HEAD_LEN, mh.ZM), xytext=(-34 - mh.HEAD_LEN, mh.ZM), arrowprops=dict(arrowstyle="-|>", color=ink, lw=1.2))
    ax.set_xlim(-42 - mh.HEAD_LEN, mh.TRAY_OUT[1] + 8)
    ax.set_ylim(-6, mh.CASE_H + 26)
    ax.set_title("3. Assembly: the two pumps go into the dosing tray", fontsize=11, color=ink, loc="left")
    notes.append("mm.  case_peroxide from the side, cut through the dosing pump's axis.\n"
                 "The circulation pump lies on its side at the back; both its hoses\n"
                 "leave through the slot behind the bottle cup.")

    for ax, note in zip(axs, notes):
        ax.set_aspect("equal")
        ax.set_xlabel(note, color=soft, fontsize=9, loc="left")
        ax.tick_params(colors=soft, labelsize=8)
        for sp in ax.spines.values():
            sp.set_color("#c2c2c2")
    fig.suptitle("Treatment housings: dry run on the computer (bought parts are plain stand-ins at the sellers' sizes)",
                 fontsize=12.5, fontweight="bold", color=ink, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.95))
    fig.savefig(os.path.join(HERE, "simulation.png"), dpi=115, facecolor="white", bbox_inches="tight", pad_inches=0.25)


def main():
    fails = []
    meshes = {n: load(n) for n in NAMES}
    check_fresh(meshes)

    print(f"1. PRINT   {LAYER} mm layers; a bridge may span {BRIDGE_MAX:.0f} mm, a one-sided ledge {LEDGE_MAX:.0f} mm")
    print(f"   {'file':<16}{'layers':>6}  {'longest bridge':>15}  {'longest ledge':>14}  {'mid-air':>8}  {'thin wall':>9}  {'filament':>9}  {'time':>6}")
    pr = {}
    for n in NAMES:
        r = pr[n] = print_sim(n, meshes[n])
        print(f"   {n:<16}{r['layers']:>6}  {r['bridge'][0]:>12.1f} mm  {r['ledge'][0]:>11.1f} mm  {r['island'][0]:>4.1f} mm2  "
              f"{r['thin'][0]:>5.1f} mm2  {r['grams']:>7.0f} g  {r['hours']:>4.1f} h", flush=True)
        if r["bridge"][0] > BRIDGE_MAX:
            fails.append(f"{n}: a {r['bridge'][0]:.1f} mm bridge at x, y, z = {r['bridge'][1]}")
        if r["ledge"][0] > LEDGE_MAX:
            fails.append(f"{n}: a {r['ledge'][0]:.1f} mm ledge with nothing under it at x, y, z = {r['ledge'][1]}")
        if r["island"][0] > 0.5:
            fails.append(f"{n}: {r['island'][0]:.1f} mm2 would be printed in mid-air at x, y, z = {r['island'][1]}")
        if r["thin"][0] > 1.0:
            fails.append(f"{n}: a wall thinner than {THIN} mm ({r['thin'][0]:.1f} mm2) at x, y, z = {r['thin'][1]}")
    worst = max(pr.values(), key=lambda r: r["bridge"][0])
    print(f"   longest bridge anywhere: {worst['bridge'][0]:.1f} mm in {worst['name']} at x, y, z = {worst['bridge'][1]}")

    print("2. ASSEMBLY   each part moved to its seat in a straight line, checked every 2 mm")
    pod, tray = mh.pod_parts(), mh.tray_parts()
    yb = mh.TRAY_OUT[1] + 0.4
    v = mh.POD_LID_VENTS
    lid_pod, lid_tray = mh.fitted_lid(*mh.POD_OUT, vents=v), mh.fitted_lid(*mh.TRAY_OUT, dx=mh.X0)
    print("  case_air")
    fails += assemble(meshes["case_air"], pod, pod_steps(), "case_air")
    print("  case_peroxide")
    fails += assemble(meshes["case_peroxide"], tray, tray_steps(), "case_peroxide")
    print("  case_combo")
    both = dict(tray, **mh.pod_parts(mh.X0, yb))
    fails += assemble(meshes["case_combo"], both, tray_steps() + pod_steps(), "case_combo")
    for label, case, lids, parts in (("case_air", meshes["case_air"], [lid_pod], pod),
                                     ("case_peroxide", meshes["case_peroxide"], [lid_tray], tray),
                                     ("case_combo", meshes["case_combo"],
                                      [lid_tray, mh.fitted_lid(*mh.POD_OUT, dx=mh.X0, dy=yb, vents=v)], both)):
        solids = [("the case", case)] + [(n, m) for n, (m, _, _) in parts.items()]
        hit = path(solids, [(f"lid {i + 1}", l) for i, l in enumerate(lids)], DOWN, 16.0)
        print(f"    {label + ': lid' + ('s' if len(lids) > 1 else ''):<22} {'down onto the walls':<26} " +
              ("clear" if hit is None else "BLOCKED: " + hit[1]), flush=True)
        if hit is not None:
            fails.append(f"{label}: {hit[1]}")
    # A case that must fail, to show the check notices something in the way: the lid is on before the valve.
    ctrl = path([("the case", meshes["case_air"]), ("the lid", lid_pod)], [(n, pod[n][0]) for n in VALVE_SET], DOWN, DROP)
    print("  control (lid screwed on first, then the valve): " +
          (f"blocked {ctrl[0]:.0f} mm above its seat, as it should be." if ctrl is not None else "NOT blocked"))
    if ctrl is None:
        fails.append("the assembly check did not notice a lid in the way")

    print(f"3. TOLERANCE   cases as printed; a part fits while it has {FIT_CLR} mm of room all round ('+' = fits beyond the search)")
    print(f"    {'size':<44} seller      fits")
    rows = tolerance(Pocket(meshes["case_air"], [lid_pod], mh.pod_parts),
                     Pocket(meshes["case_peroxide"], [lid_tray], mh.tray_parts))
    tight = [w for w, value, lo, hi in rows if hi[0] - value < 1.0 and not hi[1]]
    print("   less than 1 mm of room: " + ("; ".join(tight) if tight else "none"))

    print(f"4. WATER   {LITRES:.0f} L in a box {BOX_BOTTOM[0]} x {BOX_BOTTOM[1]} at the bottom, {mh.TANK_DEPTH} deep")
    for slope in BOX_SLOPES:
        depth, brim = water_depth(LITRES, slope)
        dry = mh.TANK_DEPTH - mh.ARM_DROP - mh.ARM_T - depth
        print(f"    walls leaning out {slope:4.0f} mm: water {depth:5.1f} mm deep (box holds {brim:4.1f} L); holder arm {dry:4.1f} mm above it")
        if dry < 10:
            fails.append(f"holder arm only {dry:.1f} mm above the water if the walls lean out {slope:.0f} mm")

    picture(pr, meshes, pod, tray)
    g = {n: pr[n]["grams"] for n in NAMES}
    h = {n: pr[n]["hours"] for n in NAMES}
    count = {"case_air": 7, "lid_air": 7, "case_peroxide": 1, "lid_peroxide": 1, "holder_air": 4,
             "holder_combo": 3, "holder_peroxide": 4, "intake_screen": 1}
    first = g["case_air"] + g["lid_air"] + g["holder_combo"] + g["intake_screen"]
    print(f"Filament for the 14-tank run (7 pods, 1 dosing tray, 11 holders, 1 screen): about "
          f"{sum(g[n] * c for n, c in count.items()):.0f} g, roughly {sum(h[n] * c for n, c in count.items()):.0f} h "
          f"of printing. First test batch: about {first:.0f} g.")
    print("wrote simulation.png")
    if fails:
        print("FAILED:")
        for f in fails:
            print("  - " + f)
        sys.exit(1)
    print("All four checks passed.")


if __name__ == "__main__":
    main()
