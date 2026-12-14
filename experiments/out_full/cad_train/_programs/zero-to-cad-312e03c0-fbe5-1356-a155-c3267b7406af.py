import sand3d as s3d

HEAD_LENGTH = 30.0
SHAFT_WIDTH = 12.0
KEY_THICKNESS = 8.0
KEY_DEPTH = 6.0
SLOT_DEPTH = 4.0
SLOT_WIDTH = 5.0
SLOT_OFFSET = 2.0
HOLE_DIAMETER = 4.0
COUNTERSINK_DIAMETER = 7.0
COUNTERSINK_ANGLE = 82.0
CHAMFER_SIZE = 0.8

key = s3d.extrude("Key", s3d.rect(SHAFT_WIDTH, KEY_THICKNESS), KEY_DEPTH)
s3d.chamfer(key, CHAMFER_SIZE)
slot = s3d.extrude("Dovetail slot", s3d.poly([
    (-SLOT_DEPTH / 2, -SLOT_WIDTH / 2),
    (SLOT_DEPTH / 2, -SLOT_WIDTH / 4),
    (SLOT_DEPTH / 2, SLOT_WIDTH / 4),
    (-SLOT_DEPTH / 2, SLOT_WIDTH / 2),
]), KEY_DEPTH + 0.3)
slot = s3d.at(slot, z=-0.1)
s3d.cut(key, slot)
s3d.hole(key, HOLE_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE))