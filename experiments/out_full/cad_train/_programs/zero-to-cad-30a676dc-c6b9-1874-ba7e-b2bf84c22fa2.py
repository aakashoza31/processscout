import sand3d as s3d
import math

OUTER_DIA = 80
WALL_THICK = 5
INNER_DIA = OUTER_DIA - 2 * WALL_THICK
BODY_LEN = 40
FLANGE_THK = 4
FLANGE_LEN = 12
SOCKET_DIA = 12
COUNTERSINK_ANGLE = 90
FILLET_RAD = 2
CHAMFER_DIST = 1
RIB_WIDTH = 6
RIB_HEIGHT = 5
RIB_SPACING = 12
CSK_DEPTH = (SOCKET_DIA / 2) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

body = s3d.cylinder("Body", OUTER_DIA, BODY_LEN + FLANGE_LEN)
cavity = s3d.at(s3d.cylinder("Cavity", INNER_DIA, BODY_LEN + FLANGE_LEN - 2 * WALL_THICK), z=WALL_THICK)
s3d.cut(body, cavity)
flange = s3d.at(s3d.tube("Flange", OUTER_DIA + 2 * FLANGE_THK, OUTER_DIA, FLANGE_LEN), z=BODY_LEN)
s3d.join(body, flange)
s3d.hole(body, SOCKET_DIA, csk=(SOCKET_DIA + 2 * CSK_DEPTH, COUNTERSINK_ANGLE), on=body.face("top"))
rib_x = OUTER_DIA / 2 - WALL_THICK - RIB_WIDTH / 2
ribs = s3d.at(s3d.box("Rib", RIB_WIDTH, RIB_HEIGHT, BODY_LEN), on=s3d.grid(2, 1, rib_x * 2), z=WALL_THICK)
s3d.join(body, ribs)
s3d.fillet(body, FILLET_RAD, edges="top")