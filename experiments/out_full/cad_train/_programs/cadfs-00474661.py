import sand3d as s3d

WIDTH = 170.0
DEPTH = 100.0
HEIGHT = 33.0
EXTRUSION_OFFSET = 25.0
WALL_THICKNESS = 2.0

tray = s3d.extrude("Tray", s3d.rect(WIDTH, DEPTH), HEIGHT)
s3d.pocket(tray, s3d.rect(WIDTH - 2 * WALL_THICKNESS, DEPTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=tray.face("top"))