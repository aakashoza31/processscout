import sand3d as s3d

BASE_WIDTH = 50.8
BASE_DEPTH = 50.8
BASE_THICKNESS = 12.7
WALL_WIDTH = 12.7
WALL_DEPTH = 50.8
WALL_HEIGHT = 38.1
HOLE_DIAMETER = 12.7
WALL_X = -19.08
WALL_Y = 0.259
HOLE_Y = 3.0
HOLE_Z = 21.29

base = s3d.box("Base", BASE_WIDTH, BASE_DEPTH, BASE_THICKNESS)
wall = s3d.at(s3d.box("Wall", WALL_WIDTH, WALL_DEPTH, WALL_HEIGHT), x=WALL_X, y=WALL_Y)
s3d.join(base, wall)
s3d.hole(base, HOLE_DIAMETER, on=s3d.Frame((WALL_X, HOLE_Y, HOLE_Z), normal=(1, 0, 0)))