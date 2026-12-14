import sand3d as s3d

PLATE_WIDTH = 63.5
PLATE_THICKNESS = 3.175
NOTCH_DEPTH = 3.175
RIGHT_NOTCH_OUTER_Y = 31.75
RIGHT_NOTCH_INNER_Y = 6.35
SMALL_NOTCH_INNER_X = 27.94
SMALL_NOTCH_HALF_HEIGHT = 1.905
KEY_OUTER = 6.35
KEY_SHOULDER = 1.524
KEY_STEP = 3.429
KEY_Y0 = -31.75
KEY_Y1 = -28.575
KEY_Y2 = -26.035
KEY_Y3 = -22.86
KEY_Y4 = -18.796

plate_half = PLATE_WIDTH / 2
notch_inner = plate_half - NOTCH_DEPTH
outline = [
    (-plate_half, -plate_half),
    (-KEY_OUTER, -plate_half),
    (-KEY_OUTER, KEY_Y1),
    (-KEY_SHOULDER, KEY_Y1),
    (-KEY_SHOULDER, KEY_Y2),
    (-KEY_STEP, KEY_Y2),
    (-KEY_STEP, KEY_Y3),
    (-KEY_SHOULDER, KEY_Y3),
    (-KEY_SHOULDER, KEY_Y4),
    (KEY_SHOULDER, KEY_Y4),
    (KEY_SHOULDER, KEY_Y3),
    (KEY_STEP, KEY_Y3),
    (KEY_STEP, KEY_Y2),
    (KEY_SHOULDER, KEY_Y2),
    (KEY_SHOULDER, KEY_Y1),
    (KEY_OUTER, KEY_Y1),
    (KEY_OUTER, -plate_half),
    (notch_inner, -plate_half),
    (notch_inner, -RIGHT_NOTCH_INNER_Y),
    (plate_half, -RIGHT_NOTCH_INNER_Y),
    (plate_half, -SMALL_NOTCH_HALF_HEIGHT),
    (SMALL_NOTCH_INNER_X, -SMALL_NOTCH_HALF_HEIGHT),
    (SMALL_NOTCH_INNER_X, SMALL_NOTCH_HALF_HEIGHT),
    (plate_half, SMALL_NOTCH_HALF_HEIGHT),
    (plate_half, RIGHT_NOTCH_INNER_Y),
    (notch_inner, RIGHT_NOTCH_INNER_Y),
    (notch_inner, RIGHT_NOTCH_OUTER_Y),
    (plate_half, RIGHT_NOTCH_OUTER_Y),
    (plate_half, plate_half),
    (-plate_half, plate_half),
    (-plate_half, KEY_OUTER),
    (-plate_half + KEY_OUTER, KEY_OUTER),
    (-plate_half + KEY_OUTER, KEY_SHOULDER),
    (-plate_half + KEY_Y2 * -1, KEY_SHOULDER),
    (-plate_half + KEY_Y2 * -1, KEY_STEP),
    (-plate_half + KEY_Y3 * -1, KEY_STEP),
    (-plate_half + KEY_Y3 * -1, KEY_SHOULDER),
    (-plate_half + KEY_Y4 * -1, KEY_SHOULDER),
    (-plate_half + KEY_Y4 * -1, -KEY_SHOULDER),
    (-plate_half + KEY_Y3 * -1, -KEY_SHOULDER),
    (-plate_half + KEY_Y3 * -1, -KEY_STEP),
    (-plate_half + KEY_Y2 * -1, -KEY_STEP),
    (-plate_half + KEY_Y2 * -1, -KEY_SHOULDER),
    (-plate_half + KEY_OUTER, -KEY_SHOULDER),
    (-plate_half + KEY_OUTER, -KEY_OUTER),
    (-plate_half, -KEY_OUTER),
]
plate = s3d.extrude("Plate", s3d.poly(outline), PLATE_THICKNESS)