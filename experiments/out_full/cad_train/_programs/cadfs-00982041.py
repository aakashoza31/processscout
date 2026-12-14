import sand3d as s3d

HALF_WIDTH = 49.2125
HALF_HEIGHT = 65
TAB_HEIGHT = 68.175 - HALF_HEIGHT
TAB_INNER_OFFSET = 29.5275
TAB_MIDDLE_OFFSET = 9.8425
THICKNESS = 3.175
OFFSET_DISTANCE = 25

X_OUTER = HALF_WIDTH
X_INNER = TAB_INNER_OFFSET
X_MIDDLE = TAB_MIDDLE_OFFSET
Y_MAIN = HALF_HEIGHT
Y_TAB = Y_MAIN + TAB_HEIGHT

outline = [
    (-X_OUTER, -Y_MAIN),
    (-X_OUTER, -Y_TAB),
    (-X_INNER, -Y_TAB),
    (-X_INNER, -Y_MAIN),
    (-X_MIDDLE, -Y_MAIN),
    (-X_MIDDLE, -Y_TAB),
    (X_MIDDLE, -Y_TAB),
    (X_MIDDLE, -Y_MAIN),
    (X_INNER, -Y_MAIN),
    (X_INNER, -Y_TAB),
    (X_OUTER, -Y_TAB),
    (X_OUTER, -Y_MAIN),
    (X_OUTER, Y_MAIN),
    (X_OUTER, Y_TAB),
    (X_INNER, Y_TAB),
    (X_INNER, Y_MAIN),
    (X_MIDDLE, Y_MAIN),
    (X_MIDDLE, Y_TAB),
    (-X_MIDDLE, Y_TAB),
    (-X_MIDDLE, Y_MAIN),
    (-X_INNER, Y_MAIN),
    (-X_INNER, Y_TAB),
    (-X_OUTER, Y_TAB),
    (-X_OUTER, Y_MAIN),
]

plate = s3d.extrude("ParametricPlate", s3d.poly(outline), THICKNESS)