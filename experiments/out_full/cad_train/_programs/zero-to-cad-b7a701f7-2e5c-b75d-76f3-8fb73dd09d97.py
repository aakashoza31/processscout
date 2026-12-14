import sand3d as s3d

LEG_LENGTH = 80.0
LEG_WIDTH = 30.0
THICKNESS = 8.0
FLANGE_WIDTH = 25.0
RIB_THICKNESS = 4.0
RIB_HEIGHT = 6.0
MOUNT_HOLE_DIA = 5.0
MOUNT_HOLE_OFFSET = 12.0
RHOMBUS_DIAG_H = 20.0
RHOMBUS_DIAG_V = 30.0
CENTER_HOLE_DIA = 6.0
CHAMFER_DIST = 1.0

bracket = s3d.extrude("bracket", s3d.rect(LEG_WIDTH, LEG_LENGTH), THICKNESS)
rhombus_profile = s3d.poly([(-RHOMBUS_DIAG_H / 2, 0), (0, RHOMBUS_DIAG_V / 2), (RHOMBUS_DIAG_H / 2, 0), (0, -RHOMBUS_DIAG_V / 2)])
rhombus_tool = s3d.at(s3d.extrude("rhombus_tool", rhombus_profile, 2 * THICKNESS), z=-THICKNESS / 2)
bracket = s3d.cut(bracket, rhombus_tool)
s3d.hole(bracket, MOUNT_HOLE_DIA, on=[(0, LEG_LENGTH / 2 - MOUNT_HOLE_OFFSET), (0, -LEG_LENGTH / 2 + MOUNT_HOLE_OFFSET)])
bracket = s3d.chamfer(bracket, CHAMFER_DIST)