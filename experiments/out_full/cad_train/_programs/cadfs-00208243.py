import sand3d as s3d
import math
LARGE_RADIUS = 150
LENGTH = 150
HOLE_RADIUS = 9
CHAMFER_ANGLE = 30.9
SMALL_RADIUS = LARGE_RADIUS - LENGTH * math.tan(math.radians(CHAMFER_ANGLE))
OUTER = s3d.revolve("Chamfered hollow cone", [(HOLE_RADIUS, 0), (SMALL_RADIUS, 0), (LARGE_RADIUS, LENGTH), (HOLE_RADIUS, LENGTH)])