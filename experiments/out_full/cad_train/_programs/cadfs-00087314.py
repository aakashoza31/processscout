import sand3d as s3d

WIDTH = 57.39
LENGTH = 95.48
HEIGHT = 50.8
WALL_THICKNESS = 2.54

tray = s3d.box("ShelledExtrusion", WIDTH, LENGTH, HEIGHT)
s3d.pocket(tray, s3d.rect(WIDTH - 2 * WALL_THICKNESS, LENGTH - 2 * WALL_THICKNESS), depth=HEIGHT - WALL_THICKNESS, on=tray.face("top"))