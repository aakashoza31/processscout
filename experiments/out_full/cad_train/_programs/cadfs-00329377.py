import sand3d as s3d

LENGTH = 1524
WIDTH = 304.8
HEIGHT = 355.6
WALL = 3.175

tray = s3d.box("ParametricTray", LENGTH, WIDTH, HEIGHT)
s3d.pocket(tray, s3d.rect(LENGTH - 2 * WALL, WIDTH - 2 * WALL), depth=HEIGHT - WALL, on=tray.face("top"))