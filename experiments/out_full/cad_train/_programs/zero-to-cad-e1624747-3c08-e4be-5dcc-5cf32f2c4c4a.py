import sand3d as s3d

OUTER_SIDE = 70.0
THICKNESS = 8.0
CENTRAL_HOLE = 30.0
RIB_WIDTH = 20.0
RIB_DEPTH = 20.0
RIB_HEIGHT = 4.0
RIB_OFFSET_X = 70.0 / 2 - 20.0 / 2
RIB_OFFSET_Y = 70.0 / 2 - 20.0 / 2
SLOT_WIDTH = 15.0
SLOT_DEPTH = 5.0
CHAMFER = 2.0

base = s3d.box("Washer", OUTER_SIDE, OUTER_SIDE, THICKNESS)
s3d.hole(base, CENTRAL_HOLE)
slot = s3d.at(s3d.box("Slot", SLOT_WIDTH, SLOT_DEPTH, THICKNESS), y=-OUTER_SIDE / 2 + SLOT_DEPTH / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER, angle=45)