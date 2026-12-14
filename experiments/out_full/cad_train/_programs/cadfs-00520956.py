import sand3d as s3d

OUTER_WIDTH = 101.6
OUTER_HEIGHT = 127.0
THICKNESS = 25.4
HOLE_WIDTH = 50.8
HOLE_HEIGHT = 25.4
HOLE_SPACING = 50.8

part = s3d.box("Part", OUTER_WIDTH, OUTER_HEIGHT, THICKNESS)
s3d.pocket(part, s3d.rect(HOLE_WIDTH, HOLE_HEIGHT), depth=THICKNESS, on=s3d.grid(1, 2, 0, HOLE_SPACING, on=part.face("top")))