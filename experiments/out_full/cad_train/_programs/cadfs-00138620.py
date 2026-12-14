import sand3d as s3d
import math

HALF_WIDTH = 20.0
EXTRUSION_DEPTH = 1500.0
CHAMFER_WIDTH = 53.0
CHAMFER_ANGLE = 20.0

LOWER_HALF_WIDTH = HALF_WIDTH - CHAMFER_WIDTH * math.tan(math.radians(CHAMFER_ANGLE))

upper = s3d.extrude("upper", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH), EXTRUSION_DEPTH - CHAMFER_WIDTH)
lower = s3d.extrude("chamfered_end", s3d.rect(2 * HALF_WIDTH, 2 * HALF_WIDTH), CHAMFER_WIDTH, taper=CHAMFER_ANGLE)
s3d.at(lower, z=EXTRUSION_DEPTH - CHAMFER_WIDTH)
s3d.join(upper, lower)
s3d.transform(upper, rx=180)