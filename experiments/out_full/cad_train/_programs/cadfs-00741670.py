import sand3d as s3d
WIDTH = 50.8
DEPTH = 50.8
HEIGHT = 25.4
WALL = 2.54
TEXT_HEIGHT = 12.7
TEXT_DEPTH = 1.27
BOTTOM_CHAMFER = 12.7
tray = s3d.box("KDG_tray", WIDTH, DEPTH, HEIGHT)
cavity = s3d.at(s3d.box("cavity", WIDTH - 2 * WALL, DEPTH - 2 * WALL, HEIGHT - WALL), z=WALL)
s3d.cut(tray, cavity)
s3d.chamfer(tray, BOTTOM_CHAMFER, edges="all", angle=20)
lettering = s3d.extrude("KDG", s3d.text("KDG", TEXT_HEIGHT), TEXT_DEPTH)
lettering = s3d.at(lettering, y=-DEPTH / 2 + WALL / 2, z=HEIGHT / 2, rx=90)
s3d.join(tray, lettering)