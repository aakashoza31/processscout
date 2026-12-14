import sand3d as s3d

LENGTH = 75.0
WIDTH = 30.0
HEIGHT = 40.0
HOLE_DIAMETER = 25.0
HOLE_HEIGHT = 25.0
THROUGH_MARGIN = 2.0

block = s3d.box("Block", LENGTH, WIDTH, HEIGHT)
s3d.hole(block, HOLE_DIAMETER, on=s3d.Frame((0, 0, HOLE_HEIGHT), normal=(1, 0, 0), up=(0, 0, 1)))