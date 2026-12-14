import sand3d as s3d

BODY_WIDTH = 12.0
BODY_DEPTH = BODY_WIDTH
BODY_HEIGHT = BODY_WIDTH
HOLE_RADIUS = 1.7

body = s3d.box("Body", BODY_WIDTH, BODY_DEPTH, BODY_HEIGHT)
s3d.hole(body, 2 * HOLE_RADIUS)
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.Frame(origin=(0, -BODY_DEPTH / 2, BODY_HEIGHT / 2), normal=(0, -1, 0)))
s3d.hole(body, 2 * HOLE_RADIUS, on=s3d.Frame(origin=(BODY_WIDTH / 2, 0, BODY_HEIGHT / 2), normal=(1, 0, 0)))