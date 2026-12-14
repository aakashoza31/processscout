import sand3d as s3d

OUTER_DIAMETER = 80.0
INNER_DIAMETER = 40.0
COLLAR_HEIGHT = 20.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 5.0
SLOT_WIDTH = 5.0
SLOT_DEPTH = 4.0
SLOT_LENGTH = 15.0
CHAMFER_SIZE = 2.0

collar = s3d.tube("Collar", OUTER_DIAMETER, INNER_DIAMETER, COLLAR_HEIGHT)
groove_outer = s3d.cylinder("Groove outer", OUTER_DIAMETER, GROOVE_WIDTH)
groove_inner = s3d.cylinder("Groove inner", OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=(COLLAR_HEIGHT - GROOVE_WIDTH) / 2)
collar = s3d.cut(collar, groove)
slot = s3d.box("Set-screw slot", SLOT_DEPTH, SLOT_WIDTH, SLOT_LENGTH)
slot = s3d.at(slot, x=OUTER_DIAMETER / 2 - SLOT_DEPTH / 2, y=0, z=(COLLAR_HEIGHT - SLOT_LENGTH) / 2)
collar = s3d.cut(collar, slot)
s3d.chamfer(collar, CHAMFER_SIZE, edges="top")