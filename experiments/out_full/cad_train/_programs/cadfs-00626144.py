import sand3d as s3d

BASE_WIDTH = 40.0
BASE_LENGTH = 60.0
BASE_THICKNESS = 1.4
BASE_CORNER_RADIUS = 10.0
WALL_OUTER_WIDTH = 37.7
WALL_OUTER_LENGTH = 39.3
WALL_INNER_WIDTH = 34.5
WALL_INNER_LENGTH = 36.1
WALL_HEIGHT = 10.0
FLOOR_OPENING_WIDTH = 27.0
FLOOR_OPENING_LENGTH = 28.0
HOLE_RADIUS = 1.6
HOLE_X = -4.0
HOLE_Y = 23.75

base = s3d.extrude("base", s3d.rect(BASE_WIDTH, BASE_LENGTH, r=BASE_CORNER_RADIUS), BASE_THICKNESS)
opening = s3d.at(s3d.extrude("floor_opening", s3d.rect(FLOOR_OPENING_WIDTH, FLOOR_OPENING_LENGTH), BASE_THICKNESS + 2), z=-1)
s3d.cut(base, opening)
s3d.hole(base, HOLE_RADIUS * 2, on=[(HOLE_X, HOLE_Y), (HOLE_X, -HOLE_Y)])
wall = s3d.extrude("wall_outer", s3d.rect(WALL_OUTER_WIDTH, WALL_OUTER_LENGTH), WALL_HEIGHT, on=s3d.Frame((0, 0, BASE_THICKNESS)))
inner = s3d.at(s3d.extrude("wall_inner_cutter", s3d.rect(WALL_INNER_WIDTH, WALL_INNER_LENGTH), WALL_HEIGHT), z=BASE_THICKNESS)
s3d.cut(wall, inner)