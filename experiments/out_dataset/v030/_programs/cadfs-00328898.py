import sand3d as s3d
import math

INNER_RADIUS = 26.0
OUTER_RADIUS = 30.0
RING_DEPTH = 6.0
GAP_ANGLE = 18.0
LUG_OUTER_RADIUS = 3.1
LUG_HOLE_RADIUS = 1.55
LUG_RADIAL_CENTER = OUTER_RADIUS
LUG_DEPTH = RING_DEPTH

ring = s3d.tube("Clamp ring", 2 * OUTER_RADIUS, 2 * INNER_RADIUS, RING_DEPTH)
cutout = s3d.extrude("Gap cutter", s3d.rect(20.0, 2 * OUTER_RADIUS * math.sin(math.radians(GAP_ANGLE / 2))), RING_DEPTH + 2)
cutout = s3d.at(cutout, x=35.0, z=-1.0)
s3d.cut(ring, cutout)
frames = s3d.ring(2, LUG_RADIAL_CENTER, start=GAP_ANGLE / 2, angle=360-GAP_ANGLE)
lugs = s3d.at(s3d.cylinder("Lug", 2 * LUG_OUTER_RADIUS, LUG_DEPTH), on=frames)
s3d.join(ring, lugs)
s3d.hole(ring, 2 * LUG_HOLE_RADIUS, on=frames)
