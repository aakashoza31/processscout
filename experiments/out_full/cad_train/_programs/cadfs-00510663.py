import sand3d as s3d

BASE_WIDTH = 487.68
BASE_DEPTH = 457.2
HALF_HEIGHT = 914.4
TOTAL_HEIGHT = 2 * HALF_HEIGHT
NOTCH_DEPTH = 487.68
NOTCH_RADIUS = 15.24
NOTCH_Y_FRONT = -BASE_DEPTH / 2
NOTCH_Y_BACK = 115.45
NOTCH_Z_LOW = TOTAL_HEIGHT / 2 - 38.49
NOTCH_Z_HIGH = TOTAL_HEIGHT / 2 + 84.02
NOTCH_Y_TOP_BACK = 72.72

body = s3d.box("MainSolid", BASE_WIDTH, BASE_DEPTH, TOTAL_HEIGHT)
profile = s3d.poly([(-NOTCH_Z_LOW, NOTCH_Y_FRONT - 1), (-NOTCH_Z_HIGH, NOTCH_Y_FRONT - 1), (-NOTCH_Z_HIGH, NOTCH_Y_TOP_BACK), (-NOTCH_Z_LOW, NOTCH_Y_BACK)])
cutter = s3d.extrude("NotchCutter", profile, BASE_WIDTH + 2, on=s3d.Frame((-BASE_WIDTH / 2 - 1, 0, 0), normal=(1, 0, 0), up=(0, 1, 0)))
s3d.cut(body, cutter)
s3d.fillet(body, NOTCH_RADIUS, edges="all")