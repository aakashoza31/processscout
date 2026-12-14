import sand3d as s3d

LEFT_X = -57.08
OUTER_LEFT_X = -64.96
LOWER_Y = 23.35
UPPER_Y = 86.66
SIDE_Y = 45.16
EXTRUSION_DEPTH = 62.6

s3d.extrude("ExtrudedProfile", s3d.poly([
    (LEFT_X, LOWER_Y),
    (0, 0),
    (LEFT_X, UPPER_Y),
    (OUTER_LEFT_X, SIDE_Y),
]), EXTRUSION_DEPTH)