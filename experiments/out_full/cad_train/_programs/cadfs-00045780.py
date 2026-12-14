import sand3d as s3d

OUTER_WIDTH = 68.58
OUTER_LENGTH = 101.6
HEIGHT = 12.7
WALL_THICKNESS = 2.54

tray = s3d.extrude("tray", s3d.rect(OUTER_WIDTH, OUTER_LENGTH), HEIGHT)
s3d.pocket(tray, s3d.rect(OUTER_WIDTH - 2 * WALL_THICKNESS, OUTER_LENGTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=tray.face("top"))