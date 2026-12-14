import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 10.0
SLOT_LENGTH = 30.0
SLOT_WIDTH = 5.0
SLOT_FILLET_RADIUS = 2.0
HOLE_DIAMETER = 6.0
HOLE_OFFSET = 10.0
RIB_WIDTH = 12.0
RIB_HEIGHT = 8.0
RIB_DEPTH = 2.0
CHAMFER_DISTANCE = 0.5

arm = s3d.extrude("Arm", s3d.rect(ARM_LENGTH, ARM_WIDTH), ARM_THICKNESS)
slot_tool = s3d.extrude("Slot tool", s3d.rect(SLOT_LENGTH, SLOT_WIDTH), ARM_THICKNESS)
arm = s3d.cut(arm, slot_tool)
s3d.fillet(arm, SLOT_FILLET_RADIUS, edges="top")
s3d.hole(arm, HOLE_DIAMETER, on=[(-ARM_LENGTH / 2 + HOLE_OFFSET, 0), (ARM_LENGTH / 2 - HOLE_OFFSET, 0)])
s3d.pocket(arm, s3d.rect(RIB_WIDTH, RIB_HEIGHT), depth=RIB_DEPTH / 2, on=arm.face("top"))
s3d.chamfer(arm, CHAMFER_DISTANCE, edges="top")