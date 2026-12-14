import sand3d as s3d
import math

GEAR_OUTER_RADIUS = 40
GEAR_BORE_DIAMETER = 10
GEAR_THICKNESS = 20
CONE_DRAFT_ANGLE = 10
FILLET_RADIUS = 2
SLOT_WIDTH = 4
SLOT_LENGTH = 6
SLOT_COUNT = 6
SLOT_RADIUS = GEAR_OUTER_RADIUS - SLOT_WIDTH - 1
SLOT_ANGLE = 360 / SLOT_COUNT
KEY_CUT_DEPTH = 3

part = s3d.extrude("Gear", s3d.circle(2 * GEAR_OUTER_RADIUS), GEAR_THICKNESS, taper=-CONE_DRAFT_ANGLE)
s3d.hole(part, GEAR_BORE_DIAMETER)
s3d.fillet(part, FILLET_RADIUS, edges="top bottom")
slot_tool = s3d.extrude("slot", s3d.rect(SLOT_WIDTH, SLOT_LENGTH), KEY_CUT_DEPTH + FILLET_RADIUS)
slot_frames = s3d.ring(SLOT_COUNT, SLOT_RADIUS, angle=SLOT_ANGLE).move(z=GEAR_THICKNESS - KEY_CUT_DEPTH)
s3d.cut(part, s3d.at(slot_tool, on=slot_frames))