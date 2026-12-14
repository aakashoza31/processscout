import sand3d as s3d

BOX_LENGTH = 60
BOX_WIDTH = 80
BOX_HEIGHT = 40
HOLE_DIAMETER = 20

block = s3d.box("Block", BOX_LENGTH, BOX_WIDTH, BOX_HEIGHT)
s3d.hole(block, HOLE_DIAMETER, on=s3d.Frame((BOX_LENGTH / 2, 0, BOX_HEIGHT / 2), normal=(1, 0, 0)))