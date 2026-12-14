import sand3d as s3d
import math

RADIUS = 3.175
LENGTH = 52.197
CHAMFER_WIDTH = 2.54
CHAMFER_ANGLE_DEGREES = 45

axial_offset = CHAMFER_WIDTH / math.tan(math.radians(CHAMFER_ANGLE_DEGREES))
end_radius = RADIUS - CHAMFER_WIDTH
shaft = s3d.revolve("ChamferedCylinder", [(0, 0), (end_radius, 0), (RADIUS, axial_offset), (RADIUS, LENGTH - axial_offset), (end_radius, LENGTH), (0, LENGTH)])