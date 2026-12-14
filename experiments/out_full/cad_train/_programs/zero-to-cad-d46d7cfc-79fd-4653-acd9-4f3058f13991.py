import sand3d as s3d
import math

R_OUTER = 40.0
R_INNER = 30.0
CAP_HEIGHT = 15.0
LIP_HEIGHT = 2.0
LIP_EXTRA = 2.0
SNAP_TAB_WIDTH = 4.0
SNAP_TAB_HEIGHT = 5.0
SNAP_TAB_LENGTH = 6.0
HOLE_SPACING = 15.0
HOLE_ROWS = 3
HOLE_COLS = 3
HOLE_RADIUS = 2.5
COUNTERSINK_ANGLE = 82.0

lip_radius = R_OUTER + LIP_EXTRA
snap_center_x = R_OUTER + LIP_EXTRA / 2
countersink_radius = HOLE_RADIUS * 1.2
countersink_depth = (countersink_radius - HOLE_RADIUS) / math.tan(math.radians(COUNTERSINK_ANGLE / 2))

cap = s3d.tube("CapAssembly", R_OUTER * 2, R_INNER * 2, CAP_HEIGHT)
lip = s3d.at(s3d.cylinder("UpperLip", lip_radius * 2, LIP_HEIGHT), z=CAP_HEIGHT)
snap_tab = s3d.at(s3d.box("SnapTab", SNAP_TAB_WIDTH, SNAP_TAB_HEIGHT, SNAP_TAB_LENGTH), x=snap_center_x, z=CAP_HEIGHT + LIP_HEIGHT)
s3d.join(cap, lip, snap_tab)
s3d.hole(cap, HOLE_RADIUS * 2, depth=CAP_HEIGHT + LIP_HEIGHT, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=CAP_HEIGHT + LIP_HEIGHT))
s3d.hole(cap, HOLE_RADIUS * 2, csk=(countersink_radius * 2, COUNTERSINK_ANGLE), depth=CAP_HEIGHT + LIP_HEIGHT, on=s3d.grid(HOLE_COLS, HOLE_ROWS, HOLE_SPACING, HOLE_SPACING).move(z=CAP_HEIGHT + LIP_HEIGHT))