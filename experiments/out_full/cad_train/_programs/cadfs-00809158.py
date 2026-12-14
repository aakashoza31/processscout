import sand3d as s3d

HALF_WIDTH = 12.7
OUTER_TAB = 19.05
TOP_Y = 25.4
INNER_Y = 19.05
STEP_Y = 15.875
NOTCH_Y = 9.525
TAB_Y = 15.875
HALF_NECK = 3.175
STEP_X = 6.35
EXTRUSION_DEPTH = 6.35

profile = s3d.poly([
    (-HALF_WIDTH, TOP_Y),
    (-HALF_NECK, TOP_Y),
    (-HALF_NECK, INNER_Y),
    (HALF_NECK, INNER_Y),
    (HALF_NECK, TOP_Y),
    (HALF_WIDTH, TOP_Y),
    (HALF_WIDTH, STEP_Y),
    (STEP_X, STEP_Y),
    (STEP_X, NOTCH_Y),
    (HALF_WIDTH, NOTCH_Y),
    (HALF_WIDTH, -NOTCH_Y),
    (OUTER_TAB, -NOTCH_Y),
    (OUTER_TAB, -TAB_Y),
    (HALF_WIDTH, -TAB_Y),
    (HALF_WIDTH, -TOP_Y),
    (HALF_NECK, -TOP_Y),
    (HALF_NECK, -INNER_Y),
    (-HALF_NECK, -INNER_Y),
    (-HALF_NECK, -TOP_Y),
    (-HALF_WIDTH, -TOP_Y),
    (-HALF_WIDTH, -TAB_Y),
    (-OUTER_TAB, -TAB_Y),
    (-OUTER_TAB, -NOTCH_Y),
    (-HALF_WIDTH, -NOTCH_Y),
    (-HALF_WIDTH, NOTCH_Y),
    (-STEP_X, NOTCH_Y),
    (-STEP_X, STEP_Y),
    (-HALF_WIDTH, STEP_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)