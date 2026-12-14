import sand3d as s3d

SIDE = 914.4
WALL = 25.4
FLOOR = 50.8
HEIGHT = 914.4

tray = s3d.box("Tray", SIDE, SIDE, HEIGHT)
s3d.at(tray, x=0, y=0, z=0)
s3d.cut(tray, s3d.at(s3d.box("interior cutter", SIDE - 2 * WALL, SIDE - 2 * WALL, HEIGHT - FLOOR), z=FLOOR))