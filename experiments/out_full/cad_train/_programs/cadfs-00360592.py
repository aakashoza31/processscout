import sand3d as s3d

LENGTH = 152.4
DEPTH = 76.2
HEIGHT = 38.1
WALL = 4.0
FLOOR = 4.0
TRAY_HEIGHT = 21.0
FLANGE = 4.0
HOLE_D = 4.0
HOLE_X = LENGTH / 2 - 8.0

tray = s3d.box("tray", LENGTH, DEPTH, TRAY_HEIGHT)
cavity = s3d.at(s3d.box("cavity", LENGTH - 2 * WALL, DEPTH - 2 * WALL, TRAY_HEIGHT), z=FLOOR)
s3d.cut(tray, cavity)
back = s3d.at(s3d.box("mounting flange", LENGTH, FLANGE, HEIGHT), y=-DEPTH / 2 + FLANGE / 2)
s3d.join(tray, back)
s3d.hole(tray, HOLE_D, depth=FLANGE + 1, on=[s3d.Frame((-HOLE_X, -DEPTH / 2, HEIGHT - 8), normal=(0, 1, 0)), s3d.Frame((HOLE_X, -DEPTH / 2, HEIGHT - 8), normal=(0, 1, 0))])