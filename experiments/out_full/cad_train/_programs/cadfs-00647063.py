import sand3d as s3d

HALF_WIDTH = 228.6
HALF_LENGTH = 266.7
CORNER_RADIUS = 12.7
THICKNESS = 25.4

slab = s3d.extrude("RoundedSlab", s3d.rect(2 * HALF_WIDTH, 2 * HALF_LENGTH, r=CORNER_RADIUS), THICKNESS)