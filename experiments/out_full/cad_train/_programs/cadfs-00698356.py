import sand3d as s3d

SIDE_LENGTH = 76.2
OUTER_RADIUS = 25.4
HEIGHT = 50.8
HOLE_RADIUS = 25.4
HOLE_DEPTH = 45.72

block = s3d.extrude("rounded_block", s3d.rect(SIDE_LENGTH, SIDE_LENGTH, r=OUTER_RADIUS), HEIGHT)
s3d.hole(block, 2 * HOLE_RADIUS, depth=HOLE_DEPTH)