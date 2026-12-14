import sand3d as s3d
import math

OUTER_RADIUS = 40.0
INNER_RADIUS = 30.0
GEAR_HEIGHT = 15.0
TOOTH_COUNT = 30
TOOTH_PITCH = 360.0 / TOOTH_COUNT
TOOTH_DEPTH = 5.0
TOOTH_WIDTH_ANGLE = TOOTH_PITCH * 0.6
COUNTERBORE_SLOT_COUNT = 8
SLOT_WIDTH = 3.0
SLOT_LENGTH = 12.0
COUNTERBORE_DIAMETER = 4.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_DIST = 0.5

gear = s3d.tube("Gear", OUTER_RADIUS * 2, INNER_RADIUS * 2, GEAR_HEIGHT)
s3d.chamfer(gear, CHAMFER_DIST, angle=30)
tooth_profile = s3d.poly([(0, -INNER_RADIUS * math.tan(math.radians(TOOTH_WIDTH_ANGLE / 2))), (TOOTH_DEPTH, 0), (0, INNER_RADIUS * math.tan(math.radians(TOOTH_WIDTH_ANGLE / 2)))])
tooth_tool = s3d.extrude("Tooth cut", tooth_profile, GEAR_HEIGHT + 2)
tooth_tool = s3d.at(tooth_tool, z=-1)
s3d.cut(gear, s3d.at(tooth_tool, on=s3d.ring(TOOTH_COUNT, INNER_RADIUS)))
slot = s3d.extrude("Slot cut", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), GEAR_HEIGHT + 2)
slot = s3d.at(slot, z=-1)
slot = s3d.at(slot, on=s3d.ring(COUNTERBORE_SLOT_COUNT, (INNER_RADIUS + OUTER_RADIUS) / 2))
s3d.cut(gear, slot)
