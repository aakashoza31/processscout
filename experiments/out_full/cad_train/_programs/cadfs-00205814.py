import sand3d as s3d

OUTER_HALF_X = 49.38
OUTER_HALF_Y = 44.39
INNER_HALF_X = 22.49
INNER_HALF_Y = 21.26
BODY_DEPTH = 58
POCKET_DEPTH = 25

body = s3d.box("Mesh", 2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, BODY_DEPTH)
s3d.pocket(body, s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y), depth=POCKET_DEPTH, on=body.face("top"))