import sand3d as s3d
import math

OUTER_RADIUS_BOTTOM = 45.0
OUTER_RADIUS_TOP = 40.0
INNER_RADIUS = 10.0
THICKNESS = 12.0
SLOT_LENGTH = 12.0
SLOT_WIDTH = 3.0
SLOT_COUNT = 12
SLOT_MID_RADIUS = (OUTER_RADIUS_BOTTOM + OUTER_RADIUS_TOP) / 2.0
CHAMFER_DISTANCE = 0.5
RIB_RADIUS = INNER_RADIUS + 5.0
RIB_THICKNESS = 1.0
RIB_HEIGHT = THICKNESS * 0.8

plate = s3d.extrude("Tapered slotted ring", s3d.circle(OUTER_RADIUS_BOTTOM * 2), THICKNESS, taper=math.degrees(math.atan((OUTER_RADIUS_BOTTOM - OUTER_RADIUS_TOP) / THICKNESS)))
s3d.hole(plate, INNER_RADIUS * 2)
slot = s3d.extrude("slot cutter", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), THICKNESS + 0.1)
slots = s3d.at(slot, on=s3d.ring(SLOT_COUNT, SLOT_MID_RADIUS))
s3d.cut(plate, slots)
rib = s3d.tube("inner rib", RIB_RADIUS * 2, (RIB_RADIUS - RIB_THICKNESS) * 2, RIB_HEIGHT)
rib = s3d.at(rib, z=(THICKNESS - RIB_HEIGHT) / 2.0)
s3d.join(plate, rib)
s3d.chamfer(plate, CHAMFER_DISTANCE, angle=1.0)