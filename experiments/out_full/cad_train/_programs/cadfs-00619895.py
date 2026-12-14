import sand3d as s3d

OUTER_RADIUS = 23.1394
INNER_RADIUS = 20.85
FLANGE_RADIUS = 23.59
TUBE_DEPTH = 33.24
FLANGE_DEPTH = 3.6
HOLE_RADIUS = 4.21
HOLE_OFFSET = 13.38
HOLE_DEPTH = 106.69
SEGMENTS = 128

body = s3d.tube("tube", OUTER_RADIUS * 2, INNER_RADIUS * 2, TUBE_DEPTH)
flange = s3d.cylinder("flange", FLANGE_RADIUS * 2, FLANGE_DEPTH)
flange = s3d.at(flange, z=-FLANGE_DEPTH)
s3d.join(body, flange)
s3d.hole(body, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.Frame((0, -HOLE_OFFSET, TUBE_DEPTH / 2), (1, 0, 0)))