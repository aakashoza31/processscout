import sand3d as s3d
import math

BODY_RADIUS = 25.4
BODY_HEIGHT = 25.4
FILLET_RADIUS = 19.05
CHAMFER_WIDTH = 6.35
CHAMFER_ANGLE = 25.0

chamfer_height = CHAMFER_WIDTH * math.tan(math.radians(CHAMFER_ANGLE))
chamfer_start_radius = BODY_RADIUS - CHAMFER_WIDTH
fillet_center_radius = BODY_RADIUS - FILLET_RADIUS
fillet_start_height = BODY_HEIGHT - FILLET_RADIUS
profile = s3d.poly([
    (0, 0),
    (chamfer_start_radius, 0),
    (BODY_RADIUS, chamfer_height),
    (BODY_RADIUS, fillet_start_height),
    s3d.arc(center=(fillet_center_radius, fillet_start_height), r=FILLET_RADIUS, start=0, end=90),
    (0, BODY_HEIGHT),
])
body = s3d.revolve("RevolvedChamferedFilletedBody", profile)