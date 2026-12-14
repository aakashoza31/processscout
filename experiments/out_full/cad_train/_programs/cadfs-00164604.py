import sand3d as s3d

OUTER_RADIUS = 4
INNER_RADIUS = 2.5
LENGTH = 500
HOLE_DEPTH = 14

part = s3d.cylinder("Part", 2 * OUTER_RADIUS, LENGTH)
s3d.hole(part, 2 * INNER_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((0, 0, LENGTH)))