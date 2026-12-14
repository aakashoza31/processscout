import sand3d as s3d

OUTER_DIAMETER = 60.0
CAP_HEIGHT = 30.0
WALL_THICKNESS = 5.0
CENTRAL_HOLE_DIAMETER = 20.0
GROOVE_WIDTH = 8.0
GROOVE_DEPTH = 3.0
CORNER_RADIUS = 2.0
CHAMFER_LENGTH = 1.0
MOUNT_HOLE_DIAMETER = 5.0
MOUNT_HOLE_SPACING = 30.0
RIB_THICKNESS = 2.0
RIB_HEIGHT = 8.0
RIB_WIDTH = 10.0

body = s3d.cylinder("cap", OUTER_DIAMETER, CAP_HEIGHT)
s3d.hole(body, CENTRAL_HOLE_DIAMETER)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.grid(2, 1, MOUNT_HOLE_SPACING))
cavity = s3d.cylinder("cavity", OUTER_DIAMETER - 2 * WALL_THICKNESS, CAP_HEIGHT - 2 * WALL_THICKNESS)
cavity = s3d.at(cavity, z=WALL_THICKNESS)
s3d.cut(body, cavity)
groove = s3d.cylinder("groove", CENTRAL_HOLE_DIAMETER + 2 * GROOVE_WIDTH, GROOVE_DEPTH)
groove = s3d.at(groove, z=CAP_HEIGHT - GROOVE_DEPTH)
s3d.cut(body, groove)
rib = s3d.box("rib", RIB_THICKNESS, RIB_HEIGHT, RIB_WIDTH)
rib = s3d.at(rib, x=OUTER_DIAMETER / 2 - WALL_THICKNESS / 2 - RIB_THICKNESS / 2)
s3d.join(body, rib)
s3d.chamfer(body, min(CHAMFER_LENGTH, CORNER_RADIUS) / 2, angle=30)
