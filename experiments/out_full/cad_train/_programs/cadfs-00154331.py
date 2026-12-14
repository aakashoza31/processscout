import sand3d as s3d

LEFT_X = -8.128
INNER_RIGHT_X = 25.4
RIGHT_X = 33.528
LOWER_STEP_Y = 19.05
MIDDLE_STEP_Y = 31.75
UPPER_Y = 50.8
THICKNESS = 7.62

profile = s3d.poly([
    (0, 0),
    (LEFT_X, 0),
    (LEFT_X, LOWER_STEP_Y),
    (0, LOWER_STEP_Y),
    (0, MIDDLE_STEP_Y),
    (LEFT_X, MIDDLE_STEP_Y),
    (LEFT_X, UPPER_Y),
    (0, UPPER_Y),
    (INNER_RIGHT_X, UPPER_Y),
    (RIGHT_X, UPPER_Y),
    (RIGHT_X, MIDDLE_STEP_Y),
    (INNER_RIGHT_X, MIDDLE_STEP_Y),
    (INNER_RIGHT_X, LOWER_STEP_Y),
    (RIGHT_X, LOWER_STEP_Y),
    (RIGHT_X, 0),
])
s3d.extrude("ProfileExtrusion", profile, THICKNESS, both=True)