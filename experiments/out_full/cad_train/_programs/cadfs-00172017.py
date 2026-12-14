import sand3d as s3d
OUTER_RADIUS = 4.0
STRAIGHT_HEIGHT = 15.0
THICKNESS = 3.0
HOLE_RADIUS = 1.5
TEXT_DEPTH = 0.5
body = s3d.extrude("Body", s3d.rect(2 * OUTER_RADIUS, STRAIGHT_HEIGHT + 2 * OUTER_RADIUS, r=OUTER_RADIUS), THICKNESS)
s3d.hole(body, 2 * HOLE_RADIUS, on=[(0, -((STRAIGHT_HEIGHT + 2 * OUTER_RADIUS) / 2)), (0, STRAIGHT_HEIGHT / 2)])
label = s3d.extrude("M", s3d.text("M", 5.0), TEXT_DEPTH)
s3d.cut(body, s3d.at(label, z=THICKNESS - TEXT_DEPTH))