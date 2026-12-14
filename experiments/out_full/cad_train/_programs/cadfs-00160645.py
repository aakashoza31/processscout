import sand3d as s3d

BODY_HALF_WIDTH = 11.43
BODY_LENGTH_HALF = 36.34
PLATE_THICKNESS = 3.81
RING_CENTER_Y = 23.64
RING_OUTER_RADIUS = 9.0
RING_HOLE_RADIUS = 6.35
GROOVE_HALF_WIDTH = 10.24
GROOVE_HEIGHT = 2.0 * 1.397
SIDE_RAIL_WIDTH = BODY_HALF_WIDTH - GROOVE_HALF_WIDTH
TRANSITION_X = 9.04
CUT_DEPTH = 25.4

thickness = 2 * PLATE_THICKNESS
outline = [(-BODY_HALF_WIDTH, -BODY_LENGTH_HALF), (BODY_HALF_WIDTH, -BODY_LENGTH_HALF), (BODY_HALF_WIDTH, 10.0), (TRANSITION_X, 14.0), (TRANSITION_X, 20.0), (BODY_HALF_WIDTH, 25.0), (BODY_HALF_WIDTH, BODY_LENGTH_HALF), (-BODY_HALF_WIDTH, BODY_LENGTH_HALF)]
body = s3d.extrude("body", s3d.poly(outline), thickness)
ring = s3d.at(s3d.cylinder("ring", 2 * RING_OUTER_RADIUS, thickness), y=RING_CENTER_Y)
s3d.join(body, ring)
s3d.hole(body, 2 * RING_HOLE_RADIUS, on=(0, RING_CENTER_Y))
groove = s3d.at(s3d.box("groove", 2 * GROOVE_HALF_WIDTH, CUT_DEPTH, GROOVE_HEIGHT), z=(thickness - GROOVE_HEIGHT) / 2)
s3d.cut(body, groove)
reliefs = s3d.at(s3d.cylinder("reliefs", 2 * SIDE_RAIL_WIDTH, thickness + 2), on=[s3d.Frame((-BODY_HALF_WIDTH, RING_CENTER_Y - RING_OUTER_RADIUS, -1)), s3d.Frame((BODY_HALF_WIDTH, RING_CENTER_Y - RING_OUTER_RADIUS, -1))])
s3d.cut(body, reliefs)