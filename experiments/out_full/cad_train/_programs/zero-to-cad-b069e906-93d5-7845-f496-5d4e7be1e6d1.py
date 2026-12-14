import sand3d as s3d

OVERALL_WIDTH = 80.0
OVERALL_HEIGHT = 60.0
CAP_THICKNESS = 10.0
SLOT_WIDTH = 10.0
SLOT_LENGTH = 40.0
CHAMFER_SIZE = 0.5

part = s3d.box("part", OVERALL_WIDTH, OVERALL_HEIGHT, CAP_THICKNESS)
slot = s3d.box("slot_cutter", SLOT_LENGTH, SLOT_WIDTH, CAP_THICKNESS + 2 * CHAMFER_SIZE)
slot = s3d.at(slot, z=-CHAMFER_SIZE)
s3d.cut(part, slot)
s3d.chamfer(part, CHAMFER_SIZE, angle=1.0)