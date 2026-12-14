import sand3d as s3d

OUTER_RADIUS = 32.0
CAVITY_RADIUS = 30.0
SHEET_THICKNESS = 2.0
CAP_HEIGHT = 20.0
ROLL_RADIUS = 0.3
CHAMFER_DIST = 0.4
TAB_LENGTH_OUT = 15.0
TAB_WIDTH = 10.0
TAB_HOLE_DIA = 3.0

outer_height = SHEET_THICKNESS + CAP_HEIGHT
x_offset = OUTER_RADIUS + SHEET_THICKNESS / 2 - 0.1
x_shift = (x_offset + SHEET_THICKNESS / 2 - OUTER_RADIUS) / 2
cap = s3d.at(s3d.cylinder("Cap", 2 * OUTER_RADIUS, outer_height), x=-x_shift)
s3d.pocket(cap, s3d.circle(2 * CAVITY_RADIUS), depth=CAP_HEIGHT, on=cap.face("top"))
tab = s3d.at(s3d.box("Mounting tab", SHEET_THICKNESS, TAB_LENGTH_OUT, TAB_WIDTH), x=x_offset - x_shift, z=SHEET_THICKNESS + CAP_HEIGHT / 2 - TAB_WIDTH / 2)
s3d.join(cap, tab)
s3d.hole(cap, TAB_HOLE_DIA, on=s3d.Frame((x_offset - x_shift, 0, SHEET_THICKNESS + CAP_HEIGHT / 2), normal=(1, 0, 0)))
s3d.soften(cap, ROLL_RADIUS, angle=30)