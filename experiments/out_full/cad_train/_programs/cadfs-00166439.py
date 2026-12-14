import sand3d as s3d

RADIUS = 63.5
DEPTH = 50.8
SQUARE_HALF_SIDE = 12.7
SQUARE_SIDE = 2 * SQUARE_HALF_SIDE

body = s3d.cylinder("Body", 2 * RADIUS, DEPTH)
s3d.hole(body, SQUARE_SIDE, depth=DEPTH)
