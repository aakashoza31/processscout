import sand3d as s3d
import math

OUTER_RADIUS = 43.34
HOLE_DIAMETER = 25.4
DEPTH = 127
SEGMENT_COUNT = 128

TUBE = s3d.extrude("ParametricTube", s3d.circle(2 * OUTER_RADIUS), DEPTH)
s3d.hole(TUBE, HOLE_DIAMETER)