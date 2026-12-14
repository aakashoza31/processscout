import sand3d as s3d

OUTER_RADIUS = 51.145
INNER_RADIUS = 25.0
THICKNESS = 17.0
BOLT_CIRCLE_RADIUS = 35.5
THROUGH_HOLE_RADIUS = 2.0
COUNTERBORE_RADIUS = 5.0
COUNTERBORE_DEPTH = 3.0
BOLT_COUNT = 5

body = s3d.extrude("annular body", s3d.circle(OUTER_RADIUS * 2), THICKNESS)
inner = s3d.extrude("inner opening", s3d.circle(INNER_RADIUS * 2), THICKNESS + 2)
s3d.at(inner, z=-1)
s3d.cut(body, inner)
s3d.hole(body, THROUGH_HOLE_RADIUS * 2, on=s3d.ring(BOLT_COUNT, BOLT_CIRCLE_RADIUS, start=90), cbore=(COUNTERBORE_RADIUS * 2, COUNTERBORE_DEPTH))