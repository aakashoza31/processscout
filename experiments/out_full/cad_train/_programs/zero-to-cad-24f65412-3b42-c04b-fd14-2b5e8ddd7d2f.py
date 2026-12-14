import sand3d as s3d
OUTER_RADIUS = 45.0
INNER_RADIUS = 30.0
THICKNESS = 8.0
BOSS_RADIUS = 10.0
BOSS_HEIGHT = 5.0
RIM_CHAMFER = 2.0
MOUNT_HOLE_DIA = 4.0
MOUNT_HOLE_CBORE_DIA = 6.0
MOUNT_HOLE_CBORE_DEPTH = 3.0
MOUNT_HOLE_COUNT = 4
MOUNT_HOLE_CIRCLE_RADIUS = 37.5
body = s3d.extrude("body", s3d.circle(90), THICKNESS)
s3d.pocket(body, s3d.circle(60), depth=BOSS_HEIGHT, on=body.face("bottom"))
s3d.pocket(body, s3d.circle(20), depth=THICKNESS-BOSS_HEIGHT, on=body.face("top"))
s3d.hole(body, MOUNT_HOLE_DIA, on=s3d.ring(MOUNT_HOLE_COUNT, MOUNT_HOLE_CIRCLE_RADIUS), cbore=(MOUNT_HOLE_CBORE_DIA, MOUNT_HOLE_CBORE_DEPTH))
s3d.chamfer(body, RIM_CHAMFER, edges="top")