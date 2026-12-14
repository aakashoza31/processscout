import sand3d as s3d

OUTER_RADIUS = 38.1
BODY_DEPTH = 25.4
HOLE_RADIUS = 6.35
HOLE_DEPTH = 12.7
OFFSET_FROM_AXIS = 28.575

body = s3d.cylinder("body", 2 * OUTER_RADIUS, BODY_DEPTH)
body = s3d.at(body, rx=90, y=BODY_DEPTH / 2, z=OUTER_RADIUS)
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, -BODY_DEPTH / 2, OUTER_RADIUS), normal=(0, 1, 0)))
s3d.hole(body, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, BODY_DEPTH / 2, OUTER_RADIUS + OFFSET_FROM_AXIS), normal=(0, -1, 0)))