import sand3d as s3d

OUTER_WIDTH = 72
OUTER_HEIGHT = 42
INNER_WIDTH = 32
INNER_HEIGHT = 17
INNER_Y_OFFSET = 4
EXTRUSION_DEPTH = 4
EXTRUSION_OFFSET = 25

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), EXTRUSION_DEPTH)
opening = s3d.extrude("opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), EXTRUSION_DEPTH)
s3d.at(opening, y=INNER_Y_OFFSET)
s3d.cut(frame, opening)
s3d.at(frame, z=EXTRUSION_OFFSET)
