"""
make_plates.py -- pack the housing files onto print beds, so each print pass carries as much as it can
======================================================================================================
Run after make_housings.py:   python hardware/treatment_housings/make_plates.py            (both printers, about 10 minutes)
                              python hardware/treatment_housings/make_plates.py a1         (one printer)

For each printer it writes plates/<printer>/plate_N.stl and plates/<printer>.png (a map of the plates).
A plate file is the parts already placed on the bed: load ONE file per print and do not let the slicer split
it or arrange it again. Nothing here changes a part: a plate is copies of the STL files, moved and turned in
quarter turns only, so every part keeps its print position.

plate_1 is the fit test (one pod, its lid, one holder, the screen). Print it first and try the bought parts in
it before printing the rest. The other plates hold the rest of the 14-tank run, packed as tight as the search
below could get them. Plates that carry the dosing tray or its lid come last, because those two wait for the
pumps and the bottle to be measured.

How it packs: each part's outline seen from above is drawn on a 0.5 mm grid. Parts go on one at a time, each
into the free spot nearest the front (or the left) of the first bed that has room, keeping GAP between parts
and EDGE to the edge of the bed. Outlines may nest (two holders fit head to tail). TRIES different orders are
tried and the one that needs the fewest beds is kept. Then ROUNDS times, two or three beds are lifted off and
their parts packed again, to see whether a bed can be emptied into the others. The winner is measured again
from the placed solids before anything is written. The optional holders go wherever a bed still has room, or
on a bed of their own at the end.

The search is a good guess, not a proof that no tighter packing exists. On the 220 mm bed it finds 5 beds after
the test plate; 4 beds would each have to be as full as the fullest bed it ever produced (77% covered: four
pods and a holder), tray and holders included, so 5 is very likely the fewest.
"""
import os
import sys
import textwrap
import time

import numpy as np
import scipy.fft as sfft
import scipy.ndimage as ndi
import trimesh
from PIL import Image, ImageDraw
from scipy.spatial import cKDTree

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
PRINTERS = {"ender3v3": (220.0, 220.0), "a1": (256.0, 256.0)}     # bed x, y in mm (Creality Ender-3 V3, Bambu A1)
EDGE = 5.0                             # mm kept clear along every edge of the bed
GAP = 5.0                              # mm kept clear between parts (face to face; two corners may come to about 4.3)
CELL = 0.5                             # mm, the grid the outlines are drawn on
SUB = 4                                # each cell is drawn as SUB x SUB dots, so an outline is never drawn too small
# plate_1, the fit test: one tank's set. Printed first (README.md, "Print in this order").
TEST = ("case_air", "lid_air", "holder_combo", "intake_screen")
# What the 14-tank run needs in all, test parts included (README.md, "What the 14-tank run needs")
RUN = (("case_peroxide", 1), ("lid_peroxide", 1), ("case_air", 7), ("lid_air", 7),
       ("holder_combo", 3), ("holder_peroxide", 4), ("holder_air", 4), ("intake_screen", 1))
SPARE = ("holder_air", 3)              # optional holders for the 3 untreated tanks: added only where a plate has room
LAST = ("case_peroxide", "lid_peroxide")       # plates with these are printed last
WORDS = {"case_air": "pod", "lid_air": "pod lid", "case_peroxide": "dosing tray", "lid_peroxide": "tray lid",
         "holder_air": "holder, air", "holder_peroxide": "holder, peroxide", "holder_combo": "holder, both",
         "intake_screen": "screen"}
TRIES = 60                             # whole packing orders tried per printer (about 1 s each)
ROUNDS = 300                           # rounds of the squeeze that follows (about 0.3 s each)


def turned(mesh, k):
    """The part turned k quarter turns about the vertical, with its corner at the origin."""
    m = mesh.copy()
    m.apply_transform(trimesh.transformations.rotation_matrix(k * np.pi / 2, (0, 0, 1)))
    m.apply_translation(-m.bounds[0])
    return m


