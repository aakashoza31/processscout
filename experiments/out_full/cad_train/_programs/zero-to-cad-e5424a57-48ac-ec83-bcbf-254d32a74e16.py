import sand3d as s3d

BOX_LENGTH = 10
BOX_WIDTH = 10
BOX_HEIGHT = 10
HOLE_DIAMETER = 5
HOLE_DEPTH = 5

solid = s3d.box("solid", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(solid, HOLE_DIAMETER, depth=HOLE_DEPTH, on=solid.face("top"))