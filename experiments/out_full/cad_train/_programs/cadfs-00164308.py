import sand3d as s3d

OUTER_SIZE = 609.6
WALL_WIDTH = 19.05
DEPTH = 19.05

frame = s3d.box("SquareFrame", OUTER_SIZE, OUTER_SIZE, DEPTH)
opening = s3d.at(s3d.box("opening", OUTER_SIZE - 2 * WALL_WIDTH, OUTER_SIZE - 2 * WALL_WIDTH, DEPTH + 2), z=-1)
s3d.cut(frame, opening)