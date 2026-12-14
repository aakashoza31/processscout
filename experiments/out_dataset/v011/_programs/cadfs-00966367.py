import sand3d as s3d
import math

OUTER_RADIUS = 31.75
INNER_RADIUS = 26.0
RING_HEIGHT = 5.9
BASE_OFFSET = 25.0
FILLET_RADIUS = 0.5
HOLE_SPACING = 29.5
LOWER_HOLE_RADIUS = 1.125
UPPER_HOLE_RADIUS = 1.225

body = s3d.extrude("Ring", s3d.circle(OUTER_RADIUS * 2), RING_HEIGHT)
s3d.hole(body, INNER_RADIUS * 2)
s3d.hole(body, LOWER_HOLE_RADIUS * 2, on=(0, -HOLE_SPACING))
s3d.hole(body, UPPER_HOLE_RADIUS * 2, on=(0, HOLE_SPACING))
s3d.fillet(body, FILLET_RADIUS, edges="all")