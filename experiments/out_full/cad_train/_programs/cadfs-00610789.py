import sand3d as s3d

OUTER_WIDTH = 500.0
OUTER_DEPTH = 500.0
OUTER_HEIGHT = 750.0
WALL_OFFSET = 25.0
SMALL_OPENING_WIDTH = 360.0
LARGE_OPENING_WIDTH = 480.0
SMALL_CUT_DEPTH = 20.0
LARGE_CUT_DEPTH = 618.89

body = s3d.box("Body", OUTER_WIDTH, OUTER_DEPTH, OUTER_HEIGHT)
large_cavity = s3d.box("Large cavity", LARGE_OPENING_WIDTH, LARGE_OPENING_WIDTH, LARGE_CUT_DEPTH)
large_cavity = s3d.at(large_cavity, z=WALL_OFFSET)
s3d.cut(body, large_cavity)
small_cavity = s3d.box("Small cavity", SMALL_OPENING_WIDTH, SMALL_OPENING_WIDTH, SMALL_CUT_DEPTH)
small_cavity = s3d.at(small_cavity, z=WALL_OFFSET + LARGE_CUT_DEPTH)
s3d.cut(body, small_cavity)