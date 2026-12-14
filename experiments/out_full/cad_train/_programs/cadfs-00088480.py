import sand3d as s3d

OUTER_WIDTH = 304.8
OUTER_HEIGHT = 76.2
INNER_WIDTH = 254.0
INNER_HEIGHT = 25.4
DEPTH = 25.4

frame = s3d.extrude("RectangularFrame", s3d.rect(OUTER_WIDTH, OUTER_HEIGHT), DEPTH)
opening = s3d.extrude("opening", s3d.rect(INNER_WIDTH, INNER_HEIGHT), DEPTH)
s3d.cut(frame, opening)
