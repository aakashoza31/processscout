import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_HEIGHT = 30.0
WALL_THICKNESS = 3.0
GROOVE_WIDTH = 12.0
GROOVE_DEPTH = 2.0
HOLE_DIAMETER = 2.5
HOLE_OFFSET = 15.0
CHAMFER_DISTANCE = 0.8
SLOT_WIDTH = 2.0
SLOT_DEPTH = 2.5
SLOT_SPACING = 12.0
NUM_SLOTS = 5

OUTER_WIDTH = ARM_WIDTH + 2 * WALL_THICKNESS
OUTER_HEIGHT = ARM_HEIGHT + 2 * WALL_THICKNESS
OUTER_LENGTH = ARM_LENGTH + 2 * WALL_THICKNESS

result = s3d.box("Arm shell", OUTER_WIDTH, OUTER_HEIGHT, OUTER_LENGTH)
s3d.fillet(result, WALL_THICKNESS, edges="all")
cavity = s3d.box("Cavity", ARM_WIDTH, ARM_HEIGHT, ARM_LENGTH)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(result, cavity)
groove = s3d.box("Groove cutter", GROOVE_WIDTH, WALL_THICKNESS * 2, GROOVE_DEPTH)
s3d.at(groove, y=ARM_HEIGHT / 2 + WALL_THICKNESS - WALL_THICKNESS, z=OUTER_LENGTH / 2 - GROOVE_DEPTH / 2)
s3d.cut(result, groove)
slots = s3d.box("Slot cutter", SLOT_WIDTH, SLOT_DEPTH, WALL_THICKNESS * 2)
slot_frames = s3d.grid(NUM_SLOTS, 1, SLOT_SPACING).move(x=-ARM_LENGTH / 2 + 10, z=OUTER_LENGTH - WALL_THICKNESS)
s3d.cut(result, s3d.at(slots, on=slot_frames))
s3d.chamfer(result, CHAMFER_DISTANCE, edges="all")