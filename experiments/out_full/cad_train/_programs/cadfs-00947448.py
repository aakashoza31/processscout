import sand3d as s3d

HALF_WIDTH = 49.5
HALF_HEIGHT = 48.5
CORNER_RADIUS = 2.0
BODY_DEPTH = 36.0
HOLE_RADIUS = 1.5
HOLE_DEPTH = 3.0
NOTCH_X_MIN = -49.5
NOTCH_X_MAX = -31.5
NOTCH_Y_MIN = -11.5
NOTCH_Y_MAX = 38.5
NOTCH_DEPTH = 12.0

part = s3d.extrude("Part", s3d.rect(2 * HALF_WIDTH, 2 * HALF_HEIGHT, r=CORNER_RADIUS), BODY_DEPTH)
notch = s3d.extrude("notch", s3d.rect(NOTCH_X_MAX - (NOTCH_X_MIN - CORNER_RADIUS), NOTCH_Y_MAX - NOTCH_Y_MIN), NOTCH_DEPTH)
notch = s3d.at(notch, x=((NOTCH_X_MIN - CORNER_RADIUS) + NOTCH_X_MAX) / 2, y=(NOTCH_Y_MIN + NOTCH_Y_MAX) / 2, z=BODY_DEPTH - NOTCH_DEPTH)
part = s3d.cut(part, notch)
part = s3d.at(part, z=0)
part = s3d.hole(part, 2 * HOLE_RADIUS, on=[s3d.Frame((-29.0, 0, 0), (0, 0, -1)), s3d.Frame((26.0, 0, 0), (0, 0, -1))], depth=HOLE_DEPTH)