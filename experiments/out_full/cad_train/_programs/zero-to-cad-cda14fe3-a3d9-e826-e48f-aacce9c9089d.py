import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
SLOT_WIDTH = 6.0
SLOT_LENGTH = 20.0
SLOT_OFFSET = 25.0
BLIND_HOLE_DIAMETER = 4.0
BLIND_HOLE_DEPTH = 4.0
MOUNTING_HOLE_DIA = 5.0
MOUNTING_HOLE_OFFSET = 12.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_DEPTH = 6.0
RIB_SPACING = 20.0
RIB_COUNT = 3
SLOT_FILLET_RADIUS = 0.2

arm = s3d.box("Arm", ARM_LENGTH, ARM_WIDTH, ARM_THICKNESS)
ribs = s3d.at(s3d.box("Ribs", RIB_WIDTH, RIB_DEPTH, RIB_HEIGHT), on=s3d.grid(RIB_COUNT, 1, RIB_SPACING), z=-RIB_HEIGHT)
s3d.join(arm, ribs)
slot_center_x = -ARM_LENGTH / 2 + SLOT_OFFSET + SLOT_LENGTH / 2
slot = s3d.extrude("Slot cutter", s3d.rect(SLOT_LENGTH, SLOT_WIDTH, r=SLOT_FILLET_RADIUS), ARM_THICKNESS * 3, on=s3d.Frame((slot_center_x, 0, -ARM_THICKNESS)))
s3d.cut(arm, slot)
mounting_y = ARM_WIDTH / 2 - MOUNTING_HOLE_OFFSET
mounting_x = ARM_LENGTH / 2 - MOUNTING_HOLE_OFFSET
s3d.hole(arm, MOUNTING_HOLE_DIA, on=s3d.grid(2, 1, 2 * mounting_x).move(y=mounting_y))