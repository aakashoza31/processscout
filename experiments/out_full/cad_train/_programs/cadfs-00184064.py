import sand3d as s3d
import math

OUTER_DIAMETER = 20.0
HUB_HOLE_DIAMETER = 3.0
THICKNESS = 2.0
SLOT_INNER_RADIUS = 3.0
SLOT_OUTER_RADIUS = 7.15
SLOT_COUNT = 10
SLOT_INNER_HALF_ANGLE = 7.0
SLOT_OUTER_HALF_ANGLE = 12.0
EDGE_RADIUS = 0.18

wheel = s3d.cylinder("wheel", OUTER_DIAMETER, THICKNESS)
s3d.hole(wheel, HUB_HOLE_DIAMETER)
slot_profile = s3d.poly([
    (SLOT_INNER_RADIUS * math.cos(math.radians(-SLOT_INNER_HALF_ANGLE)), SLOT_INNER_RADIUS * math.sin(math.radians(-SLOT_INNER_HALF_ANGLE))),
    (SLOT_INNER_RADIUS * math.cos(math.radians(SLOT_INNER_HALF_ANGLE)), SLOT_INNER_RADIUS * math.sin(math.radians(SLOT_INNER_HALF_ANGLE))),
    (SLOT_OUTER_RADIUS * math.cos(math.radians(SLOT_OUTER_HALF_ANGLE)), SLOT_OUTER_RADIUS * math.sin(math.radians(SLOT_OUTER_HALF_ANGLE))),
    (SLOT_OUTER_RADIUS * math.cos(math.radians(-SLOT_OUTER_HALF_ANGLE)), SLOT_OUTER_RADIUS * math.sin(math.radians(-SLOT_OUTER_HALF_ANGLE))),
])
slot_tool = s3d.extrude("slot_tool", slot_profile, THICKNESS + 2.0, both=True)
slots = s3d.at(slot_tool, on=s3d.ring(SLOT_COUNT, 0))
s3d.cut(wheel, slots)
s3d.fillet(wheel, EDGE_RADIUS)
