import sand3d as s3d

HALF_LENGTH = 125
OUTER_RADIUS = 30
INNER_RADIUS = 20
THICKNESS = 60
GROOVE_DEPTH = 5
HOLE_RADIUS = 10

body = s3d.extrude("Capsule", s3d.slot(2 * HALF_LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), THICKNESS)
groove_outer = s3d.extrude("GrooveOuter", s3d.slot(2 * HALF_LENGTH + 2 * OUTER_RADIUS, 2 * OUTER_RADIUS), GROOVE_DEPTH + 1)
groove_outer = s3d.at(groove_outer, z=THICKNESS - GROOVE_DEPTH)
groove_inner = s3d.extrude("GrooveInner", s3d.slot(2 * HALF_LENGTH + 2 * INNER_RADIUS, 2 * INNER_RADIUS), GROOVE_DEPTH + 2)
groove_inner = s3d.at(groove_inner, z=THICKNESS - GROOVE_DEPTH - 1)
s3d.cut(groove_outer, groove_inner)
s3d.cut(body, groove_outer)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(-HALF_LENGTH, 0), (HALF_LENGTH, 0)])