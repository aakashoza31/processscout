import sand3d as s3d

WIDTH = 76.2
DEPTH_Y = 76.2
PRISM_DEPTH = 101.6
WINDOW_X_DEPTH = 16.51
WINDOW_Y_LOW = -38.1
WINDOW_Y_HIGH = 14.93
WINDOW_Z_LOW = 12.7
WINDOW_Z_HIGH = 89.04
RECESS_1_DEPTH = 12.7
RECESS_2_DEPTH = 10.16
POCKET_WIDTH = 25.4
POCKET_HEIGHT = 12.7
POCKET_DEPTH = 1.27
RECESS_HEIGHT = 10.16

body = s3d.extrude("parametric_body", s3d.poly([(-38.1, -38.1), (38.1, -38.1), (38.1, 38.1)]), PRISM_DEPTH)
window = s3d.at(s3d.box("central_opening", WINDOW_X_DEPTH + 2, WINDOW_Y_HIGH - WINDOW_Y_LOW, WINDOW_Z_HIGH - WINDOW_Z_LOW), x=38.1 - (WINDOW_X_DEPTH + 2) / 2, y=(WINDOW_Y_LOW + WINDOW_Y_HIGH) / 2, z=WINDOW_Z_LOW)
body = s3d.cut(body, window)

pocket_a = s3d.at(s3d.box("shallow_pocket_a", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=38.1 - POCKET_DEPTH / 2, y=11.05, z=3.65 - POCKET_HEIGHT / 2)
pocket_b = s3d.at(s3d.box("shallow_pocket_b", POCKET_DEPTH, POCKET_WIDTH, POCKET_HEIGHT), x=38.1 - POCKET_DEPTH / 2, y=11.05, z=79.47 - POCKET_HEIGHT / 2)
body = s3d.cut(body, pocket_a, pocket_b)

recess_a = s3d.at(s3d.box("lower_deep_recess", RECESS_1_DEPTH, POCKET_WIDTH, RECESS_HEIGHT), x=38.1 - RECESS_1_DEPTH / 2, y=11.05, z=12.7 - RECESS_HEIGHT / 2)
recess_b = s3d.at(s3d.box("upper_deep_recess", RECESS_2_DEPTH, POCKET_WIDTH, RECESS_HEIGHT), x=38.1 - RECESS_2_DEPTH / 2, y=11.05, z=25.4 - RECESS_HEIGHT / 2)
body = s3d.cut(body, recess_a, recess_b)