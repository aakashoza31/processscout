import sand3d as s3d
import math

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
SLOT_WIDTH = 6.0
HOLE_DIA = 5.0
COUNTERSINK_DIA = 10.0
COUNTERSINK_ANGLE = 90.0
FLANGE_LENGTH = 30.0
FLANGE_WIDTH = 15.0
FLANGE_THICKNESS = 8.0
FLANGE_ANGLE = 45.0
CHAMFER_SIZE = 0.8

slot_length = ARM_LENGTH - 20.0
z_shift = (FLANGE_LENGTH * math.sin(math.radians(FLANGE_ANGLE)) + FLANGE_THICKNESS * math.cos(math.radians(FLANGE_ANGLE))) / 2 - ARM_THICKNESS / 2
y_shift = (ARM_WIDTH + FLANGE_WIDTH) / 2

lever = s3d.extrude("Lever", s3d.rect(ARM_LENGTH, ARM_WIDTH, chamfer=CHAMFER_SIZE), ARM_THICKNESS)
lever = s3d.at(lever, y=-y_shift, z=z_shift)
s3d.hole(lever, HOLE_DIA, on=(0, -y_shift), csk=(COUNTERSINK_DIA, COUNTERSINK_ANGLE))
slot = s3d.extrude("Slot_Cutter", s3d.rect(slot_length, SLOT_WIDTH), 30.0, both=True)
slot = s3d.at(slot, y=-y_shift, z=z_shift + ARM_THICKNESS / 2)
s3d.cut(lever, slot)
flange = s3d.extrude("Flange", s3d.rect(FLANGE_LENGTH, FLANGE_WIDTH), FLANGE_THICKNESS, both=True)
flange = s3d.at(flange, y=ARM_WIDTH / 2 + FLANGE_WIDTH / 2 - y_shift, z=z_shift + ARM_THICKNESS / 2, ry=FLANGE_ANGLE)
s3d.join(lever, flange)