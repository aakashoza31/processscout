import sand3d as s3d

BOX_WIDTH = 20
BOX_DEPTH = 20
BOX_HEIGHT = 10
HOLE_DIAMETER = 4
HOLE_DEPTH = 5

part = s3d.box("Part", BOX_WIDTH, BOX_DEPTH, BOX_HEIGHT)
s3d.hole(part, HOLE_DIAMETER, depth=HOLE_DEPTH, on=part.face("top"))