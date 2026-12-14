import sand3d as s3d

OUTER_RADIUS = 38.1
HOLE_RADIUS = 6.35
HOLE_X = -23.1
HOLE_Y = 16.11
HEIGHT = 127.0
SEGMENTS = 128

body = s3d.cylinder("Part", OUTER_RADIUS * 2, HEIGHT)
s3d.hole(body, HOLE_RADIUS * 2, on=(HOLE_X, HOLE_Y))