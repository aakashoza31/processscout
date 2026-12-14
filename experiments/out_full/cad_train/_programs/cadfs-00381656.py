import sand3d as s3d

PLATE_DEPTH = 250.0
POCKET_DEPTH = 25.0
X_RIGHT = 621.32
X_UPPER_LEFT = -8628.68
X_LOWER_LEFT = -10678.68
X_TAB_LEFT = -9178.68
X_LOWER_RIGHT = -678.68
Y_TOP = 11353.51
Y_STEP = 3353.51
Y_BOTTOM = -7996.49
Y_POCKET = -4196.49

plate = s3d.extrude("plate", s3d.poly([
    (X_TAB_LEFT, Y_TOP),
    (X_RIGHT, Y_TOP),
    (X_RIGHT, Y_STEP),
    (X_LOWER_RIGHT, Y_STEP),
    (X_LOWER_RIGHT, Y_BOTTOM),
    (X_LOWER_LEFT, Y_BOTTOM),
    (X_LOWER_LEFT, Y_STEP),
    (X_TAB_LEFT, Y_STEP),
]), PLATE_DEPTH)
s3d.pocket(plate, s3d.poly([
    (-10678.68, Y_POCKET),
    (-5227.12, Y_POCKET),
    (-6878.68, Y_STEP),
]), depth=POCKET_DEPTH, on=plate.face("top"))