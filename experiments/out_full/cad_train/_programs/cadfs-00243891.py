import sand3d as s3d

TOP_LEFT_X = -112.53
TOP_RIGHT_X = 277.33
SLANT_BOTTOM_X = 326.95
BOTTOM_LEFT_X = -113.41
TOP_Y = 76.2
BOTTOM_Y = 0.0
EXTRUSION_DEPTH = 76.2
SHELL_THICKNESS = 2.54

body = s3d.extrude("ParametricExtrusion", s3d.poly([
    (TOP_LEFT_X, TOP_Y),
    (TOP_RIGHT_X, TOP_Y),
    (SLANT_BOTTOM_X, BOTTOM_Y),
    (BOTTOM_LEFT_X, BOTTOM_Y),
    s3d.arc(through=(-90.6, 37.84), to=(TOP_LEFT_X, TOP_Y)),
]), EXTRUSION_DEPTH)
s3d.at(body, x=-106.77, y=-38.1)