def outline(mesh):
    """Grid cells the part covers when seen from above. A cell counts if any dot inside it is covered."""
    w, h = np.ceil(mesh.extents[:2] / CELL - 1e-9).astype(int).tolist()
    img = Image.new("1", (w * SUB, h * SUB), 0)
    pen = ImageDraw.Draw(img)
    for t in mesh.vertices[mesh.faces][:, :, :2] * (SUB / CELL):
        pen.polygon([(float(x), float(y)) for x, y in t], fill=1, outline=1)
    return np.array(img, bool).reshape(h, SUB, w, SUB).any(axis=(1, 3))


class Shapes:
    """Every part's outline in its four quarter turns, ready to be tried on one bed size."""

    def __init__(self, masks, bed):
        self.rows = int(round((bed[1] - 2 * EDGE) / CELL))
        self.cols = int(round((bed[0] - 2 * EDGE) / CELL))
        self.fshape = (sfft.next_fast_len(self.rows, real=True), sfft.next_fast_len(self.cols, real=True))
        self.reach = GAP / CELL                              # cells that must stay empty around a part
        self.masks = {}
        for n, turns in masks.items():
            keep = {}
            for k, m in turns.items():                       # a turn that looks the same as an earlier one adds nothing
                fits = m.shape[0] <= self.rows and m.shape[1] <= self.cols
                if fits and not any(m.shape == o.shape and np.array_equal(m, o) for o in keep.values()):
                    keep[k] = m
            self.masks[n] = keep
        self.cells = {n: int(turns[0].sum()) for n, turns in masks.items()}
        self.f = {(n, k): np.conj(sfft.rfft2(m.astype(float), self.fshape))
                  for n, turns in self.masks.items() for k, m in turns.items()}


class Plate:
    def __init__(self, shapes):
        self.s = shapes
        self.occ = np.zeros((shapes.rows, shapes.cols), bool)        # cells under a part
        self.near = np.zeros((shapes.rows, shapes.cols), bool)       # cells closer than GAP to a part
        self.fnear = None                                            # transform of near, made when first needed
        self.room = self.near.size                                   # cells still open to a new part
        self.optional = False                                        # True for a plate that holds only optional parts
        self.items = []                                              # (name, quarter turns, column, row, spare?)
        self.full_for = set()                                        # part names that did not fit since the last change

    def spot(self, name, rule):
        """Best free place for a part. rule "front": lowest top edge, then furthest left. "left": the mirror of that."""
        s = self.s
        if s.cells[name] > self.room:
            return None
        if self.fnear is None:
            self.fnear = sfft.rfft2(self.near.astype(float), s.fshape)
        best = None
        for k, mask in s.masks[name].items():
            h, w = mask.shape
            # hits[r, c] = how many cells of the part would land on a kept-clear cell with its corner at (r, c)
            hits = sfft.irfft2(self.fnear * s.f[name, k], s.fshape)[:s.rows - h + 1, :s.cols - w + 1]
            free = hits < 0.5
            if rule == "front":
                rows = np.flatnonzero(free.any(axis=1))
                if not len(rows):
                    continue
                row = int(rows[0])
                col = int(np.flatnonzero(free[row])[0])
                key = (row + h, col)
            else:
                cols = np.flatnonzero(free.any(axis=0))
                if not len(cols):
                    continue
                col = int(cols[0])
                row = int(np.flatnonzero(free[:, col])[0])
                key = (col + w, row)
            if best is None or key < best[0]:
                best = (key, k, col, row)
        return best

    def add(self, name, k, col, row, spare=False):
        mask = self.s.masks[name][k]
        h, w = mask.shape
        assert not (self.near[row:row + h, col:col + w] & mask).any(), "placed too close to another part"
        self.occ[row:row + h, col:col + w] |= mask
        pad = int(np.ceil(self.s.reach)) + 1                 # only the cells around the new part can change
        r0, r1 = max(0, row - pad), min(self.s.rows, row + h + pad)
        c0, c1 = max(0, col - pad), min(self.s.cols, col + w + pad)
        self.near[r0:r1, c0:c1] |= ndi.distance_transform_edt(~self.occ[r0:r1, c0:c1]) <= self.s.reach
        self.room = int(self.near.size - self.near.sum())
        self.fnear = None
        self.items.append((name, k, col, row, spare))
        self.full_for.clear()


