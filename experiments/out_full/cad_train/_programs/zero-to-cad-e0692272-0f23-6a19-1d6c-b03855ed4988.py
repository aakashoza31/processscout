import sand3d as s3d
BOX_LENGTH = 20
BOX_DEPTH = 10
BOX_HEIGHT = 10
HOLE_DIAMETER = 5

block = s3d.box("Block", BOX_LENGTH, BOX_DEPTH, BOX_HEIGHT)
s3d.hole(block, HOLE_DIAMETER, on=s3d.Frame((0, 0, BOX_HEIGHT / 2), normal=(0, 1, 0)))