import sand3d as s3d

ARM_LENGTH = 80.0
OUTER_DIAMETER = 30.0
WALL_THICKNESS = 2.0
SOCKET_LENGTH = 15.0
SOCKET_DIAMETER = 12.0
SOCKET_CHAMFER = 0.5
HEX_WIDTH = 10.0
BEVEL_ANGLE = 30.0
RIB_WIDTH = 2.0
RIB_HEIGHT = 3.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_OFFSET = 10.0

outer_radius = OUTER_DIAMETER / 2
inner_radius = outer_radius - WALL_THICKNESS
arm = s3d.at(s3d.tube("Outer tube", OUTER_DIAMETER, inner_radius * 2, ARM_LENGTH), z=ARM_LENGTH / 2)
rib = s3d.at(s3d.box("Longitudinal rib", RIB_WIDTH, RIB_HEIGHT, ARM_LENGTH), x=outer_radius - RIB_HEIGHT / 2, y=-RIB_HEIGHT / 2)
s3d.join(arm, rib)