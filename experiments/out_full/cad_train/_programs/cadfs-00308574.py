import sand3d as s3d

WIDTH = 21.3
HEIGHT = 22
LENGTH = 55
WALL_THICKNESS = 4.3
OPENING_BOTTOM = 9.3

channel = s3d.extrude("U_channel", s3d.poly([
    (0, 0),
    (WIDTH, 0),
    (WIDTH, HEIGHT),
    (WIDTH - WALL_THICKNESS, HEIGHT),
    (WIDTH - WALL_THICKNESS, OPENING_BOTTOM),
    (WALL_THICKNESS, OPENING_BOTTOM),
    (WALL_THICKNESS, HEIGHT),
    (0, HEIGHT),
]), LENGTH)
s3d.at(channel, x=-WIDTH / 2)