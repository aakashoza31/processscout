import sand3d as s3d

OUTER_DIA = 50.0
WALL_THK = 5.0
CAP_LENGTH = 30.0
FLANGE_DIA = 70.0
FLANGE_THK = 4.0
CHAMFER_DIST = 1.0
HOLE_DIA = 4.0
HOLE_ROWS = 3
HOLE_COLS = 4
HOLE_SPACING = 8.0
HOLE_DEPTH = 3.0
BOSS_DIA = 12.0
BOSS_HEIGHT = 8.0
POCKET_WIDTH = 5.0
POCKET_LENGTH = 20.0
POCKET_DEPTH = 2.0
POCKET_ROWS = 2
POCKET_SPACING = 25.0

outer_radius = OUTER_DIA / 2
inner_radius = outer_radius - WALL_THK
flange_side_height = FLANGE_THK - CHAMFER_DIST
cutter_extra = WALL_THK
bottom_thk = WALL_THK

cap = s3d.cylinder("cap", OUTER_DIA, CAP_LENGTH)
inside = s3d.cylinder("inside", 2 * inner_radius, CAP_LENGTH - bottom_thk + cutter_extra)
inside = s3d.at(inside, z=bottom_thk)
s3d.cut(cap, inside)

flange = s3d.cylinder("flange", FLANGE_DIA, flange_side_height)
flange = s3d.at(flange, z=CAP_LENGTH)
flange_bevel = s3d.cone("flange_bevel", FLANGE_DIA, CHAMFER_DIST, d2=FLANGE_DIA - 2 * CHAMFER_DIST)
flange_bevel = s3d.at(flange_bevel, z=CAP_LENGTH + flange_side_height)
s3d.join(cap, flange, flange_bevel)

hole_frames = s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=bottom_thk - HOLE_DEPTH / 2)
s3d.hole(cap, HOLE_DIA, depth=HOLE_DEPTH, on=hole_frames)

boss_base_z = CAP_LENGTH + FLANGE_THK
boss = s3d.cylinder("boss", BOSS_DIA, BOSS_HEIGHT - CHAMFER_DIST)
boss = s3d.at(boss, z=boss_base_z)
boss_bevel = s3d.cone("boss_bevel", BOSS_DIA, CHAMFER_DIST, d2=BOSS_DIA - 2 * CHAMFER_DIST)
boss_bevel = s3d.at(boss_bevel, z=boss_base_z + BOSS_HEIGHT - CHAMFER_DIST)
s3d.join(cap, boss, boss_bevel)

pockets = s3d.extrude("pockets", s3d.rect(POCKET_WIDTH, POCKET_LENGTH), POCKET_DEPTH + cutter_extra)
pockets = s3d.at(pockets, z=(bottom_thk - POCKET_DEPTH - cutter_extra) / 2)
pocket_frames = s3d.grid(POCKET_ROWS, 1, POCKET_SPACING, 0)
s3d.cut(cap, s3d.at(pockets, on=pocket_frames))