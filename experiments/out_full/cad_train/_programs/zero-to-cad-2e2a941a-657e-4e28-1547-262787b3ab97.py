import sand3d as s3d
OUTER_DIAMETER = 80.0
HUB_DIAMETER = 30.0
PULLEY_WIDTH = 10.0
GROOVE_WIDTH = 6.0
GROOVE_DEPTH = 3.0
MOUNT_HOLE_DIAMETER = 4.0
COUNTERBORE_DIAMETER = 8.0
COUNTERBORE_DEPTH = 2.0
MOUNT_HOLE_OFFSET_RADIUS = HUB_DIAMETER / 2 + 5.0
CHAMFER_DISTANCE = 0.5
body = s3d.extrude("Pulley", s3d.circle(OUTER_DIAMETER), PULLEY_WIDTH)
body = s3d.hole(body, HUB_DIAMETER, depth=PULLEY_WIDTH)
groove = s3d.tube("Circumferential groove cutter", OUTER_DIAMETER, OUTER_DIAMETER - 2 * GROOVE_DEPTH, GROOVE_WIDTH)
groove = s3d.at(groove, z=(PULLEY_WIDTH - GROOVE_WIDTH) / 2)
body = s3d.cut(body, groove)
s3d.hole(body, MOUNT_HOLE_DIAMETER, on=s3d.ring(2, MOUNT_HOLE_OFFSET_RADIUS, start=0, angle=180), depth=PULLEY_WIDTH)
s3d.hole(body, COUNTERBORE_DIAMETER, on=s3d.ring(2, MOUNT_HOLE_OFFSET_RADIUS, start=0, angle=180), depth=COUNTERBORE_DEPTH)
s3d.chamfer(body, CHAMFER_DISTANCE, edges="top")