import sand3d as s3d

OUTER_RADIUS = 75.0
STEP_RADIUS = 57.5
BASE_DEPTH = 15.0
STEP_DEPTH = 25.0
CENTER_HOLE_RADIUS = 3.175
OFFSET_HOLE_RADIUS = 1.5875
OFFSET_HOLE_X = -40.0

base = s3d.cylinder("SteppedSolid", 2 * OUTER_RADIUS, BASE_DEPTH)
step = s3d.at(s3d.cylinder("UpperStep", 2 * STEP_RADIUS, STEP_DEPTH), z=BASE_DEPTH)
s3d.join(base, step)
s3d.hole(base, 2 * CENTER_HOLE_RADIUS)
s3d.hole(base, 2 * OFFSET_HOLE_RADIUS, on=(OFFSET_HOLE_X, 0))