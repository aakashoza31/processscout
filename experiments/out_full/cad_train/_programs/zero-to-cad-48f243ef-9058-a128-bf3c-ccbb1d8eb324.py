import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 2
HOLE_DIAMETER = 2
HOLE_DEPTH = 1

part = s3d.box("part", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(part, HOLE_DIAMETER, on=part.face("top"), depth=HOLE_DEPTH)