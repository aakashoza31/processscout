import sand3d as s3d

LEFT_BOTTOM_X = -52.45
RIGHT_BOTTOM_X = 52.33
RIGHT_TOP_X = 44.39
LEFT_TOP_X = -44.51
BOTTOM_Y = -12.21
TOP_Y = 12.21
EXTRUSION_OFFSET = 25.4
EXTRUSION_DEPTH = 139.7

# The four source sketch corners define the trapezoid profile.
PROFILE = [
    (LEFT_BOTTOM_X, BOTTOM_Y),
    (RIGHT_BOTTOM_X, BOTTOM_Y),
    (RIGHT_TOP_X, TOP_Y),
    (LEFT_TOP_X, TOP_Y),
]

part = s3d.extrude("ExtrudedProfile", s3d.poly(PROFILE), EXTRUSION_DEPTH)
s3d.at(part, x=0.0616)