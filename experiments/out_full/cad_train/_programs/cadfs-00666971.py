import sand3d as s3d
LENGTH = 68.1
WIDTH = 8.1
WALL_THICKNESS = 0.4
BASE_THICKNESS = 1.0
WALL_HEIGHT = 5.0

tray = s3d.extrude("Tray", s3d.rect(LENGTH, WIDTH), BASE_THICKNESS + WALL_HEIGHT)
s3d.pocket(tray, s3d.rect(LENGTH - 2 * WALL_THICKNESS, WIDTH - 2 * WALL_THICKNESS), depth=WALL_HEIGHT, on=tray.face("top"))