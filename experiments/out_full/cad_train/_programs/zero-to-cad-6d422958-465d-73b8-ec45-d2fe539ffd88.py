import sand3d as s3d
BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 5
HOLE_DIAMETER = 4

part = s3d.box("part", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.hole(part, HOLE_DIAMETER)