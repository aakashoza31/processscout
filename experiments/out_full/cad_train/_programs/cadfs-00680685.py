import sand3d as s3d

INNER_HALF = 28.5
OUTER_HALF = 30.0
EXTRUSION_BASE = 1998.0
END_CLEARANCE = 6.0
LENGTH = EXTRUSION_BASE - END_CLEARANCE
OFFSET_DISTANCE = 25.0

outer = s3d.rect(2 * OUTER_HALF, 2 * OUTER_HALF)
tube = s3d.extrude("SquareTube", outer, LENGTH)
s3d.pocket(tube, s3d.rect(2 * INNER_HALF, 2 * INNER_HALF), depth=LENGTH)