import sand3d as s3d

LEFT_X = -53.88
INNER_X = -50.71
RIGHT_X = -9.43
TOP_Y = 29.97
LOWER_Y = -14.48
STEP_Y = -11.31
EXTRUSION_LENGTH = 1524.0
END_CUT_DEPTH = 25.4
END_SLOPE_LENGTH = 41.34

profile = s3d.poly([
    (LEFT_X, TOP_Y),
    (LEFT_X, LOWER_Y),
    (RIGHT_X, LOWER_Y),
    (RIGHT_X, STEP_Y),
    (INNER_X, STEP_Y),
    (INNER_X, TOP_Y),
])
beam = s3d.extrude("ParametricLBeam", profile, EXTRUSION_LENGTH - END_SLOPE_LENGTH)
