import sand3d as s3d

BOX_SIZE = 20
HOLE_DIAMETER = 3

block = s3d.box("block", BOX_SIZE, BOX_SIZE, BOX_SIZE)
s3d.hole(block, HOLE_DIAMETER)