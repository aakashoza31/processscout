import sand3d as s3d

LENGTH = 50.8
HEIGHT = 31.75
DEPTH = 31.75
LOWER_HEIGHT = 12.7
CUT_WIDTH = 19.05
CUT_DEPTH = 19.05
BEVEL_DEPTH = 25.4
SLOPE_TOP_X = 38.04

body = s3d.extrude("Body", s3d.poly([(0, 0), (LENGTH, 0), (LENGTH, LOWER_HEIGHT), (SLOPE_TOP_X, HEIGHT), (0, HEIGHT)]), DEPTH)
body = s3d.at(body, x=-LENGTH / 2, y=-DEPTH / 2)

left_recess = s3d.box("Left recess", CUT_WIDTH, HEIGHT - LOWER_HEIGHT, CUT_DEPTH)
left_recess = s3d.at(left_recess, x=-LENGTH / 2 + CUT_WIDTH / 2, y=-DEPTH / 2 + (HEIGHT + LOWER_HEIGHT) / 2, z=DEPTH - CUT_DEPTH)
body = s3d.cut(body, left_recess)

right_width = LENGTH - 2 * CUT_WIDTH
right_recess = s3d.box("Right recess", right_width, HEIGHT - LOWER_HEIGHT, CUT_DEPTH)
right_recess = s3d.at(right_recess, x=-LENGTH / 2 + LENGTH - (LENGTH - CUT_WIDTH) / 2, y=-DEPTH / 2 + (HEIGHT + LOWER_HEIGHT) / 2, z=DEPTH - CUT_DEPTH)
body = s3d.cut(body, right_recess)

web_width = LENGTH - 2 * CUT_WIDTH
ramp = s3d.extrude("Diagonal ramp cutter", s3d.poly([(LOWER_HEIGHT, DEPTH - BEVEL_DEPTH), (HEIGHT, DEPTH - BEVEL_DEPTH), (HEIGHT, DEPTH)]), web_width)
ramp = s3d.at(ramp, x=-LENGTH / 2 + CUT_WIDTH, y=-DEPTH / 2)
body = s3d.cut(body, ramp)