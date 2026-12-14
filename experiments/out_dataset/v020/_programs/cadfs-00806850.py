import sand3d as s3d

OVERALL_X = 149.02
OVERALL_Y = 124.25
OVERALL_Z = 91.44
BOTTOM_Z = -25.4
POCKET_X_MIN = -67.24
POCKET_X_MAX = 66.67
POCKET_Y_MIN = -52.23
POCKET_Y_MAX = 55.53
POCKET_DEPTH = 55.88
NOTCH_1_X_MIN = -39.11
NOTCH_1_X_MAX = 37.57
NOTCH_1_BOTTOM = 69.64
NOTCH_2_X_MIN = -34.41
NOTCH_2_X_MAX = 42.14
NOTCH_2_BOTTOM = 76.52
HOLE_1_X = 0
HOLE_1_Z = 48.86
HOLE_1_RADIUS = 10.6
HOLE_2_X = 70.66
HOLE_2_Z = 33.08
HOLE_2_RADIUS = 14.47

part = s3d.at(s3d.box("Part", OVERALL_X, OVERALL_Y, OVERALL_Z), z=BOTTOM_Z)
s3d.pocket(part, s3d.rect(POCKET_X_MAX - POCKET_X_MIN, POCKET_Y_MAX - POCKET_Y_MIN), depth=POCKET_DEPTH, on=s3d.bbox(part, "+Z").move(x=(POCKET_X_MIN + POCKET_X_MAX) / 2, y=(POCKET_Y_MIN + POCKET_Y_MAX) / 2))
notch_1 = s3d.at(s3d.box("Notch 1", NOTCH_1_X_MAX - NOTCH_1_X_MIN, 25.4 + 2, OVERALL_Z + BOTTOM_Z - NOTCH_1_BOTTOM + 1), x=(NOTCH_1_X_MIN + NOTCH_1_X_MAX) / 2, y=-OVERALL_Y / 2 + 25.4 / 2, z=(NOTCH_1_BOTTOM + OVERALL_Z + BOTTOM_Z) / 2)
notch_2 = s3d.at(s3d.box("Notch 2", NOTCH_2_X_MAX - NOTCH_2_X_MIN, 25.4 + 2, OVERALL_Z + BOTTOM_Z - NOTCH_2_BOTTOM + 1), x=(NOTCH_2_X_MIN + NOTCH_2_X_MAX) / 2, y=OVERALL_Y / 2 - 25.4 / 2, z=(NOTCH_2_BOTTOM + OVERALL_Z + BOTTOM_Z) / 2)
s3d.cut(part, notch_1, notch_2)
hole_1 = s3d.at(s3d.cylinder("Hole 1 tool", 2 * HOLE_1_RADIUS, OVERALL_Y + 4), x=HOLE_1_X, y=0, z=HOLE_1_Z, rx=90)
hole_2 = s3d.at(s3d.cylinder("Hole 2 tool", 2 * HOLE_2_RADIUS, OVERALL_Y + 4), x=HOLE_2_X, y=0, z=HOLE_2_Z, rx=90)
s3d.cut(part, hole_1, hole_2)