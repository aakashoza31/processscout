import sand3d as s3d

OUTER_HALF_X = 63.29
OUTER_HALF_Y = 43.14
INNER_HALF_X = 58.74
INNER_HALF_Y = 38.6
BASE_OFFSET = 25.4
BASE_THICKNESS = 6.3
POCKET_DEPTH = 5.23

tray = s3d.extrude("Tray", s3d.rect(2 * OUTER_HALF_X, 2 * OUTER_HALF_Y), BASE_THICKNESS)
s3d.pocket(tray, s3d.rect(2 * INNER_HALF_X, 2 * INNER_HALF_Y), depth=POCKET_DEPTH, on=tray.face("top"))