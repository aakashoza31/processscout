import sand3d as s3d

HALF_LENGTH = 165.1
HALF_WIDTH = 6.35
EXTRUSION_DEPTH = 12.7
HOLE_RADIUS = 2.032
HOLE_OFFSET = 152.4

part = s3d.extrude("Part", s3d.rect(2 * HALF_LENGTH, 2 * HALF_WIDTH), EXTRUSION_DEPTH)
s3d.hole(part, 2 * HOLE_RADIUS, on=s3d.grid(3, 1, HOLE_OFFSET, 0))