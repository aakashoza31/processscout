import sand3d as s3d
OUTER_RADIUS = 5
BODY_DEPTH = 5
HOLE_RADIUS = 1.5
HOLE_DEPTH = BODY_DEPTH / 2
part = s3d.cylinder("Part", OUTER_RADIUS * 2, BODY_DEPTH)
s3d.hole(part, HOLE_RADIUS * 2, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, BODY_DEPTH)))