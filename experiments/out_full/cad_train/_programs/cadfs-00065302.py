import sand3d as s3d
import math

HALF_WIDTH = 3
HALF_HEIGHT = math.sqrt(3)
PROFILE_RADIUS = 2 * HALF_HEIGHT
EXTRUSION_DEPTH = 14
CHAMFER_WIDTH = 0.5

body = s3d.at(s3d.extrude("Hexagonal prism", s3d.polygon(6, 2 * PROFILE_RADIUS), EXTRUSION_DEPTH - CHAMFER_WIDTH), rz=30)
cap = s3d.at(s3d.extrude("chamfer", s3d.polygon(6, 2 * PROFILE_RADIUS), CHAMFER_WIDTH, taper=math.degrees(math.atan((PROFILE_RADIUS * CHAMFER_WIDTH / (2 * HALF_WIDTH)) / CHAMFER_WIDTH))), z=EXTRUSION_DEPTH - CHAMFER_WIDTH, rz=30)
s3d.join(body, cap)