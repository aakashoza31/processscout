import sand3d as s3d

OUTER_SIZE = 150
WALL = 6
INNER_SIZE = OUTER_SIZE - 2 * WALL
DEPTH = 12800

frame = s3d.extrude("ExtrudedSquareFrame", s3d.rect(OUTER_SIZE, OUTER_SIZE), DEPTH)
opening = s3d.at(s3d.extrude("opening", s3d.rect(INNER_SIZE, INNER_SIZE), DEPTH + 2 * WALL), z=-WALL)
s3d.cut(frame, opening)
