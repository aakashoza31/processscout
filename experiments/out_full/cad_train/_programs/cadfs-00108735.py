import sand3d as s3d
import math

OUTER_RADIUS = 25.0
BODY_DEPTH = 35.0
RIM_THICKNESS = 3.0
NECK_ARC_RADIUS = 14.5
NECK_CENTER_Z = BODY_DEPTH / 2.0

spool = s3d.revolve("RevolvedSpool", [
    (0, 0),
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, RIM_THICKNESS),
    (OUTER_RADIUS - math.sqrt(NECK_ARC_RADIUS ** 2 - (6.0 - NECK_CENTER_Z) ** 2), 6.0),
    (OUTER_RADIUS - math.sqrt(NECK_ARC_RADIUS ** 2 - (10.0 - NECK_CENTER_Z) ** 2), 10.0),
    (OUTER_RADIUS - math.sqrt(NECK_ARC_RADIUS ** 2 - (14.0 - NECK_CENTER_Z) ** 2), 14.0),
    (OUTER_RADIUS - NECK_ARC_RADIUS, NECK_CENTER_Z),
    (OUTER_RADIUS - math.sqrt(NECK_ARC_RADIUS ** 2 - (21.0 - NECK_CENTER_Z) ** 2), 21.0),
    (OUTER_RADIUS - math.sqrt(NECK_ARC_RADIUS ** 2 - (25.0 - NECK_CENTER_Z) ** 2), 25.0),
    (OUTER_RADIUS - math.sqrt(NECK_ARC_RADIUS ** 2 - (29.0 - NECK_CENTER_Z) ** 2), 29.0),
    (OUTER_RADIUS, BODY_DEPTH - RIM_THICKNESS),
    (OUTER_RADIUS, BODY_DEPTH),
    (0, BODY_DEPTH),
])