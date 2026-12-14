import sand3d as s3d
import math

PLATE_LENGTH = 80.0
PLATE_WIDTH = 60.0
PLATE_THICKNESS = 6.0
CHAMFER_SIZE = 0.8
RIB_WIDTH = 10.0
RIB_HEIGHT = 3.0
RIB_OFFSET = 15.0
LATCH_WIDTH = 30.0
LATCH_DEPTH = 12.0
LATCH_RECESS_DEPTH = 4.0
LATCH_CENTER_X = -PLATE_LENGTH / 2 + LATCH_DEPTH / 2 + 5.0
LATCH_CIRCLE_DIA = 8.0
HOLE_DIAMETER = 5.0
CSK_DIAMETER = 9.0
CSK_ANGLE = 90.0
MARGIN = 8.0

base = s3d.box("base", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
rib = s3d.box("rib", PLATE_LENGTH, RIB_WIDTH, RIB_HEIGHT)
rib_a = s3d.at(s3d.copy(rib), y=-RIB_OFFSET, z=-RIB_HEIGHT)
rib_b = s3d.at(rib, y=RIB_OFFSET, z=-RIB_HEIGHT)
s3d.join(base, rib_a, rib_b)
s3d.pocket(base, s3d.rect(LATCH_WIDTH, LATCH_DEPTH), depth=LATCH_RECESS_DEPTH, on=base.face("top").move(x=LATCH_CENTER_X))
hole_frames = s3d.grid(2, 2, PLATE_LENGTH - 2 * MARGIN, PLATE_WIDTH - 2 * MARGIN).move(y=0) + [s3d.Frame()]
s3d.hole(base, HOLE_DIAMETER, on=hole_frames, csk=(CSK_DIAMETER, CSK_ANGLE))
s3d.chamfer(base, CHAMFER_SIZE, edges="side")