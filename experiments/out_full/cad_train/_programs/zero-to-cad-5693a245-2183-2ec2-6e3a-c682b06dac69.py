import sand3d as s3d

CAP_DIA = 50
CAP_HEIGHT = 30
WALL_THK = 3
SEAL_GROOVE_DIA = 30
SEAL_GROOVE_DEPTH = 4
MOUNT_HOLE_DIA = 6
COUNTERBORE_DIA = 10
COUNTERBORE_DEPTH = 4
CHAMFER = 1
RIB_WIDTH = 4
RIB_HEIGHT = 5
RIB_SPACING = 12
VENT_WIDTH = 10
VENT_LENGTH = 20
MOUNT_HOLE_OFFSET = 10

body = s3d.cylinder("Cap", CAP_DIA, CAP_HEIGHT)
s3d.hole(body, CAP_DIA - 2 * WALL_THK, depth=CAP_HEIGHT - WALL_THK, on=body.face("bottom"))
ribs = s3d.box("rib", RIB_WIDTH, RIB_HEIGHT, RIB_HEIGHT)
ribs = s3d.at(ribs, z=CAP_HEIGHT)
ribs = s3d.at(ribs, on=s3d.ring(int((CAP_DIA - 2 * WALL_THK) // RIB_SPACING), 0))
s3d.join(body, ribs)
s3d.chamfer(body, CHAMFER, edges="top", angle=30)