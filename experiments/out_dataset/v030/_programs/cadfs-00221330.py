import sand3d as s3d

HALF_WIDTH = 3.875
LENGTH = 42.0
HOLE_RADIUS = 1.6
CORNER_RADIUS = 0.5

bar = s3d.extrude("Bar", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH, r=CORNER_RADIUS), LENGTH)
s3d.hole(bar, 2 * HOLE_RADIUS)