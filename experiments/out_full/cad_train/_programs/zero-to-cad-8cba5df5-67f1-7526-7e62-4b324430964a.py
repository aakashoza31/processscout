import sand3d as s3d

RECT_WIDTH = 10
RECT_HEIGHT = 5
EXTRUDE_LENGTH = 2
HOLE_DIAMETER = 1

part = s3d.extrude("Part", s3d.rect(RECT_WIDTH, RECT_HEIGHT), EXTRUDE_LENGTH)
s3d.hole(part, HOLE_DIAMETER)