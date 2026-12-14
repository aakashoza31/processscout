import sand3d as s3d
import math

BODY_RADIUS = 6.75
BODY_HEIGHT = 8.0
BASE_OFFSET = 25.0
HUB_RADIUS = 1.5
SLOT_OUTER_RADIUS = 5.5
SLOT_COUNT = 6
SLOT_ANGLE = 30.0

half_angle = math.radians(SLOT_ANGLE / 2)
outer_x = SLOT_OUTER_RADIUS * math.cos(half_angle)
outer_y = SLOT_OUTER_RADIUS * math.sin(half_angle)
inner_x = HUB_RADIUS * math.cos(half_angle)
inner_y = HUB_RADIUS * math.sin(half_angle)
body = s3d.cylinder("Body", BODY_RADIUS * 2, BODY_HEIGHT)
slot_profile = s3d.poly([
    (outer_x, -outer_y),
    s3d.arc(center=(0, 0), r=SLOT_OUTER_RADIUS, start=-SLOT_ANGLE / 2, end=SLOT_ANGLE / 2),
    (inner_x, inner_y),
    s3d.arc(center=(0, 0), r=HUB_RADIUS, start=SLOT_ANGLE / 2, end=360 - SLOT_ANGLE / 2),
])
slot_tool = s3d.extrude("Slot cutter", slot_profile, BODY_HEIGHT)
s3d.cut(body, s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, 0)))