import sand3d as s3d
import math

OUTER_RADIUS = 4.5
INNER_RADIUS = 2.5
THICKNESS = 0.25
SEGMENT_COUNT = 128

ring = s3d.extrude("AnnularExtrusion", s3d.circle(2 * OUTER_RADIUS), THICKNESS)
s3d.hole(ring, 2 * INNER_RADIUS)
