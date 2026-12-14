import sand3d as s3d

OUTER_RADIUS = 10.0
INNER_RADIUS = 9.5
LENGTH = 110.0
GROOVE_OFFSET = 2.0
GROOVE_DEPTH = 1.3
CHAMFER_WIDTH = 0.5
SEGMENT_COUNT = 128

front_groove_start = GROOVE_OFFSET - GROOVE_DEPTH
front_groove_end = GROOVE_OFFSET
back_groove_start = LENGTH - GROOVE_OFFSET
back_groove_end = LENGTH - GROOVE_OFFSET + GROOVE_DEPTH

s3d.revolve("ParametricSolid", [
    (0.0, 0.0),
    (INNER_RADIUS, 0.0),
    (OUTER_RADIUS, CHAMFER_WIDTH),
    (OUTER_RADIUS, front_groove_start),
    (INNER_RADIUS, front_groove_start),
    (INNER_RADIUS, front_groove_end),
    (OUTER_RADIUS, front_groove_end),
    (OUTER_RADIUS, back_groove_start),
    (INNER_RADIUS, back_groove_start),
    (INNER_RADIUS, back_groove_end),
    (OUTER_RADIUS, back_groove_end),
    (OUTER_RADIUS, LENGTH - CHAMFER_WIDTH),
    (INNER_RADIUS, LENGTH),
    (0.0, LENGTH),
])