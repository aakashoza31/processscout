import sand3d as s3d
import math
RADIUS = 1.575
EXTRUSION_DEPTH = 200.0
OFFSET_DISTANCE = 25.0
CHAMFER_WIDTH = 17.0
CHAMFER_ANGLE = 5.0
BOTTOM_RADIUS = RADIUS - CHAMFER_WIDTH * math.tan(math.radians(CHAMFER_ANGLE))
rod = s3d.extrude("ParametricChamferedRod", s3d.circle(2 * BOTTOM_RADIUS), CHAMFER_WIDTH, taper=-CHAMFER_ANGLE)
upper = s3d.at(s3d.cylinder("upper", 2 * RADIUS, EXTRUSION_DEPTH - CHAMFER_WIDTH), z=CHAMFER_WIDTH)
s3d.join(rod, upper)