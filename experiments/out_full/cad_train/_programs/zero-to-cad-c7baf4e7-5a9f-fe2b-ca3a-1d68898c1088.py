import sand3d as s3d

BOX_LENGTH = 80
BOX_WIDTH = 40
BOX_HEIGHT = 5
HOLE_DIAMETER = 3

part = s3d.extrude("part", s3d.rect(BOX_LENGTH, BOX_WIDTH), BOX_HEIGHT)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, 0, BOX_HEIGHT / 2), normal=(1, 0, 0)))