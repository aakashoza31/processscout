import sand3d as s3d

FLANGE_RADIUS = 4
FLANGE_THICKNESS = 1
LUG_RADIUS = 3
LUG_HEIGHT = 10
LUG_FILLET_RADIUS = 3
SLOT_WIDTH = 2
SLOT_CUT_DEPTH = 10
HOLE_RADIUS = 1
HOLE_DEPTH = 12

flange = s3d.cylinder("flange", 2 * FLANGE_RADIUS, FLANGE_THICKNESS)
lug = s3d.at(s3d.cylinder("lug", 2 * LUG_RADIUS, LUG_HEIGHT), z=FLANGE_THICKNESS)
s3d.fillet(lug, LUG_FILLET_RADIUS, edges="top")
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_CUT_DEPTH, 10), on=s3d.grid(3, 1, 3), z=3)
s3d.cut(lug, slots)
s3d.hole(lug, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, 8), normal=(1, 0, 0)))