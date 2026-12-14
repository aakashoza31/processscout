import sand3d as s3d

WIDTH = 200.0
HEIGHT = 301.07
DEPTH = 201.5
WALL = 1.5
HOLE_RADIUS = 32.62
HOLE_Y = 98.59
HOLE_Z = 82.15

enclosure = s3d.box("enclosure", WIDTH, DEPTH, HEIGHT)
cavity = s3d.at(s3d.box("inner cavity", WIDTH - 2 * WALL, DEPTH - 2 * WALL, HEIGHT - 2 * WALL), z=WALL)
s3d.cut(enclosure, cavity)
s3d.hole(enclosure, 2 * HOLE_RADIUS, on=s3d.Frame((0, HOLE_Y - DEPTH / 2, HOLE_Z), normal=(1, 0, 0), up=(0, 0, 1)), depth=WALL)
