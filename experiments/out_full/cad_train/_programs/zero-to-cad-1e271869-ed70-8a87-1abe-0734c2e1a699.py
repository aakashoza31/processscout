import sand3d as s3d

OUTER_RADIUS_STEP1 = 30.0
OUTER_RADIUS_STEP2 = 20.0
CENTRAL_CLEARANCE_RADIUS = 8.0
STEP1_HEIGHT = 15.0
STEP2_HEIGHT = 20.0
TOTAL_HEIGHT = STEP1_HEIGHT + STEP2_HEIGHT
HOLE_DIA = 5.0
HOLE_COUNT = 4
HOLE_OFFSET = 12.0
CHAMFER_SIZE = 1.0
COUNTERBORE_DIA = 3.0
COUNTERBORE_DEPTH = 5.0
GROOVE_WIDTH = 2.0
GROOVE_START = STEP1_HEIGHT + 5.0
GROOVE_DEPTH = 5.0
SIDE_POCKET_WIDTH = 8.0
SIDE_POCKET_DEPTH = 10.0

base = s3d.cylinder("parametric_part", OUTER_RADIUS_STEP1 * 2, STEP1_HEIGHT)
upper = s3d.at(s3d.cylinder("upper_step", OUTER_RADIUS_STEP2 * 2, STEP2_HEIGHT), z=STEP1_HEIGHT)
s3d.join(base, upper)
s3d.chamfer(base, CHAMFER_SIZE, angle=30)
s3d.hole(base, CENTRAL_CLEARANCE_RADIUS * 2)
s3d.hole(base, HOLE_DIA, on=s3d.ring(HOLE_COUNT, CENTRAL_CLEARANCE_RADIUS + HOLE_OFFSET))
groove_outer = s3d.cylinder("groove_outer", OUTER_RADIUS_STEP2 * 2, GROOVE_DEPTH)
groove_inner = s3d.cylinder("groove_inner", (OUTER_RADIUS_STEP2 - GROOVE_WIDTH) * 2, GROOVE_DEPTH)
groove = s3d.cut(groove_outer, groove_inner)
groove = s3d.at(groove, z=GROOVE_START)
s3d.cut(base, groove)