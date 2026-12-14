import sand3d as s3d
ARM_LENGTH = 80.0
ARM_WIDTH = 30.0
ARM_THICKNESS = 8.0
RIB_HEIGHT = 3.0
RIB_WIDTH = 6.0
RIB_SPACING = 12.0
SET_SCREW_DIAMETER = 3.0
BLIND_HOLE_DEPTH = 5.0
CHAMFER_SIZE = 0.5

arm = s3d.extrude("arm", s3d.rect(ARM_WIDTH, ARM_LENGTH, chamfer=CHAMFER_SIZE), ARM_THICKNESS)
rib_profile = s3d.rect(RIB_WIDTH, ARM_LENGTH - 2 * RIB_SPACING, chamfer=CHAMFER_SIZE)
ribs = [s3d.at(s3d.extrude("rib", rib_profile, RIB_HEIGHT), x=x, z=ARM_THICKNESS) for x in (-ARM_WIDTH / 2 + RIB_WIDTH / 2, -ARM_WIDTH / 2 + RIB_WIDTH / 2 + RIB_SPACING, -ARM_WIDTH / 2 + RIB_WIDTH / 2 + 2 * RIB_SPACING)]
s3d.join(arm, ribs)