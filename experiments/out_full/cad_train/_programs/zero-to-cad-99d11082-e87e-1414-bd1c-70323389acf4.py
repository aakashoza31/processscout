import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
RIB_WIDTH = 5.0
RIB_THICKNESS = 3.0
KEYWAY_LENGTH = 30.0
KEYWAY_WIDTH = 6.0
KEYWAY_DEPTH = 4.0
HOLE_DIAMETER = 4.0
HOLE_SPACING = 20.0
NUM_HOLES = 4
CHAMFER_DIST = 0.5

part = s3d.box("Part", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
s3d.pocket(part, s3d.rect(KEYWAY_LENGTH, KEYWAY_WIDTH), depth=KEYWAY_DEPTH)
hole_frames = s3d.grid(NUM_HOLES, 1, HOLE_SPACING, on=s3d.Frame((0, 0, ARM_THICKNESS / 2), normal=(0, 1, 0), up=(0, 0, 1)))
s3d.hole(part, HOLE_DIAMETER, on=hole_frames)
s3d.chamfer(part, CHAMFER_DIST, edges="side")