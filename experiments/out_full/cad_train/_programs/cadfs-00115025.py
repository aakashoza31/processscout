import sand3d as s3d

HALF_WIDTH = 50
WIDTH = 2 * HALF_WIDTH
LENGTH = 1200
CUT_DEPTH = 25
END_NOTCH_LENGTH = 100
MIDDLE_NOTCH_CENTER = 600
MIDDLE_NOTCH_LENGTH = 100

part = s3d.box("Part", WIDTH, WIDTH, LENGTH)
# Build the side-entry notches as rectangular prisms, then subtract them.
lower = s3d.box("LowerEndNotch", CUT_DEPTH, HALF_WIDTH, END_NOTCH_LENGTH)
lower = s3d.at(lower, x=HALF_WIDTH-CUT_DEPTH/2, y=HALF_WIDTH/2, z=0)
upper = s3d.box("UpperEndNotch", CUT_DEPTH, HALF_WIDTH, END_NOTCH_LENGTH)
upper = s3d.at(upper, x=HALF_WIDTH-CUT_DEPTH/2, y=HALF_WIDTH/2, z=LENGTH-END_NOTCH_LENGTH)
middle = s3d.box("MiddleNotch", CUT_DEPTH, HALF_WIDTH, MIDDLE_NOTCH_LENGTH)
middle = s3d.at(middle, x=HALF_WIDTH-CUT_DEPTH/2, y=-HALF_WIDTH/2, z=MIDDLE_NOTCH_CENTER-MIDDLE_NOTCH_LENGTH/2)
s3d.cut(part, lower, upper, middle)