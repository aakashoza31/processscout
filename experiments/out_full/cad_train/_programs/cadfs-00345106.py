import sand3d as s3d

BODY_LENGTH = 30.9
BODY_HEIGHT = 12.68
BODY_DEPTH = 25.4
HOLE_1_X = -22.44
HOLE_1_Z = 6.27
HOLE_1_RADIUS = 4.78
HOLE_2_X = -8.45
HOLE_2_Z = 6.56
HOLE_2_RADIUS = 4.74

body = s3d.box("ExtrudedProfile", BODY_LENGTH, BODY_DEPTH, BODY_HEIGHT)
s3d.hole(body, 2 * HOLE_1_RADIUS, on=s3d.Frame((HOLE_1_X + BODY_LENGTH / 2, -BODY_DEPTH / 2, HOLE_1_Z), normal=(0, -1, 0), up=(0, 0, 1)))
s3d.hole(body, 2 * HOLE_2_RADIUS, on=s3d.Frame((HOLE_2_X + BODY_LENGTH / 2, -BODY_DEPTH / 2, HOLE_2_Z), normal=(0, -1, 0), up=(0, 0, 1)))