import sand3d as s3d

BASE_WIDTH = 70.0
BASE_DEPTH = 30.0
BASE_THICKNESS = 6.0
LATCH_ARM_LENGTH = 25.0
LATCH_ARM_WIDTH = 12.0
LATCH_ARM_THICKNESS = 4.0
HINGE_RADIUS = 3.0
HINGE_CHAMFER = 0.5
HOLE_DIAMETER = 2.5
HOLE_CLEARANCE = 0.1

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
slot = s3d.at(s3d.extrude("Slot cutter", s3d.rect(LATCH_ARM_LENGTH, LATCH_ARM_WIDTH), BASE_THICKNESS + 0.1), x=-17.5, z=-0.05)
s3d.cut(base, slot)
latch = s3d.at(s3d.box("Latch", LATCH_ARM_LENGTH, LATCH_ARM_WIDTH, LATCH_ARM_THICKNESS), x=-5.0, z=1.0)
s3d.join(base, latch)
hinge = s3d.chamfer(s3d.cylinder("Hinge", 2 * HINGE_RADIUS, BASE_DEPTH), HINGE_CHAMFER, edges="top bottom")
hinge = s3d.at(hinge, rx=90, x=-30.0, z=3.0)
s3d.join(base, hinge)
s3d.hole(base, HOLE_DIAMETER + HOLE_CLEARANCE, on=s3d.grid(3, 1, 20.0))