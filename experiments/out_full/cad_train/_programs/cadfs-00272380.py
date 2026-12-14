import sand3d as s3d

HALF_WIDTH = 14.29
HALF_HEIGHT = 10
NOTCH_X = 12.39
NOTCH_Y = 6.92
INNER_Y = 1.96
TIP_X = 14.23
CENTER_X = 14.18
THICKNESS = 3

plate = s3d.extrude("Extruded profile", s3d.poly([
    (-HALF_WIDTH, HALF_HEIGHT),
    (HALF_WIDTH, HALF_HEIGHT),
    (HALF_WIDTH, NOTCH_Y),
    (NOTCH_X, NOTCH_Y),
    (NOTCH_X, INNER_Y),
    (TIP_X, INNER_Y),
    (CENTER_X, 0),
    (TIP_X, -INNER_Y),
    (NOTCH_X, -INNER_Y),
    (NOTCH_X, -NOTCH_Y),
    (HALF_WIDTH, -NOTCH_Y),
    (HALF_WIDTH, -HALF_HEIGHT),
    (-HALF_WIDTH, -HALF_HEIGHT),
    (-HALF_WIDTH, -NOTCH_Y),
    (-NOTCH_X, -NOTCH_Y),
    (-NOTCH_X, -INNER_Y),
    (-TIP_X, -INNER_Y),
    (-CENTER_X, 0),
    (-TIP_X, INNER_Y),
    (-NOTCH_X, INNER_Y),
    (-NOTCH_X, NOTCH_Y),
    (-HALF_WIDTH, NOTCH_Y),
]), THICKNESS)