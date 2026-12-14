import sand3d as s3d

OUTER_HALF_WIDTH = 107.95
OUTER_HALF_HEIGHT = 53.975
INNER_HALF_WIDTH = 86.36
INNER_HALF_HEIGHT = 44.45
EXTRUDE_OFFSET = 25.4
EXTRUDE_DEPTH = 139.7

frame = s3d.extrude("RectangularFrame", s3d.rect(2 * OUTER_HALF_WIDTH, 2 * OUTER_HALF_HEIGHT), EXTRUDE_DEPTH)
frame = s3d.at(frame, rx=90, y=EXTRUDE_DEPTH, z=OUTER_HALF_HEIGHT)
opening = s3d.extrude("opening", s3d.rect(2 * INNER_HALF_WIDTH, 2 * INNER_HALF_HEIGHT), EXTRUDE_DEPTH)
opening = s3d.at(opening, rx=90, y=EXTRUDE_DEPTH, z=OUTER_HALF_HEIGHT)
s3d.cut(frame, opening)