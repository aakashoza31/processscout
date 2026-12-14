import sand3d as s3d
import math
OVERALL_WIDTH = 80.0
OVERALL_THICKNESS = 10.0
STEP_WIDTH = 50.0
STEP_HEIGHT = 6.0
CAVITY_WIDTH = 30.0
CAVITY_DEPTH = 4.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET_FACTOR = 0.25
CHAMFER_ANGLE_DEG = 30.0
FILLET_RADIUS = 1.0
RIB_THICKNESS = 3.0
RIB_WIDTH = 10.0
RIB_LENGTH = OVERALL_WIDTH - 20.0
HOLE_OFFSET = STEP_WIDTH * HOLE_OFFSET_FACTOR
CHAMFER_LENGTH = STEP_HEIGHT * math.tan(math.radians(CHAMFER_ANGLE_DEG))
base = s3d.extrude("base", s3d.rect(OVERALL_WIDTH, OVERALL_WIDTH, r=FILLET_RADIUS), OVERALL_THICKNESS)
step = s3d.extrude("step", s3d.rect(STEP_WIDTH, STEP_WIDTH, chamfer=CHAMFER_LENGTH), STEP_HEIGHT, on=base.face("top"))
s3d.join(base, step)
rib_y_offset = RIB_LENGTH / 2 + RIB_WIDTH / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_LENGTH, RIB_THICKNESS), on=[s3d.Frame((0, rib_y_offset, 0)), s3d.Frame((0, -rib_y_offset, 0))], z=-RIB_THICKNESS)
s3d.join(base, ribs)
s3d.pocket(base, s3d.rect(CAVITY_WIDTH, CAVITY_WIDTH), depth=CAVITY_DEPTH, on=base.face("top"))
hole_frames = s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET)
s3d.hole(base, HOLE_DIAMETER, on=[s3d.Frame((0, 0, 0)), *hole_frames])