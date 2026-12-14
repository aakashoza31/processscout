import sand3d as s3d

OUTER_RADIUS = 20
HOLE_RADIUS = 3.1
HOLE_OFFSET = 12
DEPTH = 10
SEGMENTS = 128

part = s3d.cylinder("Part", OUTER_RADIUS * 2, DEPTH)
s3d.hole(part, HOLE_RADIUS * 2, on=(0, HOLE_OFFSET))