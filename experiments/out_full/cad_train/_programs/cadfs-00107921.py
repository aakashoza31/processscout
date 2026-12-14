import sand3d as s3d

LEFT_X = -36.83
RIGHT_X = 39.37
BOTTOM_Y = -9.47
TOP_Y = 15.93
NOTCH_LEFT_X = 0.0
NOTCH_RIGHT_X = 2.54
NOTCH_APEX_X = 1.27
NOTCH_APEX_Y = 10.85
EXTRUSION_DEPTH = 10.16

profile = s3d.poly([
    (LEFT_X, BOTTOM_Y),
    (RIGHT_X, BOTTOM_Y),
    (RIGHT_X, TOP_Y),
    (NOTCH_RIGHT_X, TOP_Y),
    (NOTCH_APEX_X, NOTCH_APEX_Y),
    (NOTCH_LEFT_X, TOP_Y),
    (LEFT_X, TOP_Y),
])
shape = s3d.extrude("ExtrudedNotchedProfile", profile, EXTRUSION_DEPTH)