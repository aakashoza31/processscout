import sand3d as s3d

POINT_A_X = 17.21
POINT_A_Y = -22.81
POINT_B_X = -32.95
POINT_B_Y = 4.46
POINT_C_X = 15.74
POINT_C_Y = 34.27
EXTRUSION_DEPTH = 200

profile = s3d.poly([
    (POINT_A_X - (POINT_B_X + POINT_A_X) / 2, POINT_A_Y - (POINT_A_Y + POINT_C_Y) / 2),
    (POINT_B_X - (POINT_B_X + POINT_A_X) / 2, POINT_B_Y - (POINT_A_Y + POINT_C_Y) / 2),
    (POINT_C_X - (POINT_B_X + POINT_A_X) / 2, POINT_C_Y - (POINT_A_Y + POINT_C_Y) / 2),
])
triangle = s3d.extrude("ExtrudedTriangle", profile, EXTRUSION_DEPTH)