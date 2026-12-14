import sand3d as s3d

LENGTH = 20
WIDTH = 20
HEIGHT = 20
RECT_WIDTH = 5
RECT_HEIGHT = 5
BLIND_DEPTH = 2
CLEARANCE = BLIND_DEPTH / 10

body = s3d.box("body", LENGTH, WIDTH, HEIGHT)
cutter_depth = BLIND_DEPTH + CLEARANCE
cutter_center_x = LENGTH / 2 - BLIND_DEPTH / 2 + CLEARANCE / 2
cutter = s3d.at(s3d.box("blind_cut", cutter_depth, RECT_WIDTH, RECT_HEIGHT), x=cutter_center_x, z=(HEIGHT - RECT_HEIGHT) / 2)
s3d.cut(body, cutter)