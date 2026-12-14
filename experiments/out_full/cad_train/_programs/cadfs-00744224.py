import sand3d as s3d
import math

OUTER_RADIUS = 6.75
OPENING_RADIUS = 5.5
HUB_RADIUS = 1.5
THICKNESS = 5
OPENING_COUNT = 5
OPENING_ANGLE = 25
FIRST_OPENING_ANGLE = 18
CUTTER_EXTENSION = 1

wheel = s3d.cylinder("Wheel", 2 * OUTER_RADIUS, THICKNESS)
opening_profile = s3d.poly([
    (OPENING_RADIUS * math.cos(math.radians(FIRST_OPENING_ANGLE)), OPENING_RADIUS * math.sin(math.radians(FIRST_OPENING_ANGLE))),
    s3d.arc(center=(0, 0), r=OPENING_RADIUS, start=FIRST_OPENING_ANGLE, end=FIRST_OPENING_ANGLE + OPENING_ANGLE),
    (HUB_RADIUS * math.cos(math.radians(FIRST_OPENING_ANGLE + OPENING_ANGLE)), HUB_RADIUS * math.sin(math.radians(FIRST_OPENING_ANGLE + OPENING_ANGLE))),
    s3d.arc(center=(0, 0), r=HUB_RADIUS, start=FIRST_OPENING_ANGLE + OPENING_ANGLE, end=FIRST_OPENING_ANGLE),
])
cutter = s3d.extrude("Opening cutter", opening_profile, THICKNESS + 2 * CUTTER_EXTENSION)
cutter = s3d.at(cutter, z=-CUTTER_EXTENSION)
cutters = s3d.at(cutter, on=s3d.ring(OPENING_COUNT, 0, start=0))
s3d.cut(wheel, cutters)