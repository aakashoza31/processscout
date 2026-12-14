import sand3d as s3d
import math
CHANNEL_LEN = 80.0
CHANNEL_WIDTH = 40.0
CHANNEL_HEIGHT = 20.0
WALL_THK = 2.0
FILLET_RADIUS = 1.5
CHAMFER_DIST = 0.5
SET_SCREW_DIA = 4.0
CSK_DIA = 8.0
CSK_ANGLE = 82.0
body = s3d.box("Channel", CHANNEL_LEN, CHANNEL_WIDTH, CHANNEL_HEIGHT)
s3d.pocket(body, s3d.rect(CHANNEL_WIDTH - 2 * WALL_THK, CHANNEL_HEIGHT - 2 * WALL_THK), depth=CHANNEL_HEIGHT - WALL_THK, on=body.face("top"))
s3d.fillet(body, FILLET_RADIUS, edges="side")
s3d.chamfer(body, CHAMFER_DIST, edges="top")
s3d.hole(body, SET_SCREW_DIA, on=s3d.Frame((CHANNEL_LEN / 4, CHANNEL_WIDTH / 2, CHANNEL_HEIGHT / 2), normal=(0, -1, 0)), depth=CHANNEL_WIDTH + 2 * (WALL_THK + 1), csk=(CSK_DIA, CSK_ANGLE))