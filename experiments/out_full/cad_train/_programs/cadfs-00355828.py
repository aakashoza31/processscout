import sand3d as s3d

WIDTH = 61.5
HEIGHT = 56.5
DEPTH = 4
WALL = 2

tray = s3d.extrude("ShelledRectangle", s3d.rect(WIDTH, HEIGHT), DEPTH)
s3d.pocket(tray, s3d.rect(WIDTH - 2 * WALL, HEIGHT - 2 * WALL), depth=DEPTH - WALL, on=tray.face("top"))