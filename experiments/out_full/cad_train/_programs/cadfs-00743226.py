import sand3d as s3d

HALF_WIDTH = 6.0
HALF_HEIGHT = 4.0
ARCH_RADIUS = 3.0
DEPTH = 12.0
RECESS_RADIUS = 5.05
RECESS_DEPTH = 1.0

body = s3d.extrude("Body", s3d.poly([(-HALF_WIDTH, HALF_HEIGHT), (HALF_WIDTH, HALF_HEIGHT), (HALF_WIDTH, -HALF_HEIGHT), (ARCH_RADIUS, -HALF_HEIGHT), s3d.arc(center=(0, -HALF_HEIGHT), r=ARCH_RADIUS, start=0, end=180), (-HALF_WIDTH, -HALF_HEIGHT)]), DEPTH)
s3d.hole(body, 2 * RECESS_RADIUS, depth=RECESS_DEPTH, on=s3d.Frame((0, HALF_HEIGHT, DEPTH / 2), normal=(0, 1, 0), up=(0, 0, 1)))