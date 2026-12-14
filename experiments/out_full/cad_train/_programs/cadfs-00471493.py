import sand3d as s3d

DEPTH = 20
BOTTOM_Y = -8
STEP_Y = -6
SHOULDER_Y = -3
TOP_Y = 0
INNER_STEP_X = 6.5
OUTER_X = 10
INNER_SHOULDER_X = 4.98
TOP_INNER_X = 7.5

profile = s3d.poly([
    (0, BOTTOM_Y),
    (-INNER_STEP_X, BOTTOM_Y),
    (-INNER_STEP_X, STEP_Y),
    (-OUTER_X, STEP_Y),
    (-OUTER_X, SHOULDER_Y),
    (-INNER_SHOULDER_X, SHOULDER_Y),
    (-TOP_INNER_X, TOP_Y),
    (0, TOP_Y),
    (TOP_INNER_X, TOP_Y),
    (INNER_SHOULDER_X, SHOULDER_Y),
    (OUTER_X, SHOULDER_Y),
    (OUTER_X, STEP_Y),
    (INNER_STEP_X, STEP_Y),
    (INNER_STEP_X, BOTTOM_Y),
])
profile_solid = s3d.extrude("ExtrudedProfile", profile, DEPTH)