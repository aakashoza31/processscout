import sand3d as s3d
import math

RADIUS = 3.2
HEIGHT = 1.9
FILLET_RADIUS = 2.0
TOP_RADIUS = RADIUS - FILLET_RADIUS
ARC_CENTER_Z = HEIGHT - FILLET_RADIUS
START_ANGLE = math.degrees(math.asin(-ARC_CENTER_Z / FILLET_RADIUS))

profile = s3d.poly([(0, 0), (RADIUS, 0), s3d.arc(center=(TOP_RADIUS, ARC_CENTER_Z), r=FILLET_RADIUS, start=START_ANGLE, end=90), (0, HEIGHT)])
disk = s3d.revolve("FilletedDisk", profile)
