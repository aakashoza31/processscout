import sand3d as s3d
import math

HALF_WIDTH = 12.7
BLOCK_HEIGHT = 25.4
HOLE_RADIUS = 2.54
CUT_DEPTH = 0.508
DRAFT_ANGLE = 30.0
INNER_RADIUS = HOLE_RADIUS - CUT_DEPTH * math.tan(math.radians(DRAFT_ANGLE))

# Measured X/Z centers for recesses on the positive Y face, rounded to 0.01 mm.
Y_FACE_CENTERS = [(-6.94, 21.45), (-0.07, 13.02), (8.15, 4.53)]
# Measured Y/Z centers for recesses on the positive X face, rounded to 0.01 mm.
X_FACE_CENTERS = [(-9.19, 3.69), (9.34, 22.00), (-9.19, 21.59), (9.33, 3.57)]

part = s3d.box("Part", HALF_WIDTH * 2, HALF_WIDTH * 2, BLOCK_HEIGHT)
s3d.hole(part, HOLE_RADIUS * 2, depth=CUT_DEPTH, csk=(HOLE_RADIUS * 2, DRAFT_ANGLE), on=s3d.Frame((0, 0, BLOCK_HEIGHT)))
s3d.hole(part, HOLE_RADIUS * 2, depth=CUT_DEPTH, csk=(HOLE_RADIUS * 2, DRAFT_ANGLE), on=[s3d.Frame((x, HALF_WIDTH, z), normal=(0, 1, 0)) for x, z in Y_FACE_CENTERS])
s3d.hole(part, HOLE_RADIUS * 2, depth=CUT_DEPTH, csk=(HOLE_RADIUS * 2, DRAFT_ANGLE), on=[s3d.Frame((HALF_WIDTH, y, z), normal=(1, 0, 0)) for y, z in X_FACE_CENTERS])