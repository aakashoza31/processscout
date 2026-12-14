import sand3d as s3d

LENGTH = 134.05
WIDTH = 28.0
HEIGHT = 23.0
LARGE_RADIUS = 10.0
SMALL_RADIUS = 5.55
LARGE_Z = -13.0
SMALL_Z = -8.55
FIRST_X = 13.0
PITCH = 18.01
HOLE_COUNT = 4
SLOT_LENGTH = 20.0
SLOT_WIDTH = 5.0
SLOT_X0 = 21.01
SLOT_Y = -23.5
CROSS_HOLE_RADIUS = 10.0
CROSS_HOLE_X = (31.01, 103.04)
CUT_DEPTH = WIDTH + 4.0

part = s3d.box("Part", LENGTH, WIDTH, HEIGHT)
s3d.hole(part, 2 * LARGE_RADIUS, on=[s3d.Frame((FIRST_X - LENGTH / 2, LARGE_Z + WIDTH / 2, HEIGHT)), s3d.Frame((FIRST_X + 2 * PITCH - LENGTH / 2, LARGE_Z + WIDTH / 2, HEIGHT)), s3d.Frame((FIRST_X + 4 * PITCH - LENGTH / 2, LARGE_Z + WIDTH / 2, HEIGHT)), s3d.Frame((FIRST_X + 6 * PITCH - LENGTH / 2, LARGE_Z + WIDTH / 2, HEIGHT))])
s3d.hole(part, 2 * SMALL_RADIUS, on=[s3d.Frame((FIRST_X + PITCH - LENGTH / 2, SMALL_Z + WIDTH / 2, HEIGHT)), s3d.Frame((FIRST_X + 3 * PITCH - LENGTH / 2, SMALL_Z + WIDTH / 2, HEIGHT)), s3d.Frame((FIRST_X + 5 * PITCH - LENGTH / 2, SMALL_Z + WIDTH / 2, HEIGHT))])
s3d.pocket(part, s3d.rect(SLOT_LENGTH, SLOT_WIDTH), depth=HEIGHT + 4, on=[s3d.Frame((SLOT_X0 + SLOT_LENGTH / 2 - LENGTH / 2, SLOT_Y + WIDTH / 2, HEIGHT)), s3d.Frame((LENGTH - SLOT_X0 - SLOT_LENGTH / 2 - LENGTH / 2, SLOT_Y + WIDTH / 2, HEIGHT))])
cutter = s3d.at(s3d.cylinder("cross cutter", 2 * CROSS_HOLE_RADIUS, CUT_DEPTH), rx=90, z=HEIGHT / 2)
s3d.cut(part, s3d.at(s3d.copy(cutter), x=CROSS_HOLE_X[0] - LENGTH / 2), s3d.at(cutter, x=CROSS_HOLE_X[1] - LENGTH / 2))