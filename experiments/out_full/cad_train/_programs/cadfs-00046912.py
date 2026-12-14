import sand3d as s3d

HALF_WIDTH = 50
HALF_HEIGHT = 25
DEPTH = 50
HOLE_RADIUS = 10

part = s3d.box("Part", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS)
