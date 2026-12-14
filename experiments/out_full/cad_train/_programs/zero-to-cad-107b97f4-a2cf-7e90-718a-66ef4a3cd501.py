import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
SPLIT_GAP = 2.0
CYLINDER_DIAMETER = 10.0
PIVOT_HOLE_DIAMETER = 8.0
PIVOT_HOLE_OFFSET = 10.0
RIB_WIDTH = 4.0
RIB_HEIGHT = 3.0
RIB_SPACING = 20.0
CHAMFER_DISTANCE = 0.5

arm = s3d.box("arm", ARM_WIDTH, ARM_THICKNESS, ARM_LENGTH)
s3d.hole(arm, CYLINDER_DIAMETER, on=s3d.grid(1, 2, 0, ARM_WIDTH / 2))
s3d.pocket(arm, s3d.rect(SPLIT_GAP, ARM_THICKNESS), depth=ARM_THICKNESS / 4, on=arm.face("top"))
rib_length = ARM_LENGTH - 2 * RIB_SPACING
rib_bottom = ARM_THICKNESS / 2 + RIB_HEIGHT / 2
ribs = s3d.at(s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, rib_length), on=s3d.grid(2, 1, ARM_WIDTH - RIB_WIDTH), z=rib_bottom)
s3d.join(arm, ribs)
s3d.chamfer(arm, CHAMFER_DISTANCE)