import sand3d as s3d

OUTER_RADIUS = 57.0
CENTER_HOLE_RADIUS = 13.0
BOLT_HOLE_RADIUS = 7.5
BOLT_CIRCLE_RADIUS = 40.0
NOTCH_RADIUS = 8.0
PLATE_DEPTH = 30.0
EXTRUDE_OFFSET = 25.0

body = s3d.cylinder("single_closed_solid", OUTER_RADIUS * 2, PLATE_DEPTH)
s3d.hole(body, CENTER_HOLE_RADIUS * 2)
s3d.hole(body, BOLT_HOLE_RADIUS * 2, on=s3d.ring(4, BOLT_CIRCLE_RADIUS))
notches = s3d.cylinder("edge_notches", NOTCH_RADIUS * 2, PLATE_DEPTH + 2.0)
notches = s3d.at(notches, y=OUTER_RADIUS, z=-1.0)
notch_pair = s3d.copy(notches)
notch_pair = s3d.transform(notch_pair, mirror="y")
s3d.cut(body, notches, notch_pair)