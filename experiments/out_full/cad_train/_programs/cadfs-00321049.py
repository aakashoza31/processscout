import sand3d as s3d

WIDTH = 7.0
BASE_LENGTH = 19.0
BASE_THICKNESS = 1.25
WALL_THICKNESS = 1.25
WALL_HEIGHT = 17.75
HOLE_RADIUS = 1.5

base = s3d.box("Base", WIDTH, BASE_LENGTH, BASE_THICKNESS)
wall = s3d.at(s3d.box("Wall", WIDTH, WALL_THICKNESS, WALL_HEIGHT), y=-BASE_LENGTH / 2 + WALL_THICKNESS / 2, z=BASE_THICKNESS)
s3d.join(base, wall)
s3d.hole(base, 2 * HOLE_RADIUS, on=(0, 6.0))
s3d.hole(base, 2 * HOLE_RADIUS, on=s3d.Frame((0, -BASE_LENGTH / 2 + WALL_THICKNESS, 14.25), normal=(0, -1, 0), up=(0, 0, 1)))