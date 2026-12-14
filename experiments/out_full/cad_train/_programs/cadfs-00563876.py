import sand3d as s3d

OUTER_RADIUS = 38.1
INNER_RADIUS = 25.4
BODY_HEIGHT = 38.1
HOLE_DIAMETER = 19.05
HOLE_DEPTH = 25.4

body = s3d.extrude("Annular body", s3d.circle(OUTER_RADIUS * 2), BODY_HEIGHT)
s3d.hole(body, INNER_RADIUS * 2)
side_frame = s3d.Frame((OUTER_RADIUS - HOLE_DEPTH / 2, 0, 0), normal=(1, 0, 0), up=(0, 0, 1))
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=side_frame)