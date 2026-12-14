import sand3d as s3d

BASE_X_MIN = -76.2
BASE_X_MAX = 127.0
BASE_Y_MIN = -63.85
BASE_Y_MAX = 37.75
BASE_DEPTH = 101.6
CUT_DEPTH = 76.2
CUT_WIDTH = 50.8
CUT_HEIGHT = 25.4

base_x_length = BASE_X_MAX - BASE_X_MIN
base_y_length = BASE_Y_MAX - BASE_Y_MIN
base = s3d.box("MainSolid", base_x_length, base_y_length, BASE_DEPTH)
cut_x_center = (BASE_X_MAX - CUT_DEPTH / 2) - (BASE_X_MIN + BASE_X_MAX) / 2
cut_y_center = (BASE_Y_MAX - CUT_HEIGHT / 2) - (BASE_Y_MIN + BASE_Y_MAX) / 2
cut_z_min = (BASE_DEPTH - CUT_WIDTH) / 2
cutter = s3d.at(s3d.box("Cutout", CUT_DEPTH, CUT_HEIGHT, CUT_WIDTH), x=cut_x_center, y=cut_y_center, z=cut_z_min)
s3d.cut(base, cutter)