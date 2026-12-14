import sand3d as s3d

ROD_DIAMETER = 20.0
ROD_LENGTH = 70.0
ARM_WIDTH = 40.0
ARM_THICKNESS = 10.0
SHELL_THICKNESS = 2.0
FILLET_RADIUS = 3.0
HOLE_DIAMETER = 6.0
MOUNT_HOLE_DIAMETER = 4.0
MOUNT_SPACING = 30.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 15.0
RIB_THICK = 2.0

body = s3d.cylinder("body", 2 * ARM_WIDTH, ARM_THICKNESS)
cavity = s3d.cylinder("cavity", 2 * (ARM_WIDTH - SHELL_THICKNESS), ARM_THICKNESS - 2 * SHELL_THICKNESS)
cavity = s3d.at(cavity, z=SHELL_THICKNESS)
s3d.cut(body, cavity)
s3d.at(body, z=ROD_LENGTH - ARM_THICKNESS)
s3d.fillet(body, FILLET_RADIUS, edges="all")
s3d.hole(body, HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=[s3d.Frame((-MOUNT_SPACING / 2, 0, 0)), s3d.Frame((MOUNT_SPACING / 2, 0, 0))])
rib = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_THICK)
rib = s3d.at(rib, z=ROD_LENGTH)
s3d.join(body, rib)