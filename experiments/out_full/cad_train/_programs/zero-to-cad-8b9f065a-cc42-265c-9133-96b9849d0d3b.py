import sand3d as s3d

BASE_LENGTH = 80.0
BASE_WIDTH = 30.0
BASE_THICKNESS = 8.0
JAW_LENGTH = 60.0
JAW_HEIGHT = 30.0
JAW_DEPTH = 20.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
SLOT_CLEARANCE = 2.0
CHAMFER_SIZE = 2.0
HOLE_DIAMETER = 5.0
HOLE_SPACING = 30.0

base = s3d.at(s3d.box("base", BASE_LENGTH, BASE_WIDTH, BASE_THICKNESS), y=-BASE_WIDTH / 3, z=(JAW_HEIGHT - BASE_THICKNESS) / 2)
jaw = s3d.at(s3d.box("jaw", JAW_LENGTH, JAW_DEPTH, JAW_HEIGHT), y=JAW_DEPTH * 3 / 4)
s3d.join(base, jaw)
slot_depth = JAW_DEPTH - SLOT_CLEARANCE
slot = s3d.at(s3d.box("slot", SLOT_LENGTH, slot_depth, SLOT_WIDTH), y=BASE_WIDTH / 2 + JAW_DEPTH / 2 - SLOT_CLEARANCE / 2, z=(JAW_HEIGHT - SLOT_WIDTH) / 2)
s3d.cut(base, slot)
s3d.chamfer(base, CHAMFER_SIZE, edges="top")
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(2, 1, HOLE_SPACING).move(y=JAW_DEPTH * 3 / 4))