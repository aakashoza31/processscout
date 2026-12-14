import sand3d as s3d

OUTER_RADIUS = 15.9
INNER_RADIUS = 13.4
COUNTERBORE_INNER_RADIUS = 15.1
SLEEVE_HEIGHT = 12.0
COUNTERBORE_HEIGHT = 5.0
HOLE_RADIUS = 1.5
HOLE_HEIGHT = 5.77
HOLE_COUNT = 3

body = s3d.tube("Sleeve", OUTER_RADIUS * 2, INNER_RADIUS * 2, SLEEVE_HEIGHT)
upper_ring = s3d.at(s3d.tube("Counterbore", OUTER_RADIUS * 2, COUNTERBORE_INNER_RADIUS * 2, COUNTERBORE_HEIGHT), z=SLEEVE_HEIGHT)
s3d.join(body, upper_ring)
hole_tool = s3d.at(s3d.cylinder("Radial hole tool", HOLE_RADIUS * 2, OUTER_RADIUS * 2), z=HOLE_HEIGHT, ry=-90)
s3d.cut(body, s3d.at(hole_tool, on=s3d.ring(HOLE_COUNT, OUTER_RADIUS)))