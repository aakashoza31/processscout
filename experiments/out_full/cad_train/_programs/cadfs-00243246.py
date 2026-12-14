import sand3d as s3d

WIDTH = 10
LENGTH = 30
HOLE_RADIUS = 3.2
DEPTH = 20
SEGMENTS = 96

block = s3d.box("Block", WIDTH, LENGTH, DEPTH)
s3d.hole(block, HOLE_RADIUS * 2)
