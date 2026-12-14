import sand3d as s3d

OUTER_RADIUS = 30
HEIGHT = 15
CHAMFER = 1.5
CENTRAL_HOLE_DIA = 10
NOTCH_WIDTH = 6
NOTCH_DEPTH = 4
MOUNT_RADIUS = 20
MOUNT_HOLE_DIA = 3
MOUNT_COUNT = 6

body = s3d.extrude("Socket", s3d.polygon(6, OUTER_RADIUS), HEIGHT)
s3d.chamfer(body, CHAMFER, edges="side")
s3d.hole(body, CENTRAL_HOLE_DIA)