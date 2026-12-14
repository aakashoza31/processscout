import sand3d as s3d

INNER_HALF_X = 43.2
INNER_HALF_Y = 27.3
OUTER_HALF_X = 49.2
OUTER_HALF_Y = 33.3
BASE_DEPTH = 8.0
RECESS_DEPTH = 3.0
CORNER_RUN = 24.0
CORNER_RISE = 24.0

tray = s3d.box("Tray", 2 * OUTER_HALF_X, 2 * OUTER_HALF_Y, BASE_DEPTH)
tray = s3d.pocket(tray, s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y), RECESS_DEPTH, on=tray.face("top"))
tray = s3d.pocket(tray, s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y), RECESS_DEPTH, on=tray.face("bottom"))
corner = s3d.extrude("Corner cutter", s3d.poly([
    (OUTER_HALF_X - CORNER_RUN, OUTER_HALF_Y),
    (OUTER_HALF_X, OUTER_HALF_Y - CORNER_RISE),
    (OUTER_HALF_X, OUTER_HALF_Y),
]), BASE_DEPTH + 2 * CORNER_RISE)
corner = s3d.at(corner, z=-CORNER_RISE)
s3d.cut(tray, corner)