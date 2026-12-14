import sand3d as s3d

OUTER_DIAMETER = 105.0
INNER_DIAMETER = 67.0
BODY_DEPTH = 100.0
BODY_OFFSET = 25.0
CROSS_HOLE_DIAMETER = 10.0
CROSS_HOLE_OFFSET = -13.0
CROSS_HOLE_DEPTH = 106.0
FILLET_RADIUS = 1.5

body = s3d.tube("body", OUTER_DIAMETER, INNER_DIAMETER, BODY_DEPTH)
body = s3d.at(body, ry=90)
body = s3d.transform(body, x=-50, z=52.5)
s3d.hole(body, CROSS_HOLE_DIAMETER, on=s3d.Frame((0, 0, CROSS_HOLE_OFFSET + 52.5), normal=(0, 1, 0)), depth=CROSS_HOLE_DEPTH)
s3d.chamfer(body, FILLET_RADIUS, edges="all", angle=20)