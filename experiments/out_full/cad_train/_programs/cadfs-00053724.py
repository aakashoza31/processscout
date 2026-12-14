import sand3d as s3d
OUTER_RADIUS = 15.875
BODY_DEPTH = 63.5
BODY_CENTER_X = -7.75
BODY_CENTER_Y = 13.26
HOLE_CENTER_X = -7.62
HOLE_CENTER_Z = 50.8
HOLE_RADIUS = 11.1125
HOLE_DEPTH = 76.2
body = s3d.cylinder("ExtrudedBody", 2 * OUTER_RADIUS, BODY_DEPTH)
hole_x = HOLE_CENTER_X - BODY_CENTER_X
hole_y = HOLE_DEPTH / 2 - BODY_CENTER_Y
cutter = s3d.cylinder("TransverseHoleCutter", 2 * HOLE_RADIUS, HOLE_DEPTH)
cutter = s3d.at(cutter, x=hole_x, y=hole_y, z=HOLE_CENTER_Z, rx=90)
s3d.cut(body, cutter)