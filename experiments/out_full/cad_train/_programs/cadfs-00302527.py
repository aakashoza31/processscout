import sand3d as s3d

OUTER_WIDTH = 21
OUTER_HEIGHT = 35
DEPTH = 22
BACK_WALL = 1
OUTER_DEPTH = DEPTH + BACK_WALL
CAVITY_WIDTH = 19
CAVITY_HEIGHT = 33
OPENING_WIDTH = 7
OPENING_HEIGHT = 14.7
HOLE_DIAMETER = 4
HOLE_DEPTH = 6

body = s3d.box("body", OUTER_WIDTH, OUTER_HEIGHT, OUTER_DEPTH)
cavity = s3d.at(s3d.box("cavity", CAVITY_WIDTH, CAVITY_HEIGHT, DEPTH), z=0)
s3d.cut(body, cavity)
opening = s3d.at(s3d.box("opening", OPENING_WIDTH, OPENING_HEIGHT, OUTER_DEPTH + 2), z=0)
s3d.cut(body, opening)
s3d.hole(body, HOLE_DIAMETER, depth=HOLE_DEPTH, on=[(0, 14.35), (0, -14.35), (-3.5, 0), (3.5, 0)])