import sand3d as s3d
OUTER_RADIUS = 6.25
AXIAL_HOLE_RADIUS = 2.5
OVERALL_DEPTH = 14.0
GROOVE_INNER_RADIUS = 5.0
GROOVE_OUTER_RADIUS = 8.73
GROOVE_BOTTOM = 5.22
GROOVE_TOP = 12.22
GROOVE_DEPTH = GROOVE_TOP - GROOVE_BOTTOM
CROSS_HOLE_RADIUS = 1.75
CROSS_HOLE_HEIGHT = 2.5
CROSS_HOLE_LENGTH = 25.0
body = s3d.cylinder("body", OUTER_RADIUS * 2, OVERALL_DEPTH)
s3d.hole(body, AXIAL_HOLE_RADIUS * 2)
groove = s3d.tube("groove", GROOVE_OUTER_RADIUS * 2, GROOVE_INNER_RADIUS * 2, GROOVE_DEPTH)
groove = s3d.at(groove, z=GROOVE_BOTTOM)
s3d.cut(body, groove)
cross_hole = s3d.cylinder("cross_hole", CROSS_HOLE_RADIUS * 2, CROSS_HOLE_LENGTH)
cross_hole = s3d.at(cross_hole, x=0, y=0, z=CROSS_HOLE_HEIGHT, rx=90)
s3d.cut(body, cross_hole)