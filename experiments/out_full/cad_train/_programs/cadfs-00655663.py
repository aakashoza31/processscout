import sand3d as s3d

BASE_SIDE = 290.5125
WALL_THICKNESS = 1.5875
BASE_THICKNESS = 1 / 406.4
WALL_HEIGHT = 69.85

tray = s3d.extrude("Tray", s3d.rect(BASE_SIDE + 2 * WALL_THICKNESS, BASE_SIDE + 2 * WALL_THICKNESS), WALL_HEIGHT + BASE_THICKNESS)
s3d.pocket(tray, s3d.rect(BASE_SIDE, BASE_SIDE), depth=WALL_HEIGHT, on=tray.face("top"))