import sand3d as s3d
SIDE_LENGTH = 10.0
BODY_DEPTH = 10.0
HOLE_DIAMETER = 5.0
FILLET_RADIUS = 1.0
HOLE_DEPTH = 10.1
body = s3d.box("RoundedBody", SIDE_LENGTH, SIDE_LENGTH, BODY_DEPTH)
s3d.fillet(body, FILLET_RADIUS)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, BODY_DEPTH / 2), normal=(0, 1, 0)))