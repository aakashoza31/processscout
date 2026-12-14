import sand3d as s3d
import math
OUTER_RADIUS = 50.8
POCKET_RADIUS = 42.5831
BORE_RADIUS = 16.51
MOUNT_HOLE_RADIUS = 2.9972
MOUNT_HOLE_OFFSET = 35.56
BODY_HEIGHT = 38.1
POCKET_DEPTH = 12.7
EDGE_CHAMFER = 1.27
body = s3d.cylinder("Body", OUTER_RADIUS * 2, BODY_HEIGHT)
s3d.pocket(body, s3d.circle(POCKET_RADIUS * 2), depth=POCKET_DEPTH, on=body.face("top"))
s3d.hole(body, BORE_RADIUS * 2)
s3d.hole(body, MOUNT_HOLE_RADIUS * 2, on=[(-MOUNT_HOLE_OFFSET, 0), (MOUNT_HOLE_OFFSET, 0)])
s3d.chamfer(body, EDGE_CHAMFER, edges="all", angle=30)