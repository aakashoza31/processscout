import sand3d as s3d

WIDTH = 50.0
DEPTH = 110.0
HEIGHT = 60.0
X_LEFT = -21.46
X_RIGHT = 28.54
Y_BOTTOM = -36.94
Y_TOP = 73.06
Z_BOTTOM = -25.0
RECESS_LINE_Y = 13.06
SHALLOW_SLOT_Y0 = -26.94
SHALLOW_SLOT_Y1 = -11.94
THROUGH_CUT_Y0 = 0.0
THROUGH_CUT_Y1 = 40.0
THROUGH_CUT_Z0 = -5.0
THROUGH_CUT_Z1 = 15.0

body = s3d.box("Body", WIDTH, DEPTH, HEIGHT)
relief = s3d.at(s3d.box("Upper relief", WIDTH + 4.0, Y_TOP - RECESS_LINE_Y, 30.0), y=(RECESS_LINE_Y + Y_TOP) / 2 - (Y_BOTTOM + Y_TOP) / 2, z=30.0)
s3d.cut(body, relief)
groove = s3d.at(s3d.box("Shallow groove", WIDTH + 4.0, SHALLOW_SLOT_Y1 - SHALLOW_SLOT_Y0, 5.0), y=(SHALLOW_SLOT_Y0 + SHALLOW_SLOT_Y1) / 2 - (Y_BOTTOM + Y_TOP) / 2, z=55.0)
s3d.cut(body, groove)
passage = s3d.at(s3d.box("Through passage", WIDTH + 4.0, THROUGH_CUT_Y1 - THROUGH_CUT_Y0, THROUGH_CUT_Z1 - THROUGH_CUT_Z0), y=(THROUGH_CUT_Y0 + THROUGH_CUT_Y1) / 2 - (Y_BOTTOM + Y_TOP) / 2, z=THROUGH_CUT_Z0 - Z_BOTTOM)
s3d.cut(body, passage)