import sand3d as s3d

ARM_LENGTH = 80.0
ARM_THICKNESS = 8.0
ARM_WIDTH = 30.0
SLOT_WIDTH = 6.0
SLOT_HEIGHT = 20.0
PIVOT_HOLE_DIAMETER = 5.0
RIB_HEIGHT = 4.0
RIB_THICKNESS = 2.0
RIB_SPACING = 8.0
RIB_DEPTH = 4.0
CHAMFER_DISTANCE = 0.5

arm = s3d.at(s3d.extrude("Arm", s3d.rect(ARM_LENGTH, ARM_THICKNESS), ARM_WIDTH), y=1, z=RIB_DEPTH)
slot = s3d.at(s3d.box("slot", SLOT_HEIGHT, ARM_THICKNESS / 2, SLOT_WIDTH), x=0, y=3, z=ARM_WIDTH / 2 + RIB_DEPTH - SLOT_WIDTH / 2)
s3d.cut(arm, slot)
s3d.hole(arm, PIVOT_HOLE_DIAMETER, on=arm.face("top").move(y=1))
ribs = s3d.at(s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_DEPTH), on=s3d.grid(7, 1, RIB_SPACING).move(x=-6, y=-3))
s3d.join(arm, ribs)
s3d.chamfer(arm, CHAMFER_DISTANCE, angle=30)