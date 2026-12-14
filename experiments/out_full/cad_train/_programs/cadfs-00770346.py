import sand3d as s3d
import math

OUTER_RADIUS = 6.0
HOLE_SIDE_OFFSET = 1.75
HOLE_RADIUS = 2.75
EXTRUSION_DEPTH = 2.0

hole_half_height = math.sqrt(HOLE_RADIUS ** 2 - HOLE_SIDE_OFFSET ** 2)
ring = s3d.extrude("ParametricRing", s3d.circle(OUTER_RADIUS * 2), EXTRUSION_DEPTH)
opening = s3d.extrude("opening", s3d.circle(HOLE_RADIUS * 2), EXTRUSION_DEPTH)
clip = s3d.box("clip", HOLE_SIDE_OFFSET * 2, HOLE_RADIUS * 2, EXTRUSION_DEPTH)
s3d.intersect(opening, clip)
s3d.cut(ring, opening)
