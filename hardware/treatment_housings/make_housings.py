"""
make_housings.py -- printable housings for the three bench treatments, v1 (2026-12-07)
======================================================================================
Three housings, one per treatment, plus the holder that keeps the tubes in the same spot in every tank.

  case_air       AIR ONLY. A pod for one 12 V air valve (design basis: Atlantic Valves RSC-2-12VDC with a
                 3/16 in barb adapter in each port). Airline in one end, out the other, PG7 gland for the
                 2 valve wires, vent slots (the coil is on for up to 192 h), ears to screw it to a board.
  case_peroxide  PEROXIDE ONLY. A cup for the peroxide bottle joined to a lidded tray for the dosing
                 module: the peristaltic pump bolts to the front wall (head outside, motor inside) and the
                 circulation pump is zip-tied to the floor. The flow switch, the tee and the check valve
                 go on the outlet hose outside the tray.
  case_combo     AIR + PEROXIDE. case_peroxide and the valve pod in one body. It takes the same two lids.
  lid_air, lid_peroxide   flat lids, M3 screws into the corner posts.
  holder_air / holder_peroxide / holder_combo
                 Clips on the tank rim; an arm ABOVE the water holds the airline, the peroxide outlet hose
                 and the intake hose. The holder itself stays out of the culture.
  intake_screen  Slotted cap for the end of the intake hose (2.5 mm slots). The only printed part in the water.

Every purchased-part size below has its source beside it. NOTHING HAS BEEN MEASURED: when a part arrives,
measure it with calipers, change its number and rerun. The script refuses to export if a stand-in for a
bought part cuts into the plastic, sits too close to it, or if a straight airline or hose misses its slot
(check_fit and the rules in main). It does not model hose bends, wires, or the real shape of any part.
Do not print case_peroxide or case_combo before the pumps are in hand.

Printing (PETG, 0.2 mm layers, 4+ walls, 20% infill): every file is exported in its print orientation and
none needs supports. Biggest part is under 210 mm so it fits a 220 mm bed (Ender-3 V3); BED_XY is a number.

Run from repo root:  python hardware/treatment_housings/make_housings.py
Writes the STLs, preview.png and layout.png next to this script. Then run simulate.py (same folder): it
prints each file layer by layer on the computer, moves every part into place, and finds how far off a
seller's number can be before the part stops fitting.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import trimesh
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

HERE = os.path.dirname(os.path.abspath(__file__))
ROT = trimesh.transformations.rotation_matrix

# ---- printer (smallest of the two: Creality Ender-3 V3 220 x 220 x 250; Bambu A1 is 256 cubed)
BED_XY, BED_Z, MARGIN = 220.0, 240.0, 10.0

# ---- shared (mm). Same conventions as hardware/sensing_head/make_head.py
WALL, FLOOR, LID_T = 2.4, 3.0, 2.4     # 2.4 walls = 6 lines of a 0.4 nozzle; the floor keeps 3 for the tie grooves
CLR = 0.3                             # printed holes come out ~0.2 small
PILOT_R, CLEAR_R = 1.25, 1.7           # M3 self-tapping pilot / clearance
M25_PILOT_R = 1.05                     # M2.5 screws for the dosing pump's ears
GLAND_D = 12.8                         # PG7 cable gland thread (12.5 mm); Vihaan owns a 25-pack
GLAND_NUT = 22.0                       # PG7 lock nut across corners (19 mm hex is 21.9), inside the wall
POST, PILOT_DEPTH = 8.0, 12.0          # corner posts that take the lid screws
LIP_T, LIP_H, LIP_CLR = 2.0, 4.0, 0.4  # locating lip under each lid, and its gap to the walls
TIE_L, TIE_W, TIE_GROOVE = 6.5, 2.4, 1.2   # zip-tie slot (ties up to 4.8 mm wide) and its groove under the floor
IN_H = 76.0                            # inside height of every case
CASE_H = FLOOR + IN_H

# ---- air valve: Atlantic Valves RSC-2-12VDC (spec sheet: 1.53 in port to port, 1.24 in wide, 2.64 in high, +/-5%)
# 1/4 in NPT ports, opens from 0 psi, rated to stay on. It has no flat base: it stands on a small foot
# (about 28 x 20 mm in the seller's CAD file), so the zip ties over the adapters do the holding.
VALVE_L, VALVE_W, VALVE_H, VALVE_TOL = 38.9, 31.5, 67.1, 1.05
ADAPT_OUT = 34.1                       # barb adapter US Plastic 61153 (1/4 in NPT): 41.1 long, at least 7 mm screwed in
ADAPT_HEX = 16.7                       # its 0.57 in hex, across corners
PORT_Z = 18.5                          # port centre above the valve's foot: 18.6 in the seller's CAD file, 18.4 scaled
                                       # off the spec-sheet drawing; not a published number, so measure it
AIR_OD = 6.35                          # airline tubing 3/16 in ID x 1/4 in OD
POD_L, POD_W = 116.0, 50.0             # inside of the valve pod
AIR_SLOT_W, AIR_NOTCH_Z = AIR_OD + 1.0, FLOOR + 6.5   # open-top notch in each end wall: takes any port 6 mm or more up
POD_GLAND_X, POD_GLAND_Z = 22.5, 40.0  # PG7 gland on the back wall: from the right end, and height (between the vent rows)

# ---- dosing module
BOTTLE_D, BOTTLE_H = 61.0, 131.0       # Nalgene 250 mL amber HDPE wide-mouth (US Plastic 70323)
CUP_ID, CUP_WALL = BOTTLE_D + 2.0, 2.4
CUP_OD = CUP_ID + 2 * CUP_WALL
MOTOR_D, MOTOR_LEN = 27.8, 50.0        # Adafruit 1150: motor 27 (27.8 on the 5 V version). Length behind the flange is
                                       # not published: about 43 to the solder tabs in photos, 48.5 from the 72 mm total
HEAD_D, HEAD_LEN = 32.0, 21.0          # pump head, from look-alike listings (RobotDigg 31.7 x 20.1)
PUMP_HOLES = 50.0                      # mounting holes centre to centre (Adafruit); 2.7 mm holes
CIRC = (90.0, 35.0, 43.0)              # circulation pump, R385 type (86-90 long, 40-43 x 35), lying ON ITS SIDE: both
BARB_GAP = 20.0                        # barbs are on the head end, about 20 mm apart (scaled from a seller's photo),
                                       # so on its side one barb sits above the other and both hoses can run level
# The flow switch is NOT in the tray. It is a straight-through part, and with both pump hoses leaving the same
# end there is only 19 mm to turn a hose back inside. It goes on the outlet hose outside, which also keeps it
# away from the two motors (its listing says magnets nearby upset it).
HOSE_OD = 11.1                         # water hose 5/16 in ID x 7/16 in OD: R385 barbs are 8 to 8.5 mm outside, so a
                                       # 1/4 in hose does not go on. Set this to the hose you buy
HOSE_SLOT_W = 14.0                     # width of the hose slots: takes any hose up to 1/2 in (12.7 mm) outside
DOSE_SLOT = 5.6                        # notch for the dosing tube (Adafruit: about 4 mm OD)
COMP_X, COMP_Y = 126.0, 112.0          # inside of the dosing tray
X0 = CUP_OD - CUP_WALL                 # where the tray starts; the cup shares its left wall
XM, ZM = X0 + WALL + 24.0, 50.0        # dosing pump motor axis on the front wall
FRONT_BAY, REAR_BAY = (9.0, 47.0), (58.0, 105.0)   # zip-tie slot rows (distance from the inside front wall). The pump
                                       # goes in the rear bay; the front rows are spare (under the dosing pump motor)
STRAP_U = (30.0, 70.0, 110.0)          # strap lines (distance from the inside left wall)
HOSE_SLOT = (FLOOR + 10.0, FLOOR + 34.0)   # tall hose slots in the side walls: hose centres 10 to 34 mm above the floor,
                                       # tall enough for the pump's two hoses one above the other
TRAY_GLAND = (45.0, 60.0)              # PG7 gland on the tray's right wall: from the inside front wall, and height.
                                       # Its nut stays clear of the pump's way in, even for a pump lying flat

# ---- tank holder. Measure the box rim before printing: the Sterilite 12 qt rim is not published.
RIM_SLOT = 14.0                        # rim width + 2 mm; the set screw takes up to 8 mm of slack
RIM_LIP = 10.0                         # height of the rim's outer lip (a guess): the set screw presses on its middle
TANK_DEPTH, WATER_DEPTH, TANK_HALF = 120.7, 70.0, 131.0   # Sterilite 12 qt inside height; 6 L of water; rim to tank middle (estimate)
HOLD_W, HOLD_T = 30.0, 5.0
MAST_X = 22.0                          # arm starts this far inside the rim (the box wall slopes ~17 mm inward)
ARM_DROP, ARM_T = 30.0, 4.0            # arm hangs 30 mm below the rim: about 15-20 mm above 6 L of water
KEY_X, INTAKE_X = 130.0, 60.0          # airline at the tank middle; intake hose 60 mm in from the rim
OUTLET_X = 155.0                       # outlet hose: 25 mm past the airline (clear of a 25 mm air stone), 95 from the intake


def box(sx, sy, sz, cx=0, cy=0, cz=0):
    m = trimesh.creation.box(extents=(sx, sy, sz))
    m.apply_translation((cx, cy, cz))
    return m


def span(x, y, z):
    """Box from (lo, hi) pairs."""
    return box(x[1] - x[0], y[1] - y[0], z[1] - z[0], sum(x) / 2, sum(y) / 2, sum(z) / 2)


def cyl(r, h, cx=0, cy=0, z0=0, sections=96):
    m = trimesh.creation.cylinder(radius=r, height=h, sections=sections)
    m.apply_translation((cx, cy, z0 + h / 2))
    return m


def rod(r, h, axis, c, sections=64):
    """Cylinder centred on c with its axis along 'x' or 'y'."""
    m = trimesh.creation.cylinder(radius=r, height=h, sections=sections)
    m.apply_transform(ROT(np.pi / 2, (0, 1, 0) if axis == "x" else (1, 0, 0)))
    m.apply_translation(c)
    return m


def hull(*meshes):
    return trimesh.Trimesh(vertices=np.vstack([m.vertices for m in meshes])).convex_hull


def join(m, parts):
    for p in parts:
        m = m.union(p, engine="manifold")
    return m


def cut_all(m, cutters):
    # One at a time: a concatenated cutter leaves overlaps uncut (trimesh/manifold).
    for c in cutters:
        m = m.difference(c, engine="manifold")
    return m


def tie_pair(x, y0, y1):
    """Two slots through the floor for one zip tie, and a groove under the floor so the tie sits flush."""
    return [box(TIE_L, TIE_W, FLOOR + 2, x, y, FLOOR / 2) for y in (y0, y1)] + [
        box(TIE_L, y1 - y0 + TIE_W, TIE_GROOVE + 0.01, x, (y0 + y1) / 2, TIE_GROOVE / 2 - 0.005)]


def post_xy(L, W):
    e = WALL + POST / 2
    return [(x, y) for x in (e, L - e) for y in (e, W - e)]


def shell(L, W):
    """Open-top box, outside L x W x CASE_H with a corner at the origin, and four screw posts."""
    m = span((0, L), (0, W), (0, CASE_H)).difference(
        span((WALL, L - WALL), (WALL, W - WALL), (FLOOR, CASE_H + 1)), engine="manifold")
    m = join(m, [box(POST + 1, POST + 1, CASE_H - FLOOR + 0.5, x + np.sign(L / 2 - x) * -0.5,
                     y + np.sign(W / 2 - y) * -0.5, (CASE_H + FLOOR - 0.5) / 2) for x, y in post_xy(L, W)])
    return cut_all(m, [cyl(PILOT_R, PILOT_DEPTH + 1, x, y, CASE_H - PILOT_DEPTH, 24) for x, y in post_xy(L, W)])


def teardrop(r, h, axis, c):
    """Round hole through a wall along 'x' or 'y' with a 45-degree pointed top, so it prints without supports."""
    tip = box(h if axis == "x" else 0.2, h if axis == "y" else 0.2, 0.2, c[0], c[1], c[2] + r * np.sqrt(2) - 0.1)
    return hull(rod(r, h, axis, c), tip)


def lid(L, W, vents=0):
    """Flat plate (printed plate-down) with four lip bars that drop inside the walls, clear of the posts.
    vents: number of 3 x 30 mm slots through the plate (the valve pod's lid lets the coil's heat out)."""
    e = WALL + POST + 0.6
    o = WALL + LIP_CLR + LIP_T / 2
    z = (LID_T - 0.5, LID_T + LIP_H)
    bars = [span((e, L - e), (y - LIP_T / 2, y + LIP_T / 2), z) for y in (o, W - o)] + \
           [span((x - LIP_T / 2, x + LIP_T / 2), (e, W - e), z) for x in (o, L - o)]
    m = join(span((0, L), (0, W), (0, LID_T)), bars)
    slots = [box(3.0, 30.0, LID_T + 2, L / 2 + (k - (vents - 1) / 2) * 12.0, W / 2, LID_T / 2) for k in range(vents)]
    return cut_all(m, [cyl(CLEAR_R, LID_T + 2, x, y, -1, 24) for x, y in post_xy(L, W)] + slots)


POD_LID_VENTS = 5
POD_OUT = (POD_L + 2 * WALL, POD_W + 2 * WALL)
TRAY_OUT = (COMP_X + 2 * WALL, COMP_Y + 2 * WALL)


def case_air(ears=True, vent_walls=(0, 1)):
    L, W = POD_OUT
    m = shell(L, W)
    cuts = []
    for x in (WALL / 2, L - WALL / 2):                      # open-top airline notch in each end wall:
        cuts.append(hull(rod(AIR_SLOT_W / 2, WALL + 2, "x", (x, W / 2, AIR_NOTCH_Z)),    # the valve drops in with
                         box(WALL + 2, AIR_SLOT_W, 0.2, x, W / 2, CASE_H + 0.5)))        # its tubes already on
    cuts.append(teardrop(GLAND_D / 2, WALL + 2, "y", (L - POD_GLAND_X, W - WALL / 2, POD_GLAND_Z)))   # PG7 gland
    for side in vent_walls:                                 # low and high vent slots: air rises past the coil
        y = WALL / 2 if side == 0 else W - WALL / 2
        cuts += [box(3.0, WALL + 2, 12.0, L / 2 + k * 14.0, y, zc) for k in range(-2, 3) for zc in (14.0, 64.0)]
    for sx in (-1, 1):                                      # zip tie over each barb adapter's hex
        cuts += tie_pair(L / 2 + sx * 27.0, W / 2 - 13.0, W / 2 + 13.0)
    if ears:
        m = join(m, [span((-14, 0.5), (0, W), (0, FLOOR)), span((L - 0.5, L + 14), (0, W), (0, FLOOR))])
        cuts += [cyl(2.25, FLOOR + 2, -7, 10, -1, 32), cyl(2.25, FLOOR + 2, L + 7, W - 10, -1, 32)]
    return cut_all(m, cuts)


def case_peroxide():
    L, W = TRAY_OUT
    tray = shell(L, W)
    tray.apply_translation((X0, 0, 0))
    r = CUP_OD / 2
    # The cup is trimmed 0.5 mm into the tray's left wall, so its curve never touches the tray's inside face.
    cup = trimesh.boolean.intersection(
        [cyl(r, CASE_H, r, r), span((-1, X0 + 0.5), (-1, CUP_OD + 1), (-1, CASE_H + 1))], engine="manifold")
    m = join(cup, [span((r, X0 + 0.5), (0, CUP_OD), (0, CASE_H)), tray])
    # rib behind the right pump screw (the left one lands in the wall and the corner post)
    m = m.union(span((XM + PUMP_HOLES / 2 - 4.5, XM + PUMP_HOLES / 2 + 4.5), (WALL - 0.5, WALL + 7),
                     (FLOOR - 0.5, ZM + 4.5)), engine="manifold")
    ix, iy = X0 + WALL, WALL                                 # inside corner of the tray
    rv = sum(REAR_BAY) / 2
    cuts = [cyl(CUP_ID / 2, CASE_H, r, r, FLOOR), cyl(2.0, FLOOR + 2, r, r, -1, 24),      # cup bore, drain
            teardrop((MOTOR_D + 1.2) / 2, WALL + 2, "y", (XM, WALL / 2, ZM)),             # motor hole
            hull(rod(DOSE_SLOT / 2, WALL + 2, "y", (XM + 38, WALL / 2, CASE_H - 6.7)),    # dosing tube notch
                 box(DOSE_SLOT, WALL + 2, 0.2, XM + 38, WALL / 2, CASE_H + 0.5)),
            cyl(2.0, FLOOR + 2, ix + COMP_X - 5, iy + 54, -1, 24)]                        # tray drain
    cuts += [rod(M25_PILOT_R, 21, "y", (XM + s * PUMP_HOLES / 2, 0, ZM), 24) for s in (-1, 1)]   # about 10 mm of thread
    for u in STRAP_U:
        for v0, v1 in (FRONT_BAY, REAR_BAY):
            cuts += tie_pair(ix + u, iy + v0, iy + v1)
    hose = HOSE_SLOT_W / 2
    for x in (X0 + WALL / 2, X0 + L - WALL / 2):             # left (behind the bottle cup) and right: the pump can face either way
        cuts.append(hull(*[rod(hose, WALL + 2, "x", (x, iy + rv, z)) for z in HOSE_SLOT]))  # tall slot, in line with the pump
    cuts.append(teardrop(GLAND_D / 2, WALL + 2, "x", (X0 + L - WALL / 2, iy + TRAY_GLAND[0], TRAY_GLAND[1])))  # PG7 gland
    return cut_all(m, cuts)


def case_combo():
    """case_peroxide with the valve pod on its back wall. 0.4 mm between them so both lids drop on."""
    pod = case_air(ears=False, vent_walls=(1,))
    y = TRAY_OUT[1] + 0.4
    pod.apply_translation((X0, y, 0))
    return join(case_peroxide(), [span((X0, X0 + POD_OUT[0]), (y - 1, y + 1), (0, CASE_H)), pod])


def holder(air=True, dose=True):
    """Rim clip + arm, a flat profile HOLD_W wide. x = into the tank from the rim's inner edge, z = 0 at the
    rim top. Exported lying on its side."""
    t, zb = HOLD_T, -ARM_DROP - ARM_T
    y = (0, HOLD_W)
    m = join(span((-RIM_SLOT - t, MAST_X + t), y, (0, t)), [
        span((-RIM_SLOT - t, -RIM_SLOT), y, (-22, 0.5)),                 # outer leg (takes the set screw)
        span((0, 4), y, (-8, 0.5)),                                      # inner lip
        span((MAST_X, MAST_X + t), y, (zb, 0.5)),                        # mast
        span((MAST_X, (OUTLET_X if dose else KEY_X) + 12), y, (zb, -ARM_DROP)),   # arm, 12 mm past its last clip
        hull(span((MAST_X + t - 0.5, MAST_X + t + 25), y, (-ARM_DROP - 0.5, -ARM_DROP - 0.4)),
             span((MAST_X + t - 0.5, MAST_X + t - 0.4), y, (-ARM_DROP - 0.5, -ARM_DROP + 25)))])   # gusset
    cuts = [rod(PILOT_R, t + 2, "x", (-RIM_SLOT - t / 2, HOLD_W / 2, -RIM_LIP / 2), 24)]  # M3 set screw, on the rim's lip

    def key(x, od):                                          # hole that grips the tube + side entry slot. Every slot
        yc = HOLD_W - od / 2 - 3.0                           # opens on the same edge, the top one when printed, so the
        return [cyl(od / 2 - 0.1, ARM_T + 2, x, yc, zb - 1, 48),   # first layer is one piece (the slicer warned about
                span((x - od * 0.375, x + od * 0.375), (yc, HOLD_W + 1), (zb - 1, -ARM_DROP + 1))]   # a loose tip)
    if air:
        cuts += key(KEY_X, AIR_OD)
    if dose:
        cuts += key(OUTLET_X, HOSE_OD) + key(INTAKE_X, HOSE_OD)
    m = cut_all(m, cuts)
    m.apply_transform(ROT(np.pi / 2, (1, 0, 0)))             # lay the profile on the bed
    m.apply_translation(-m.bounds[0])
    return m


def intake_screen():
    """Cap for the intake hose end, printed closed end down: 12 mm socket, then a slotted chamber."""
    r = max(8.0, HOSE_OD / 2 + 2.4)                          # at least 2.4 mm of wall round the hose socket
    m = cyl(r, 32.0)
    cuts = [cyl(4.0, 19.0, z0=2.0), cyl((HOSE_OD + 0.1) / 2, 13.0, z0=20.0)]
    for a in range(0, 180, 60):                              # 3 through-slots = 6 openings, 2.5 mm wide
        s = box(2.5, 2 * r + 4.0, 14.0, cz=11.0)
        s.apply_transform(ROT(np.radians(a), (0, 0, 1)))
        cuts.append(s)
    return cut_all(m, cuts)


def build():
    return {
        "case_air": case_air(), "lid_air": lid(*POD_OUT, vents=POD_LID_VENTS),
        "case_peroxide": case_peroxide(), "lid_peroxide": lid(*TRAY_OUT),
        "case_combo": case_combo(),
        "holder_air": holder(air=True, dose=False), "holder_peroxide": holder(air=False, dose=True),
        "holder_combo": holder(), "intake_screen": intake_screen(),
    }


# ---------------------------------------------------------------------------------------------------------
# Fit check: a stand-in solid for every purchased part, placed where it is assembled. The script stops if
# one cuts into a printed part or sits closer than the clearance asked for.

def pod_parts(dx=0.0, dy=0.0):
    L, W = POD_OUT
    hl, hw = VALVE_L * VALVE_TOL / 2, VALVE_W * VALVE_TOL / 2
    zp = FLOOR + PORT_Z
    out = 16.0                                               # airline drawn 16 mm past each end wall
    tube = L / 2 - hl - ADAPT_OUT + out                      # from there to the barb tip, through the notch
    p = {"air valve (+5%)": (span((L / 2 - hl, L / 2 + hl), (W / 2 - hw, W / 2 + hw),
                                  (FLOOR + 0.02, FLOOR + VALVE_H * VALVE_TOL)), 3.0, "#e07a5f"),
         "barb adapter, inlet": (rod(ADAPT_HEX / 2, ADAPT_OUT, "x", (L / 2 - hl - ADAPT_OUT / 2, W / 2, zp)), 2.0, "#f2cc8f"),
         "barb adapter, outlet": (rod(ADAPT_HEX / 2, ADAPT_OUT, "x", (L / 2 + hl + ADAPT_OUT / 2, W / 2, zp)), 2.0, "#f2cc8f"),
         "airline, inlet": (rod(AIR_OD / 2, tube, "x", (-out + tube / 2, W / 2, zp)), None, "#d9a441"),
         "airline, outlet": (rod(AIR_OD / 2, tube, "x", (L + out - tube / 2, W / 2, zp)), None, "#d9a441"),
         "PG7 nut, pod": (rod(GLAND_NUT / 2, 6.0, "y", (L - POD_GLAND_X, W - WALL - 3.05, POD_GLAND_Z)), None, "#9aa5b1")}
    for m, _, _ in p.values():
        m.apply_translation((dx, dy, 0))
    return p


def tray_parts():
    ix, iy, r = X0 + WALL, WALL, CUP_OD / 2
    rv = sum(REAR_BAY) / 2
    zc = FLOOR + 0.02 + CIRC[2] / 2
    p1 = ix + COMP_X - 2.0                                   # pump: motor end 2 mm from the right wall, barbs toward the
    p0 = p1 - CIRC[0]                                        # bottle, so both hoses leave behind the cup

    def hose(x0, x1, v, z):                                  # straight hose from a part's end out through its slot
        return rod(HOSE_OD / 2, x1 - x0, "x", ((x0 + x1) / 2, iy + v, z))
    return {
        # Either barb can be the intake, so a straight hose is tried from each one out through the left rear slot.
        "hose, lower barb": (hose(X0 - 10, p0, rv, zc - BARB_GAP / 2), None, "#6fa8dc"),
        "hose, upper barb": (hose(X0 - 10, p0, rv, zc + BARB_GAP / 2), None, "#6fa8dc"),
        "peroxide bottle": (cyl(BOTTLE_D / 2, BOTTLE_H, r, r, FLOOR + 0.02), 0.5, "#b08968"),
        "dosing pump motor": (rod(MOTOR_D / 2, MOTOR_LEN, "y", (XM, WALL + 1.0 + MOTOR_LEN / 2, ZM)), 1.0, "#81b29a"),
        "circulation pump": (span((p0, p1), (iy + rv - CIRC[1] / 2, iy + rv + CIRC[1] / 2),
                                  (FLOOR + 0.02, FLOOR + 0.02 + CIRC[2])), 1.5, "#3d85c6"),
        "PG7 nut, tray": (rod(GLAND_NUT / 2, 6.0, "x", (X0 + TRAY_OUT[0] - WALL - 3.05, iy + TRAY_GLAND[0], TRAY_GLAND[1])), None, "#9aa5b1"),
    }


def fitted_lid(L, W, dx=0.0, dy=0.0, vents=0):
    m = lid(L, W, vents)
    m.apply_transform(ROT(np.pi, (1, 0, 0)))
    m.apply_translation((dx, W + dy, CASE_H + LID_T))
    return m


def overlap(a, b):
    v = trimesh.boolean.intersection([a, b], engine="manifold")
    with np.errstate(all="ignore"):
        return 0.0 if v.is_empty or len(v.faces) == 0 else abs(float(v.volume))


def level(m, z0, z1):
    """The slice of m between two heights (a boolean, so it needs no shapely)."""
    lo, hi = m.bounds
    return trimesh.boolean.intersection(
        [m, span((lo[0] - 1, hi[0] + 1), (lo[1] - 1, hi[1] + 1), (z0, z1))], engine="manifold")


def gap(solid, part, n=1000):
    """Smallest distance from the part's surface to the solid's surface (corners + samples: good to ~0.5 mm)."""
    pts = np.vstack([part.vertices, trimesh.sample.sample_surface(part, n, seed=1)[0]])
    return float(trimesh.proximity.closest_point(solid, pts)[1].min())


def check_fit(case, lids, parts, label):
    """parts: name -> (stand-in, clearance needed or None if it touches a wall on purpose, colour)."""
    walls = level(case, FLOOR + 0.5, CASE_H + 10)                   # parts stand on the floor: measure to walls
    rows = []
    for name, (m, need, _) in parts.items():
        assert overlap(case, m) < 1.0, f"{label}: {name} cuts into the case"
        for l in lids:
            assert overlap(l, m) < 1e-3, f"{label}: {name} hits a lid"
        if need is None:
            continue
        body = m
        if name == "peroxide bottle":                               # only the part inside the cup
            body = level(m, 0, CASE_H - 1)
        g = min([gap(walls, body)] + [gap(l, m) for l in lids])
        rows.append((name, m.extents.round(1), g, need))
        assert g >= need, f"{label}: {name} has {g:.1f} mm clearance, needs {need}"
    names = list(parts)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            assert overlap(parts[a][0], parts[b][0]) < 1e-3, f"{label}: {a} and {b} overlap"
    for l in lids:
        assert overlap(case, l) < 1e-3, f"{label}: lid does not drop on"
    print(f"  {label}: fit OK")
    for name, ex, g, need in rows:
        print(f"    {name:<22} stand-in {str(ex):<20} nearest wall or lid {g:4.1f} mm (needs {need})")
    return rows


def draw(ax, mesh, color, title, elev, azim):
    # small triangles only: matplotlib sorts whole faces by depth, and big ones come out in the wrong order
    v, f = trimesh.remesh.subdivide_to_size(mesh.vertices, mesh.faces, max_edge=max(mesh.extents) / 16)
    mesh = trimesh.Trimesh(v, f, process=False)
    light = np.array([0.4, -0.5, 0.8]) / np.linalg.norm([0.4, -0.5, 0.8])
    base = np.array(matplotlib.colors.to_rgb(color))
    shade = 0.45 + 0.55 * np.clip(mesh.face_normals @ light, 0, 1)
    ax.add_collection3d(Poly3DCollection(mesh.vertices[mesh.faces], facecolors=base * shade[:, None],
                                         edgecolor="none"))
    lo, hi = mesh.bounds
    span_ = (hi - lo).max() / 2
    mid = (hi + lo) / 2
    for setlim, c in zip((ax.set_xlim, ax.set_ylim, ax.set_zlim), mid):
        setlim(c - span_, c + span_)
    ax.view_init(elev=elev, azim=azim)
    ax.set_title(title, fontsize=10)
    ax.set_axis_off()


def outline(ax, mesh, origin, normal, i, j):
    sec = mesh.section(plane_origin=origin, plane_normal=normal)
    for seg in (sec.discrete if sec is not None else []):
        ax.plot(seg[:, i], seg[:, j], color="#30363b", lw=1.1)


def shade_parts(ax, parts, i, j, skip=()):
    for name, (m, _, color) in parts.items():
        if name in skip:
            continue
        lo, hi = m.bounds
        if name == "peroxide bottle" and (i, j) == (0, 1):
            ax.add_patch(plt.Circle(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2), BOTTLE_D / 2, color=color, alpha=0.55))
        else:
            ax.add_patch(plt.Rectangle((lo[i], lo[j]), hi[i] - lo[i], hi[j] - lo[j], color=color, alpha=0.55))
        if not name.startswith(("hose", "airline")):         # tubes are drawn but not labelled
            ax.annotate(name, ((lo[i] + hi[i]) / 2, (lo[j] + hi[j]) / 2), ha="center", va="center", fontsize=7)


def layout(parts, pod, tray):
    fig, axs = plt.subplots(2, 2, figsize=(17, 12.5), gridspec_kw=dict(width_ratios=(1, 1.25)))
    L, W = POD_OUT
    ax = axs[0, 0]                                           # pod from above
    outline(ax, parts["case_air"], (0, 0, FLOOR + PORT_Z), (0, 0, 1), 0, 1)
    shade_parts(ax, pod, 0, 1)
    ax.set_title(f"case_air from above, cut at the ports: outside {L:.1f} x {W:.1f} ({L + 28:.1f} with ears), inside {POD_L:.0f} x {POD_W:.0f}", fontsize=10)
    ax = axs[1, 0]                                           # pod side cut
    outline(ax, parts["case_air"], (0, W / 2, 0), (0, 1, 0), 0, 2)
    lo, hi = fitted_lid(L, W).bounds
    ax.add_patch(plt.Rectangle((lo[0], CASE_H), hi[0] - lo[0], LID_T, color="#5c656d", alpha=0.8))
    shade_parts(ax, pod, 0, 2)
    ax.annotate("lid_air", (L / 2, CASE_H + 4.5), ha="center", fontsize=7)
    ax.set_title(f"case_air side cut: {CASE_H:.0f} high + {LID_T:g} lid; valve on the floor, airline out through open-top notches", fontsize=10)
    ax = axs[0, 1]                                           # combo from above
    cut = HOSE_SLOT[0] + 6.0
    outline(ax, parts["case_combo"], (0, 0, cut), (0, 0, 1), 0, 1)
    allp = dict(tray, **pod_parts(X0, TRAY_OUT[1] + 0.4))
    shade_parts(ax, allp, 0, 1)
    ax.add_patch(plt.Rectangle((XM - 30, -2), 60, 2, color="#81b29a"))
    ax.add_patch(plt.Rectangle((XM - HEAD_D / 2, -2 - HEAD_LEN), HEAD_D, HEAD_LEN, color="#81b29a", alpha=0.55))
    ax.annotate("pump head\n(outside)", (XM, -2 - HEAD_LEN / 2), ha="center", va="center", fontsize=7)
    ex = parts["case_combo"].extents
    ax.set_title(f"case_combo from above, cut {cut:.0f} mm up: {ex[0]:.1f} x {ex[1]:.1f}. case_peroxide is the front {TRAY_OUT[1]:.1f} mm of it", fontsize=10)
    ax = axs[1, 1]                                           # holder on a tank wall (the tank is a sketch)
    h = parts["holder_combo"]
    sec = h.section(plane_origin=(0, 0, HOLD_W / 2), plane_normal=(0, 0, 1))
    for seg in sec.discrete:
        ax.fill(seg[:, 0] - RIM_SLOT - HOLD_T, HOLD_T - seg[:, 1], color="#30363b", lw=0)
    depth, slope = TANK_DEPTH, 17.0                          # Sterilite 12 qt inside height; the wall slope is a guess
    ax.plot([0, slope, 250], [0, -depth, -depth], color="#7d8790", lw=3)
    ax.plot([-RIM_SLOT + 2, 0], [0, 0], color="#7d8790", lw=3)
    ax.plot([-RIM_SLOT + 2, -RIM_SLOT + 2], [0, -RIM_LIP], color="#7d8790", lw=3)
    ax.add_patch(plt.Rectangle((8, -depth), 242, WATER_DEPTH, color="#a9d6e5", alpha=0.5))
    for x, w, c, z in ((KEY_X, AIR_OD, "#e07a5f", -depth + 55), (OUTLET_X, HOSE_OD, "#3d85c6", -90),
                       (INTAKE_X, HOSE_OD, "#3d85c6", -90)):
        ax.add_patch(plt.Rectangle((x - w / 2, z), w, -ARM_DROP - z + 12, color=c, alpha=0.7))
    ax.add_patch(plt.Rectangle((KEY_X - 12.5, -depth), 25, 50, color="#9aa5b1"))
    ax.add_patch(plt.Rectangle((INTAKE_X - 8, -90 - 20), 16, 32, color="#30363b"))
    for txt, xy in (("air stone 25 x 50", (KEY_X, -depth + 25)), ("intake hose\n+ intake_screen", (INTAKE_X, -62)),
                    ("airline", (KEY_X - 4, -ARM_DROP + 18)), ("outlet hose", (OUTLET_X + 6, -ARM_DROP + 18)),
                    ("6 L of water, about 70 mm", (215, -depth + 60)),
                    ("tank rim\n(measure it)", (-RIM_SLOT / 2, 14))):
        ax.annotate(txt, xy, ha="center", va="center", fontsize=7.5)
    ax.set_title(f"holder_combo on the tank rim: arm {ARM_DROP:.0f} mm below the rim, tubes {INTAKE_X:.0f}, {KEY_X:.0f} and {OUTLET_X:.0f} mm in (tank is a sketch)", fontsize=10)
    for ax in axs.flat:
        ax.set_aspect("equal")
        ax.set_xlabel("mm")
        ax.autoscale_view()
        ax.margins(0.05)
    fig.suptitle("Treatment housings v1: purchased parts drawn at the sizes the script assumes (to scale)",
                 fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "layout.png"), dpi=120, facecolor="white")


def main():
    parts = build()
    for name, m in parts.items():
        assert m.is_watertight, f"{name} mesh not watertight"
        assert len(m.split(only_watertight=False)) == 1, f"{name} is more than one body"
        ex = m.extents
        assert max(ex[0], ex[1]) <= BED_XY - MARGIN and ex[2] <= BED_Z - MARGIN, f"{name} does not fit the bed"
        print(f"{name:<16} {ex.round(1)} mm, volume {m.volume / 1000:6.1f} cm3, about {m.volume / 1000 * 1.27:4.0f} g PETG if solid")

    pod, tray = pod_parts(), tray_parts()
    yb = TRAY_OUT[1] + 0.4
    v = POD_LID_VENTS
    check_fit(parts["case_air"], [fitted_lid(*POD_OUT, vents=v)], pod, "case_air")
    check_fit(parts["case_peroxide"], [fitted_lid(*TRAY_OUT, dx=X0)], tray, "case_peroxide")
    check_fit(parts["case_combo"], [fitted_lid(*TRAY_OUT, dx=X0), fitted_lid(*POD_OUT, dx=X0, dy=yb, vents=v)],
              dict(tray, **pod_parts(X0, yb)), "case_combo")
    # Rules the stand-ins cannot see
    tip = POD_L - VALVE_L * VALVE_TOL - 2 * ADAPT_OUT
    assert tip >= 4.0, "barb tips too close to the pod's end walls"
    assert XM - 30 >= CUP_OD / 2 and XM + 30 <= X0 + TRAY_OUT[0], "dosing pump ears hang off the flat front wall"
    assert ZM - HEAD_D / 2 >= 20, "dosing pump head too close to the bench for its tubes to bend"
    dry = TANK_DEPTH - ARM_DROP - ARM_T - WATER_DEPTH
    assert dry >= 10, "holder arm is in the water or too close to it"
    assert abs(KEY_X - TANK_HALF) <= 15, "airline clip is not near the middle of the tank"
    assert RIM_LIP / 2 + PILOT_R + 2 <= 22 and RIM_LIP / 2 - PILOT_R >= 2, "holder set screw is off the outer leg"
    assert HOSE_OD + 1.0 <= HOSE_SLOT_W, "the water hose is too thick for the slots in the tray walls"
    assert OUTLET_X - KEY_X >= 12.5 + HOSE_OD / 2 + 2.0, "the outlet hose would rest on the air stone under the airline"
    assert INTAKE_X - HOSE_OD / 2 >= MAST_X + HOLD_T + 25.0 + 1.0, "the intake clip runs into the holder's gusset"
    assert OUTLET_X <= 2 * TANK_HALF - 60.0, "the outlet hose is too close to the far wall of the tank"
    zc = FLOOR + 0.02 + CIRC[2] / 2
    assert HOSE_SLOT[0] <= zc - BARB_GAP / 2 and zc + BARB_GAP / 2 <= HOSE_SLOT[1], "the pump's barbs are not level with the hose slot"
    assert BARB_GAP >= HOSE_OD + 1.0, "the pump's two hoses would press on each other"
    print(f"  pod: {tip / 2:.1f} mm between each barb tip and its end wall; motor hole {MOTOR_D + 1.2:.1f} for a {MOTOR_D} motor")
    print(f"  holder: arm {dry:.1f} mm above {WATER_DEPTH:.0f} mm of water; airline {KEY_X:.0f} mm in, tank middle about {TANK_HALF:.0f}")

    for name, m in parts.items():                            # export only after every check has passed
        m.export(os.path.join(HERE, f"{name}.stl"))
    fig = plt.figure(figsize=(16, 9.5))
    views = (("case_air", "#7d8790", "case_air (valve pod)", 35, -60),
             ("case_peroxide", "#7d8790", "case_peroxide (bottle cup + dosing tray)", 40, -70),
             ("case_combo", "#7d8790", "case_combo (both in one)", 45, -70),
             ("lid_peroxide", "#5c656d", "lid_peroxide as printed (lip up)", 35, -60),
             ("holder_combo", "#5c656d", "holder_combo as printed (on its side)", 40, -60),
             ("intake_screen", "#5c656d", "intake_screen", 25, -60))
    for k, (name, color, title, elev, azim) in enumerate(views):
        draw(fig.add_subplot(2, 3, k + 1, projection="3d"), parts[name], color, title, elev, azim)
    fig.suptitle("Treatment housings v1 (air only, peroxide only, air + peroxide) and the tank holder",
                 fontsize=12, fontweight="bold")
    fig.tight_layout()
    fig.savefig(os.path.join(HERE, "preview.png"), dpi=120, facecolor="white")
    layout(parts, pod, tray)
    print("wrote " + ", ".join(f"{n}.stl" for n in parts) + ", preview.png, layout.png")


if __name__ == "__main__":
    main()
