import sand3d as s3d
import math

OUTER_RADIUS = 3.65
PART_HEIGHT = 2.5
HOLE_DIAMETER = 3.0
COUNTERSINK_DIAMETER = 6.0
COUNTERSINK_ANGLE = 90.0

countersink_depth = (COUNTERSINK_DIAMETER / 2 - HOLE_DIAMETER / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))
ring = s3d.revolve("Countersunk ring", [(0, 0), (OUTER_RADIUS, 0), (OUTER_RADIUS, PART_HEIGHT), (COUNTERSINK_DIAMETER / 2, PART_HEIGHT), (HOLE_DIAMETER / 2, PART_HEIGHT - countersink_depth), (HOLE_DIAMETER / 2, 0)])