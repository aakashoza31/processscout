import sand3d as s3d

OUTER_RADIUS = 40.0
INNER_RADIUS = 20.0
THICKNESS = 10.0
RIDGE_WIDTH = 5.0
RIDGE_HEIGHT = 2.0
PILOT_HOLE_DIAMETER = 2.0
PILOT_HOLE_COUNT = 6
PILOT_HOLE_RADIUS = INNER_RADIUS + 5.0
FILLET_DIM = 0.5

RIDGE_OVERLAP = FILLET_DIM / 10.0
RIDGE_INNER_RADIUS = OUTER_RADIUS - RIDGE_OVERLAP

base = s3d.tube("base", OUTER_RADIUS * 2, INNER_RADIUS * 2, THICKNESS)
s3d.hole(base, PILOT_HOLE_DIAMETER, on=s3d.ring(PILOT_HOLE_COUNT, PILOT_HOLE_RADIUS))
ridge_outer = s3d.cylinder("ridge", (OUTER_RADIUS + RIDGE_WIDTH) * 2, RIDGE_HEIGHT)
ridge_inner = s3d.cylinder("ridge_inner", RIDGE_INNER_RADIUS * 2, RIDGE_HEIGHT)
ridge = s3d.cut(ridge_outer, ridge_inner)
ridge = s3d.at(ridge, z=THICKNESS - RIDGE_OVERLAP)
s3d.join(base, ridge)
s3d.fillet(base, FILLET_DIM, edges="all")