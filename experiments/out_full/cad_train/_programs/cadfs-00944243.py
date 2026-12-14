import sand3d as s3d

LEFT_X = -2.9
BOTTOM_Y = -1.01
TOP_Y = 2.19
SHOULDER_X = 0.0
RIGHT_X = 0.3
DIAGONAL_X = -0.33
LOWER_DIAGONAL_Y = -0.712
UPPER_DIAGONAL_Y = 0.456
EXTRUSION_OFFSET = 25.0
THICKNESS = 0.8

profile = s3d.poly([
    (LEFT_X, TOP_Y),
    (LEFT_X, BOTTOM_Y),
    (SHOULDER_X, BOTTOM_Y),
    (RIGHT_X, LOWER_DIAGONAL_Y),
    (RIGHT_X, UPPER_DIAGONAL_Y),
    (DIAGONAL_X, TOP_Y),
])
part = s3d.extrude("ExtrudedProfile", profile, THICKNESS)
s3d.at(part, x=1.3, y=-0.587, z=0)