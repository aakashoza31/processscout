import sand3d as s3d

LENGTH_TOTAL = 100
ARM_WIDTH = 30
THICKNESS = 5
SLOT_WIDTH = 20
SLOT_LENGTH = 40
CHAMFER = 2
HOLE_DIAMETER = 8
HOLE_DEPTH = THICKNESS - 1
SMALL_HOLE_DIAMETER = 4
SMALL_HOLE_DEPTH = THICKNESS / 2

base = s3d.extrude("base", s3d.rect(LENGTH_TOTAL, ARM_WIDTH), THICKNESS)
other_arm = s3d.extrude("other_arm", s3d.rect(ARM_WIDTH, LENGTH_TOTAL), THICKNESS)
s3d.join(base, other_arm)
s3d.cut(base, s3d.extrude("slot", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), THICKNESS + 0.1))
s3d.chamfer(base, CHAMFER, edges="side")

half_span = LENGTH_TOTAL / 2 - ARM_WIDTH / 2
s3d.hole(base, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.ring(4, half_span))
step = (LENGTH_TOTAL - ARM_WIDTH) / 4
small_holes = s3d.ring(4, step) + s3d.ring(4, 2 * step) + s3d.ring(4, 3 * step)
s3d.hole(base, SMALL_HOLE_DIAMETER, depth=SMALL_HOLE_DEPTH, on=small_holes)