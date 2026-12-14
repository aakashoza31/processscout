import sand3d as s3d
LUG_LENGTH = 80.0
LUG_WIDTH = 40.0
LUG_THICKNESS = 12.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 50.0
HOLE_DIA = 8.0
HOLE_PITCH = 30.0
FILLET_RADIUS = 3.0
CHAMFER_DIST = 1.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 8.0
RIB_HEIGHT = 20.0
RIB_SPACING = 12.0
base = s3d.at(s3d.box("result", LUG_LENGTH, LUG_WIDTH, LUG_THICKNESS), z=RIB_THICKNESS)
slot = s3d.box("slot", SLOT_LENGTH, SLOT_WIDTH, LUG_THICKNESS + RIB_THICKNESS + CHAMFER_DIST)
slot = s3d.at(slot, x=-LUG_LENGTH / 2 + 10 + SLOT_LENGTH / 2)
s3d.cut(base, slot)
s3d.fillet(base, FILLET_RADIUS, edges="top")
s3d.hole(base, HOLE_DIA, on=s3d.grid(1, 2, 0, HOLE_PITCH).move(x=LUG_LENGTH / 2 - 10))
ribs = s3d.at(s3d.box("rib", RIB_HEIGHT, RIB_WIDTH, RIB_THICKNESS), on=s3d.grid(4, 1, RIB_SPACING))
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_DIST, edges="bottom")