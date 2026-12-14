import sand3d as s3d
OUTER_WIDTH = 240
OUTER_HEIGHT = 180
WALL_OFFSET = 0.5
DEPTH = 75
frame = s3d.extrude("ParametricFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
opening = s3d.box("opening", OUTER_WIDTH - 2 * WALL_OFFSET, OUTER_HEIGHT - 2 * WALL_OFFSET, DEPTH)
s3d.cut(frame, opening)