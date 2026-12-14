import sand3d as s3d

BOX_LENGTH = 30
BOX_DEPTH = 10
BOX_HEIGHT = 20
HOLE_DIAMETER = 5
CHAMFER = 0.5

part = s3d.box("part", BOX_LENGTH, BOX_DEPTH, BOX_HEIGHT)
s3d.hole(part, HOLE_DIAMETER, on=s3d.Frame((0, -BOX_DEPTH / 2, BOX_HEIGHT / 2), normal=(0, 1, 0)))
s3d.chamfer(part, CHAMFER)