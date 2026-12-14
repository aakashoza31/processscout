import sand3d as s3d
import math

PLATE_HALF_WIDTH = 10.0
PLATE_HALF_LENGTH = 25.0
THICKNESS = 2.0
PAD_RADIUS = 5.0
PAD_OFFSET = 28.28
ARM_INNER = 2.47
ARM_OUTER = 30.76
HOLE_DIAMETER = 3.5
COUNTERBORE_DIAMETER = 4.0
COUNTERBORE_DEPTH = 1.0
SLOT_WIDTH = 1.5
SLOT_LENGTH = 6.0
SLOT_X = 7.0
SLOT_Y = 20.0
PAD_CENTRE_RADIUS = PAD_OFFSET * math.sqrt(2)

part = s3d.extrude("plate", s3d.rect(2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_LENGTH), THICKNESS)
arm = s3d.extrude("arm", s3d.poly([(ARM_INNER, ARM_INNER), (ARM_OUTER, ARM_OUTER - 4.95), (ARM_OUTER - 4.95, ARM_OUTER), (-ARM_INNER, -ARM_INNER)]), THICKNESS)
arm_x = s3d.transform(s3d.copy(arm), mirror="x")
arm_y = s3d.transform(s3d.copy(arm), mirror="y")
arm_xy = s3d.transform(s3d.copy(arm), mirror="x")
arm_xy = s3d.transform(arm_xy, mirror="y")
s3d.join(part, arm, arm_x, arm_y, arm_xy)
pads = s3d.at(s3d.cylinder("pad", 2 * PAD_RADIUS, THICKNESS), on=s3d.ring(4, PAD_CENTRE_RADIUS, start=45))
s3d.join(part, pads)
s3d.hole(part, HOLE_DIAMETER, cbore=(COUNTERBORE_DIAMETER, COUNTERBORE_DEPTH), on=s3d.ring(4, PAD_CENTRE_RADIUS, start=45))
slots = s3d.at(s3d.box("slot", SLOT_WIDTH, SLOT_LENGTH, THICKNESS + 2), on=s3d.grid(2, 2, 2 * SLOT_X, 2 * SLOT_Y))
s3d.cut(part, slots)