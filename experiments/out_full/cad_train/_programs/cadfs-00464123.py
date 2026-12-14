import sand3d as s3d

POINT_A_X = -24.35
POINT_A_Y = 42.32
POINT_B_X = -51.31
POINT_B_Y = 0.0
POINT_C_X = 0.0
POINT_C_Y = -32.7
POINT_D_X = 58.39
POINT_D_Y = 0.0
POINT_E_X = 59.86
POINT_E_Y = 45.62
EXTRUSION_DEPTH = 25.4

# The outline is the five measured sketch vertices, in boundary order.
profile = s3d.poly([(POINT_A_X, POINT_A_Y), (POINT_B_X, POINT_B_Y), (POINT_C_X, POINT_C_Y), (POINT_D_X, POINT_D_Y), (POINT_E_X, POINT_E_Y)])
part = s3d.extrude("ExtrudedPentagonalProfile", profile, EXTRUSION_DEPTH)
s3d.at(part, x=-(POINT_B_X + POINT_E_X) / 2, y=-(POINT_C_Y + POINT_E_Y) / 2)