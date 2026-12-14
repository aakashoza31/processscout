import sand3d as s3d

OVERALL_LENGTH = 80
ARM_WIDTH = 30
THICKNESS = 10
RIB_WIDTH = 15
RIB_HEIGHT = 8
CHAMFER_DIST = 1.5
HOLE_DIA = 4
HOLE_SPACING = 12
HOLE_ROWS = 3
HOLE_COLS = 2

arm_extent = OVERALL_LENGTH / 2 - ARM_WIDTH / 2
base = s3d.box("Base", ARM_WIDTH, OVERALL_LENGTH, THICKNESS)
cross_arm = s3d.box("CrossArm", OVERALL_LENGTH, ARM_WIDTH, THICKNESS)
s3d.join(base, cross_arm)
rib = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), z=THICKNESS)
s3d.join(base, rib)
s3d.chamfer(base, CHAMFER_DIST)
hole_frames = list(s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(x=arm_extent)) + list(s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(x=-arm_extent)) + list(s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(y=arm_extent)) + list(s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(y=-arm_extent))
s3d.hole(base, HOLE_DIA, on=hole_frames)