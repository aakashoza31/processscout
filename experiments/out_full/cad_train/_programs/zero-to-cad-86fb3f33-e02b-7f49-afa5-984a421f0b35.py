import sand3d as s3d

LONG_LEG_LEN = 70.0
SHORT_LEG_LEN = 30.0
LEG_PLAN_WIDTH = 15.0
THICKNESS = 5.0
RIB_LENGTH = 25.0
RIB_HEIGHT = 8.0
RIB_THICKNESS = 3.0
CLEARANCE_HOLE_DIA = 6.0
CLEARANCE_OFFSET_X = 20.0
CLEARANCE_OFFSET_Y = 10.0
MOUNT_HOLE_DIA = 4.0
MOUNT_SPACING = 30.0
MOUNT_HOLE_COUNT = 2
MOUNT_OFFSET_X = 15.0
CHAMFER_DIST = 1.0

horizontal = s3d.at(s3d.box("Horizontal leg", LONG_LEG_LEN, LEG_PLAN_WIDTH, THICKNESS), x=LONG_LEG_LEN / 2, y=LEG_PLAN_WIDTH / 2, z=-THICKNESS / 2)
vertical = s3d.at(s3d.box("Vertical leg", LEG_PLAN_WIDTH, SHORT_LEG_LEN, THICKNESS), x=LEG_PLAN_WIDTH / 2, y=SHORT_LEG_LEN / 2, z=-THICKNESS / 2)
s3d.join(horizontal, vertical)
rib = s3d.extrude("Rib", s3d.poly([(0, 0), (RIB_LENGTH, 0), (0, RIB_HEIGHT)]), RIB_THICKNESS)
rib = s3d.at(rib, x=LEG_PLAN_WIDTH / 2, y=LEG_PLAN_WIDTH / 2, z=THICKNESS / 2)
s3d.join(horizontal, rib)
s3d.hole(horizontal, CLEARANCE_HOLE_DIA, on=(CLEARANCE_OFFSET_X, CLEARANCE_OFFSET_Y))
s3d.hole(horizontal, MOUNT_HOLE_DIA, on=s3d.grid(MOUNT_HOLE_COUNT, 1, MOUNT_SPACING).move(x=MOUNT_OFFSET_X, y=LEG_PLAN_WIDTH / 2))
s3d.chamfer(horizontal, CHAMFER_DIST, edges="side")
s3d.transform(horizontal, x=-LONG_LEG_LEN / 2, y=-SHORT_LEG_LEN / 2, z=THICKNESS / 2)