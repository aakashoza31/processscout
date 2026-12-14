import sand3d as s3d
import math

BODY_RADIUS = 4.85
BODY_LENGTH = 15.0
LOFT_START_RADIUS = 5.375
LOFT_LENGTH = 5.0
LOFT_END_RADIUS = 3.0

solid = s3d.cylinder("Solid", BODY_RADIUS * 2, BODY_LENGTH)
nose = s3d.at(s3d.extrude("nose", s3d.circle(LOFT_START_RADIUS * 2), LOFT_LENGTH, taper=math.degrees(math.atan((LOFT_START_RADIUS - LOFT_END_RADIUS) / LOFT_LENGTH))), z=BODY_LENGTH)
s3d.join(solid, nose)