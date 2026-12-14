import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_DEPTH = 80.0
PLATE_THICKNESS = 6.0
LUG_WIDTH = 30.0
LUG_DEPTH = 30.0
LUG_HEIGHT = 6.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 4.0
HOLE_DIAMETER = 6.5
HOLE_SPACING_X = 40.0
HOLE_SPACING_Y = 30.0
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.5
CUT_EXTRA = 0.2

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_DEPTH, PLATE_THICKNESS)
lug = s3d.extrude("Lug", s3d.rect(LUG_WIDTH, LUG_DEPTH, r=FILLET_RADIUS), LUG_HEIGHT)
lug = s3d.chamfer(lug, CHAMFER_SIZE, edges="top")
lug = s3d.at(lug, z=PLATE_THICKNESS)
s3d.join(plate, lug)
slots = s3d.extrude("Slot cutters", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), PLATE_THICKNESS + CUT_EXTRA)
slots = s3d.at(slots, x=-(PLATE_WIDTH / 2 - SLOT_WIDTH / 2), z=0)
slot2 = s3d.at(s3d.copy(slots), x=PLATE_WIDTH / 2 - SLOT_WIDTH / 2)
s3d.cut(plate, slots, slot2)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 2, HOLE_SPACING_X, HOLE_SPACING_Y))