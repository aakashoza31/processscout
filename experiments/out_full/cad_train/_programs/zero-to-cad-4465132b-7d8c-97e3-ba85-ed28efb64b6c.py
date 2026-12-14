import sand3d as s3d

ARM_LENGTH = 80.0
ARM_WIDTH = 20.0
ARM_THICKNESS = 12.0
RIB_HEIGHT = 4.0
RIB_RADIUS = 6.0
FILLET_RADIUS = 1.0
HOLE_DIAMETER = 6.0
COUNTERBORE_DIAMETER = 12.0
COUNTERBORE_DEPTH = 5.0
CHAMFER_DISTANCE = 0.8
HOLE_POSITION = 45.0

arm_frame = s3d.Frame((-ARM_LENGTH / 2, 0, ARM_THICKNESS / 2), normal=(1, 0, 0), up=(0, 0, 1))
arm = s3d.extrude("Arm", s3d.rect(ARM_WIDTH, ARM_THICKNESS), ARM_LENGTH, on=arm_frame)
arm = s3d.chamfer(arm, CHAMFER_DISTANCE, edges="side")
arm = s3d.fillet(arm, FILLET_RADIUS, edges="top")
rib = s3d.cylinder("Rib", 2 * RIB_RADIUS, RIB_HEIGHT)
rib = s3d.at(rib, z=ARM_THICKNESS)
s3d.join(arm, rib)
