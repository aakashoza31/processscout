import sand3d as s3d

WIDTH = 38.1
HEIGHT = 25.4
WALL = 3.175
LENGTH = 152.4
LARGE_RADIUS = 5.0
SMALL_RADIUS = 2.4892

channel = s3d.extrude("Channel", s3d.poly([(-WIDTH / 2, HEIGHT / 2), (WIDTH / 2, HEIGHT / 2), (WIDTH / 2, -HEIGHT / 2), (WIDTH / 2 - WALL, -HEIGHT / 2), (WIDTH / 2 - WALL, HEIGHT / 2 - WALL), (-WIDTH / 2 + WALL, HEIGHT / 2 - WALL), (-WIDTH / 2 + WALL, -HEIGHT / 2), (-WIDTH / 2, -HEIGHT / 2)]), LENGTH)

large_holes = [s3d.Frame((0, HEIGHT / 2, 19.05), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((0, HEIGHT / 2, 133.35), normal=(0, 1, 0), up=(0, 0, 1))]
small_holes = [s3d.Frame((x - WIDTH / 2, HEIGHT / 2, z), normal=(0, 1, 0), up=(0, 0, 1)) for x in (12.7, 25.4) for z in (50.165, 102.235)]
s3d.hole(channel, 2 * LARGE_RADIUS, on=large_holes)
s3d.hole(channel, 2 * SMALL_RADIUS, on=small_holes)