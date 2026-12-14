import sand3d as s3d

OUTER_HALF_WIDTH = 38.1
INNER_HALF_WIDTH = 36.5
FLOOR_THICKNESS = 1.2
WALL_HEIGHT = 13.0
TOP_FILLET_RADIUS = 1.0

tray = s3d.box("tray", 2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_WIDTH, FLOOR_THICKNESS + WALL_HEIGHT)
s3d.pocket(tray, s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_WIDTH), depth=WALL_HEIGHT, on=tray.face("top"))
s3d.fillet(tray, TOP_FILLET_RADIUS, edges="top")