import sand3d as s3d

LEG_LENGTH = 70.0
LEG_WIDTH = 20.0
THICKNESS = 8.0
FLANGE_LENGTH = 15.0
CHAMFER_DIST = 3.0
HOLE_DIAMETER = 4.0
CBORE_DIAMETER = 7.0
CBORE_DEPTH = 5.0
HOLE_OFFSET = 6.0
MOUNT_DIAMETER = 3.0
MOUNT_START = 20.0
MOUNT_SPACING = 25.0
MOUNT_COUNT = 3

part = s3d.extrude("L_shape", s3d.poly([(-12.5, -35.0), (12.5, -35.0), (12.5, -15.0), (7.5, -15.0), (7.5, 35.0), (-12.5, 35.0)]), THICKNESS)
s3d.chamfer(part, CHAMFER_DIST, edges="side")
s3d.hole(part, HOLE_DIAMETER, on=(3.5, -29.0))
s3d.hole(part, CBORE_DIAMETER, depth=CBORE_DEPTH, on=(3.5, -29.0))
s3d.hole(part, MOUNT_DIAMETER, on=s3d.grid(1, MOUNT_COUNT, 0, MOUNT_SPACING).move(x=-2.5, y=-15.0))