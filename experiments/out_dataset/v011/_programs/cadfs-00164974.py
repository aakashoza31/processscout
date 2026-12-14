import sand3d as s3d
import math

OUTER_DIAMETER = 69.0 * 2
INNER_DIAMETER = 59.47 * 2
THICKNESS = 8.382
HOLE_DIAMETER = 1.7272 * 2
HOLE_OFFSET = 45.42

ring = s3d.extrude("Ring", s3d.circle(OUTER_DIAMETER), THICKNESS)
s3d.hole(ring, INNER_DIAMETER)
s3d.hole(ring, HOLE_DIAMETER, on=s3d.grid(2, 2, 2 * HOLE_OFFSET, 2 * HOLE_OFFSET))