def place(plates, name, shapes, rule, new_plate=True, spare=False):
    for p in plates:
        if name in p.full_for:
            continue
        s = p.spot(name, rule)
        if s is None:
            p.full_for.add(name)
            continue
        p.add(name, s[1], s[2], s[3], spare)
        return True
    if not new_plate:
        return False
    p = Plate(shapes)
    s = p.spot(name, rule)
    assert s is not None, f"{name} does not fit this bed at all"
    p.add(name, s[1], s[2], s[3], spare)
    plates.append(p)
    return True


def pack(order, shapes, rule, limit=None):
    """The plates this order of part names fills, or None as soon as it would need more than limit plates."""
    plates = []
    for name in order:
        if not place(plates, name, shapes, rule, new_plate=limit is None or len(plates) < limit):
            return None
    return plates


def waits(plate):
    return any(i[0] in LAST for i in plate.items)


def worth(plates):
    """Smaller is better: fewer beds, then fewer beds that wait for the pumps, then the parts drawn together
    (full beds and one nearly empty one, rather than all of them half full)."""
    return (len(plates), sum(waits(p) for p in plates), -round(sum(p.occ.mean() ** 2 for p in plates), 6))


def orders(need, size, rng):
    """TRIES (order, rule) pairs. Big parts first is the usual good start; the rest are shuffles of it."""
    kinds = sorted(need, key=lambda n: -size[n])
    big_first = [n for n in kinds for _ in range(need[n])]
    yield big_first, "front"
    yield big_first, "left"
    for t in range(TRIES - 2):
        rule = ("front", "left")[t % 2]
        how = (t // 2) % 3
        if how == 0:                                         # whole kinds, in a random order
            yield [n for i in rng.permutation(len(kinds)) for n in [kinds[i]] * need[kinds[i]]], rule
        elif how == 1:                                       # big first, loosely
            yield sorted(big_first, key=lambda n: -size[n] * rng.lognormal(0.0, 0.5)), rule
        else:                                                # every part in a random order
            yield [big_first[i] for i in rng.permutation(len(big_first))], rule


def squeeze(plates, shapes, size, rng, log=None):
    """Try to empty a bed into the others. Each round lifts two or three beds off and packs their parts again in a
    new order; the result is kept if it is no worse (see worth). Parts drift together until a bed is left over."""
    for r in range(ROUNDS):
        if len(plates) < 2:
            break
        emptiest = min(range(len(plates)), key=lambda i: plates[i].occ.mean())
        take = {emptiest} if rng.random() < 0.7 else set()   # usually the emptiest bed is one of them
        many = min(len(plates), 2 + int(rng.integers(2)))
        while len(take) < many:
            take.add(int(rng.integers(len(plates))))
        pool = [i[0] for j in sorted(take) for i in plates[j].items]
        if rng.random() < 0.5:
            order = sorted(pool, key=lambda n: -size[n] * rng.lognormal(0.0, 0.5))
        else:
            order = [pool[i] for i in rng.permutation(len(pool))]
        new = pack(order, shapes, ("front", "left")[r % 2], len(take))
        if new is None:
            continue
        trial = [p for j, p in enumerate(plates) if j not in take] + new
        if worth(trial) <= worth(plates):
            if log and len(trial) < len(plates):
                log(f"    round {r + 1}: down to {len(trial)} plates after the test plate")
            plates = trial
    return plates


def plan(bed, masks, log=None):
    """The plates for one bed size: the fit test first, then the rest of the run in as few plates as were found."""
    shapes = Shapes(masks, bed)
    test = pack(TEST, shapes, "front")
    assert len(test) == 1, "the fit-test parts do not fit one bed"
    need = dict(RUN)
    for n in TEST:
        need[n] -= 1
    need = {n: c for n, c in need.items() if c > 0}
    size = {n: int(masks[n][0].sum()) for n in need}
    rng = np.random.default_rng(7)
    best = None
    for t, (order, rule) in enumerate(orders(need, size, rng)):
        plates = pack(order, shapes, rule, best and len(best))   # an order that needs more beds than the best is dropped
        if plates is not None and (best is None or worth(plates) < worth(best)):
            if log and (best is None or len(plates) < len(best)):
                log(f"    order {t + 1}: {len(plates)} plates after the test plate")
            best = plates
    plates = squeeze(best, shapes, size, rng, log)
    plates.sort(key=lambda p: (waits(p), -p.occ.mean()))
    left = SPARE[1]
    for _ in range(SPARE[1]):                                # the optional holders go wherever a plate still has room
        left -= place(plates, SPARE[0], shapes, "front", new_plate=False, spare=True)
    if left:                                                 # no room for these: a plate of their own, to print or to skip
        for p in pack([SPARE[0]] * left, shapes, "front"):
            p.items = [i[:4] + (True,) for i in p.items]
            p.optional = True
            plates.append(p)
    got = {}
    for p in test + plates:
        for name, _, _, _, spare in p.items:
            if not spare:
                got[name] = got.get(name, 0) + 1
    assert got == dict(RUN), f"the plates hold {got}, the run needs {dict(RUN)}"
    return test + plates


def solids(plate, parts):
    """The placed parts as solids in bed coordinates (origin at the bed's front left corner)."""
    out = []
    for name, k, col, row, spare in plate.items:
        m = turned(parts[name], k)
        m.apply_translation((EDGE + col * CELL, EDGE + row * CELL, 0.0))
        out.append((name, m, spare))
    return out


def check(placed, bed):
    """Measured from the solids, not from the grid: everything on the bed, and how close the closest two parts are."""
    clouds = []
    for name, m, _ in placed:
        lo, hi = m.bounds
        assert lo[0] >= EDGE - 0.01 and lo[1] >= EDGE - 0.01 and hi[0] <= bed[0] - EDGE + 0.01 and hi[1] <= bed[1] - EDGE + 0.01, \
            f"{name} is closer than {EDGE} mm to the edge of the bed"
        assert abs(lo[2]) < 1e-6, f"{name} is not sitting on the bed"
        clouds.append(np.vstack([m.vertices, trimesh.sample.sample_surface(m, 20000, seed=3)[0]])[:, :2])
    closest = np.inf
    for i in range(len(clouds)):
        tree = cKDTree(clouds[i])
        for j in range(i + 1, len(clouds)):
            closest = min(closest, float(tree.query(clouds[j])[0].min()))
    return closest


def contents(plate):
    count = {}
    for name, _, _, _, spare in plate.items:
        key = WORDS[name] + (" (optional)" if spare else "")
        count[key] = count.get(key, 0) + 1
    return ", ".join(f"{c} x {w}" for w, c in count.items())


def picture(printer, bed, plates):
    ink, soft, line = "#191919", "#666666", "#c2c2c2"
    n = len(plates)
    cols = min(n, 3)
    rows = -(-n // cols)
    fig, axs = plt.subplots(rows, cols, figsize=(6.2 * cols, 7.0 * rows), squeeze=False)
    for ax in axs.flat[n:]:
        ax.set_axis_off()
    for i, (ax, p) in enumerate(zip(axs.flat, plates)):
        img = np.ones(p.occ.shape + (3,))
        img[p.occ] = matplotlib.colors.to_rgb("#d5dade")
        img[p.occ & ~ndi.binary_erosion(p.occ, iterations=1)] = matplotlib.colors.to_rgb("#7d8790")
        ax.imshow(img, origin="lower", interpolation="nearest",
                  extent=(EDGE, EDGE + p.occ.shape[1] * CELL, EDGE, EDGE + p.occ.shape[0] * CELL))
        ax.add_patch(plt.Rectangle((0, 0), bed[0], bed[1], fill=False, ec=ink, lw=1.4))
        ax.add_patch(plt.Rectangle((EDGE, EDGE), bed[0] - 2 * EDGE, bed[1] - 2 * EDGE, fill=False, ec=line, lw=0.8, ls=(0, (4, 3))))
        for name, k, col, row, spare in p.items:
            mask = p.s.masks[name][k]
            ys, xs = np.nonzero(mask)
            x = EDGE + (col + np.median(xs)) * CELL
            y = EDGE + (row + np.median(ys)) * CELL
            ax.annotate(WORDS[name] + ("\noptional" if spare else ""), (x, y), ha="center", va="center", fontsize=8,
                        color=ink, rotation=90 if mask.shape[0] > 1.6 * mask.shape[1] else 0,
                        bbox=dict(boxstyle="round,pad=0.15", fc="white", ec="none", alpha=0.75))
        ax.set_xlim(-4, bed[0] + 4)
        ax.set_ylim(-4, bed[1] + 4)
        ax.set_aspect("equal")
        head = f"plate_{i + 1}.stl" + ("   PRINT FIRST: the fit test" if i == 0 else "   OPTIONAL: print it or skip it" if p.optional else "")
        ax.set_title(head + "\n" + "\n".join(textwrap.wrap(contents(p), 78)), fontsize=9.5, color=ink, loc="left", linespacing=1.5)
        ax.tick_params(colors=soft, labelsize=8)
        for sp in ax.spines.values():
            sp.set_visible(False)
    must = sum(not p.optional for p in plates)
    fig.suptitle(f"{printer}: {bed[0]:.0f} x {bed[1]:.0f} mm bed, {must} print passes for the 14-tank run"
                 + (f" and {n - must} optional" if n > must else "")
                 + f" (front of the bed at the bottom; dashed line = {EDGE:.0f} mm from the edge)",
                 fontsize=12.5, fontweight="bold", color=ink, x=0.01, ha="left")
    fig.tight_layout(rect=(0, 0, 1, 0.97), h_pad=2.5)
    fig.savefig(os.path.join(HERE, "plates", f"{printer}.png"), dpi=110, facecolor="white", bbox_inches="tight", pad_inches=0.25)
    plt.close(fig)


def load():
    parts = {}
    for name, _ in RUN:
        parts[name] = trimesh.load(os.path.join(HERE, name + ".stl"), force="mesh")
        assert parts[name].is_watertight, f"{name}.stl is not a closed solid: run make_housings.py first"
    return parts, {name: {k: outline(turned(m, k)) for k in range(4)} for name, m in parts.items()}


def main():
    t0 = time.time()
    say = lambda s: print(s, flush=True)
    wanted = sys.argv[1:] or list(PRINTERS)                  # a printer name after the script name does only that one
    assert all(p in PRINTERS for p in wanted), f"printers are {list(PRINTERS)}"
    parts, masks = load()
    for printer in wanted:
        bed = PRINTERS[printer]
        say(f"{printer}: {bed[0]:.0f} x {bed[1]:.0f} mm bed, trying {TRIES} packing orders, then {ROUNDS} squeeze rounds")
        plates = plan(bed, masks, say)
        folder = os.path.join(HERE, "plates", printer)
        os.makedirs(folder, exist_ok=True)
        for f in os.listdir(folder):                         # old plates would be stale
            if f.startswith("plate_") and f.endswith(".stl"):
                os.remove(os.path.join(folder, f))
        must = sum(not p.optional for p in plates)
        say(f"  {must} plates (the fit test and {must - 1} more)"
            + (f", and {len(plates) - must} optional plate for the optional holders, which found no room" if len(plates) > must
               else f", with the {SPARE[1]} optional holders fitted in"))
        for i, p in enumerate(plates):
            placed = solids(p, parts)
            closest = check(placed, bed)
            assert closest >= GAP - 1.0, f"{printer} plate {i + 1}: two parts are only {closest:.1f} mm apart"
            plate = trimesh.util.concatenate([m for _, m, _ in placed])
            plate.export(os.path.join(folder, f"plate_{i + 1}.stl"))
            ex = plate.bounds
            near = f"closest two parts {closest:.1f} mm" if len(placed) > 1 else "one part"
            say(f"  plate_{i + 1}.stl  {contents(p)};  uses x {ex[0][0]:.0f} to {ex[1][0]:.0f}, y {ex[0][1]:.0f} to {ex[1][1]:.0f}, "
                f"{ex[1][2]:.0f} high;  {near};  bed {100 * p.occ.mean():.0f}% covered")
        picture(printer, bed, plates)
    say(f"wrote plates/<printer>/plate_N.stl and plates/<printer>.png  ({time.time() - t0:.0f} s)")


if __name__ == "__main__":
    sys.exit(main())
