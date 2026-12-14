import sand3d as s3d
import math

CHUTE_LENGTH = 70.0
OUTER_RADIUS = 30.0
WALL_THICKNESS = 3.0
INNER_RADIUS = OUTER_RADIUS - WALL_THICKNESS
BOTTOM_CURVE_RADIUS = 5.0
FILLET_RADIUS = 2.0
CHAMFER_DEPTH = 1.0
TAP_HOLE_DIAMETER = 8.0

# The profile is the section through the wall, in radius and height.
chute_profile = s3d.poly([
    (OUTER_RADIUS, 0),
    (OUTER_RADIUS, CHUTE_LENGTH - FILLET_RADIUS),
    s3d.arc(center=(OUTER_RADIUS - FILLET_RADIUS, CHUTE_LENGTH - FILLET_RADIUS), r=FILLET_RADIUS, start=0, end=90),
    (INNER_RADIUS + FILLET_RADIUS, CHUTE_LENGTH),
    s3d.arc(center=(INNER_RADIUS + FILLET_RADIUS, CHUTE_LENGTH - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    s3d.arc(center=(57.0, CHUTE_LENGTH / 2), r=math.sqrt((INNER_RADIUS - 57.0) ** 2 + (CHUTE_LENGTH / 2) ** 2), start=math.degrees(math.atan2(CHUTE_LENGTH / 2, INNER_RADIUS - 57.0)), end=math.degrees(math.atan2(-CHUTE_LENGTH / 2, INNER_RADIUS - 57.0)) + 360),
])
chute = s3d.revolve("Chute", chute_profile)