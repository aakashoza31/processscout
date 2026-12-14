import sand3d as s3d
LENGTH = 52
WIDTH = 14
HEIGHT = 6
END_WALL = 2
SIDE_WALL = 1.5
FLOOR_THICKNESS = 1.1
HOLE_RADIUS = 0.926
HOLE_HEIGHT = 3.55
HOLE_DEPTH = 25

tray = s3d.extrude("tray", s3d.rect(LENGTH, WIDTH), HEIGHT)
s3d.pocket(tray, s3d.rect(LENGTH - 2 * END_WALL, WIDTH - 2 * SIDE_WALL), depth=HEIGHT - FLOOR_THICKNESS, on=tray.face("top"))
s3d.hole(tray, 2 * HOLE_RADIUS, depth=HOLE_DEPTH, on=s3d.Frame((LENGTH / 2, 0, HOLE_HEIGHT), normal=(1, 0, 0)))