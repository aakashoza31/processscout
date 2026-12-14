import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 10.0
SLOT_WIDTH = 4.0
SLOT_LENGTH = 20.0
HOLE_DIAMETER = 3.0
HOLE_SPACING = 15.0
HOLE_ROWS = 2
FILLET_RADIUS = 1.5
arm = s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_THICKNESS, r=FILLET_RADIUS), ARM_LENGTH)
s3d.pocket(arm, s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=FILLET_RADIUS), depth=ARM_THICKNESS + ARM_THICKNESS / 10, on=arm.face("top"))
hole_frames = [s3d.Frame((0, 0, ARM_LENGTH / 2 - HOLE_SPACING / 2), normal=(0, 1, 0), up=(0, 0, 1)), s3d.Frame((0, 0, ARM_LENGTH / 2 + HOLE_SPACING / 2), normal=(0, 1, 0), up=(0, 0, 1))]
s3d.hole(arm, HOLE_DIAMETER, on=hole_frames)