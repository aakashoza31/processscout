import sand3d as s3d
OUTER_WIDTH = 320.0
OUTER_DEPTH = 320.0
WALL_INSET = 5.0
FLOOR_THICKNESS = 1.0
WALL_HEIGHT = 5.0
tray = s3d.extrude("ParametricTray", s3d.rect(OUTER_WIDTH, OUTER_DEPTH), FLOOR_THICKNESS + WALL_HEIGHT)
s3d.pocket(tray, s3d.rect(OUTER_WIDTH - 2 * WALL_INSET, OUTER_DEPTH - 2 * WALL_INSET), depth=WALL_HEIGHT, on=tray.face("top"))