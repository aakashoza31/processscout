import sand3d as s3d

TROUGH_LENGTH = 80.0
TROUGH_WIDTH = 40.0
TROUGH_HEIGHT = 30.0
WALL_THICKNESS = 3.0
POCKET_WIDTH = 20.0
POCKET_LENGTH = 60.0
POCKET_DEPTH = 8.0
BOTTOM_CHAMFER = 2.0

trough = s3d.box("Trough", TROUGH_LENGTH, TROUGH_WIDTH, TROUGH_HEIGHT)
s3d.chamfer(trough, BOTTOM_CHAMFER, edges="bottom")
s3d.pocket(trough, s3d.rect(TROUGH_WIDTH - 2 * WALL_THICKNESS, TROUGH_HEIGHT - WALL_THICKNESS), depth=TROUGH_HEIGHT - WALL_THICKNESS, on=trough.face("top"))
s3d.pocket(trough, s3d.rect(POCKET_WIDTH, POCKET_LENGTH), depth=POCKET_DEPTH, on=trough.face("bottom"))