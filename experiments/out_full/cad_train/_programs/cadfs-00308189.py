import sand3d as s3d

OUTER_RADIUS = 12.7
BORE_RADIUS = 4.0005
BOLT_HOLE_RADIUS = 1.143
BOLT_X = 6.59
BOLT_Y = 6.44
HEIGHT = 25.4
SEGMENTS = 128

body = s3d.cylinder("Part", OUTER_RADIUS * 2, HEIGHT)
s3d.hole(body, BORE_RADIUS * 2)
s3d.hole(body, BOLT_HOLE_RADIUS * 2, on=[(-BOLT_X, -BOLT_Y), (-BOLT_X, BOLT_Y), (BOLT_X, -BOLT_Y), (BOLT_X, BOLT_Y)])