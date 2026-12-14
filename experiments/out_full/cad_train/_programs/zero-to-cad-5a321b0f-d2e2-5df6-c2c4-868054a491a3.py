import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
WALL_THICKNESS = 2.0
SLOT_WIDTH = 4.0
SLOT_HEIGHT = ARM_THICKNESS - 2 * WALL_THICKNESS
SLOT_COUNT = 5
SLOT_SPACING = (ARM_LENGTH - 2 * WALL_THICKNESS) / (SLOT_COUNT + 1)
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 5.0
RIB_HEIGHT = 6.0
RIB_THICKNESS = 4.0
EDGE_CHAMFER = 0.8

body = s3d.box("LeverArm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.hole(body, HOLE_DIAMETER, on=[(-ARM_LENGTH / 2 + HOLE_OFFSET, 0), (ARM_LENGTH / 2 - HOLE_OFFSET, 0)])
slot_cutter = s3d.extrude("Slot cutter", s3d.slot(SLOT_HEIGHT, SLOT_WIDTH), ARM_THICKNESS + 2 * WALL_THICKNESS)
slot_cutter = s3d.at(slot_cutter, x=1, y=0, z=-WALL_THICKNESS)
s3d.cut(body, s3d.at(slot_cutter, on=s3d.grid(SLOT_COUNT, 1, SLOT_SPACING)))
s3d.chamfer(body, EDGE_CHAMFER, edges="top bottom")