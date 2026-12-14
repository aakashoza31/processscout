import sand3d as s3d

WIDTH = 70.0
DEPTH = 40.0
BASE_HEIGHT = 15.0
CLEARANCE_DIAMETER = 20.0
SLOT_WIDTH = 5.0
SLOT_LENGTH = 12.0
SLOT_DEPTH = 0.4 * DEPTH
CHAMFER_SIZE = 0.8
FILLET_RADIUS = 1.0

part = s3d.box("Part", WIDTH, DEPTH, BASE_HEIGHT)
s3d.hole(part, CLEARANCE_DIAMETER)
slot = s3d.box("Blind slot", SLOT_DEPTH, SLOT_LENGTH, SLOT_WIDTH)
slot = s3d.at(slot, x=WIDTH / 2 - SLOT_DEPTH / 2, y=0, z=BASE_HEIGHT / 2)
s3d.cut(part, slot)