import sand3d as s3d

X_LEFT = -72.7
X_RIGHT = 112.93
Y_BOTTOM = -83.21
Y_TOP = 37.09
FULL_DEPTH = 51.054
INNER_DEPTH = 15.06
TOP_STEP_BOTTOM = 22.22
BOTTOM_STEP_TOP = -64.84
PART_LENGTH = X_RIGHT - X_LEFT
PART_HEIGHT = Y_TOP - Y_BOTTOM
Y_CENTER = (Y_BOTTOM + Y_TOP) / 2

web = s3d.box("Web", PART_LENGTH, PART_HEIGHT, INNER_DEPTH)
web = s3d.at(web, z=(FULL_DEPTH - INNER_DEPTH) / 2)
bottom_flange = s3d.box("Bottom flange", PART_LENGTH, BOTTOM_STEP_TOP - Y_BOTTOM, FULL_DEPTH)
bottom_flange = s3d.at(bottom_flange, y=(Y_BOTTOM + BOTTOM_STEP_TOP) / 2 - Y_CENTER)
top_flange = s3d.box("Top flange", PART_LENGTH, Y_TOP - TOP_STEP_BOTTOM, FULL_DEPTH)
top_flange = s3d.at(top_flange, y=(TOP_STEP_BOTTOM + Y_TOP) / 2 - Y_CENTER)
s3d.join(web, bottom_flange, top_flange)