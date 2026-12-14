import sand3d as s3d

OVERALL_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 8.0
WALL_THICKNESS = 1.5
HOLE_DIAMETER = 10.0
BLIND_HOLE_DEPTH = ARM_THICKNESS - WALL_THICKNESS - 2.0
MOUNT_HOLE_DIAMETER = 5.0
CHAMFER_SIZE = 0.8
SLOT_WIDTH = 4.0
SLOT_LENGTH = ARM_WIDTH - 2 * WALL_THICKNESS
SLOT_DEPTH = WALL_THICKNESS + 0.5
MOUNT_OFFSET = OVERALL_LENGTH / 2 - ARM_WIDTH / 2 - 5.0

outer = s3d.extrude("Cross shell", s3d.rect(ARM_WIDTH, OVERALL_LENGTH), ARM_THICKNESS)
arm = s3d.extrude("Cross arm", s3d.rect(OVERALL_LENGTH, ARM_WIDTH), ARM_THICKNESS)
s3d.join(outer, arm)
s3d.chamfer(outer, CHAMFER_SIZE, edges="side")
inner_width = ARM_WIDTH - 2 * WALL_THICKNESS
inner_length = OVERALL_LENGTH - 2 * WALL_THICKNESS
cavity_height = ARM_THICKNESS - 2 * WALL_THICKNESS
cavity = s3d.extrude("Shell cavity", s3d.rect(inner_width, inner_length), cavity_height)
cavity_arm = s3d.extrude("Cavity arm", s3d.rect(inner_length, inner_width), cavity_height)
s3d.join(cavity, cavity_arm)
s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(outer, cavity)
s3d.hole(outer, HOLE_DIAMETER, depth=BLIND_HOLE_DEPTH, on=s3d.Frame((0, 0, ARM_THICKNESS)))
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * MOUNT_OFFSET, 0))
s3d.hole(outer, MOUNT_HOLE_DIAMETER, on=s3d.grid(1, 2, 0, 2 * MOUNT_OFFSET))
slots = s3d.extrude("Slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), SLOT_DEPTH)
s3d.cut(outer, s3d.at(slots, on=s3d.grid(2, 1, OVERALL_LENGTH / 2, 0), z=ARM_THICKNESS - SLOT_DEPTH))
slots_cross = s3d.extrude("Cross slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), SLOT_DEPTH)
s3d.cut(outer, s3d.at(slots_cross, on=s3d.grid(1, 2, 0, OVERALL_LENGTH / 2), z=ARM_THICKNESS - SLOT_DEPTH))