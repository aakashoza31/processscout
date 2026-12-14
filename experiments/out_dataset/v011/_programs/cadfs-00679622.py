import sand3d as s3d
import math

X_MIN = -43.21
X_MAX = 32.99
Y_MIN = -41.53
Y_MAX = 34.67
EXTRUSION_DEPTH = 25.4
CHAMFER_WIDTH = 25.4
CHAMFER_ANGLE_REGULAR = 45
CHAMFER_ANGLE_BOTTOM = 35

WIDTH = X_MAX - X_MIN
DEPTH = Y_MAX - Y_MIN
RUN_REGULAR = CHAMFER_WIDTH / math.tan(math.radians(CHAMFER_ANGLE_REGULAR))
RUN_BOTTOM = CHAMFER_WIDTH / math.tan(math.radians(CHAMFER_ANGLE_BOTTOM))
TOP_WIDTH = WIDTH - 2 * RUN_REGULAR
TOP_DEPTH = DEPTH - RUN_REGULAR - RUN_BOTTOM
TOP_Y = (RUN_REGULAR - RUN_BOTTOM) / 2

base = s3d.at(s3d.rect(WIDTH, DEPTH), on=s3d.Frame((0, 0, 0)))
top = s3d.at(s3d.rect(TOP_WIDTH, TOP_DEPTH), on=s3d.Frame((0, TOP_Y, EXTRUSION_DEPTH)))
body = s3d.loft("Chamfered extrusion", base, top)
