import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
BOSS_DIAMETER = 15.0
BOSS_HEIGHT = 10.0
HOLE_DIAMETER = 6.0
HOLE_ROWS = 2
HOLE_COLS = 4
HOLE_MARGIN_X = 10.0
HOLE_MARGIN_Y = 8.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 2.0
RIB_SPACING = 12.0
CHAMFER_SIZE = 0.8

base = s3d.extrude("Arm", s3d.slot(ARM_LENGTH + ARM_WIDTH / 2, ARM_WIDTH), ARM_THICKNESS)
s3d.hole(base, HOLE_DIAMETER, on=s3d.grid(HOLE_COLS, HOLE_ROWS, (ARM_LENGTH - 2 * HOLE_MARGIN_X) / (HOLE_COLS - 1), ARM_WIDTH - 2 * HOLE_MARGIN_Y))
num_ribs = int((ARM_LENGTH - RIB_SPACING) / RIB_SPACING) + 1
rib_frames = s3d.grid(num_ribs, 2, RIB_SPACING, ARM_WIDTH - RIB_WIDTH).move(x=-RIB_SPACING / 3)
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_WIDTH, RIB_HEIGHT), on=rib_frames, z=ARM_THICKNESS)
s3d.join(base, ribs)
s3d.chamfer(base, CHAMFER_SIZE, edges="side", angle=89.0)