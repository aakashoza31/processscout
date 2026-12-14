import sand3d as s3d

BOTTOM_LEFT_X = 28
RIGHT_X = 38
LEFT_X = 0
BOTTOM_Y = 0
LEFT_LOWER_Y = 6
RIGHT_UPPER_Y = 25
TOP_Y = 63
TOP_LEFT_X = 0
TOP_RIGHT_X = 3
EXTRUSION_DEPTH = 600

profile = s3d.poly([
    (BOTTOM_LEFT_X - RIGHT_X / 2, BOTTOM_Y - TOP_Y / 2),
    (RIGHT_X - RIGHT_X / 2, BOTTOM_Y - TOP_Y / 2),
    (RIGHT_X - RIGHT_X / 2, RIGHT_UPPER_Y - TOP_Y / 2),
    (TOP_RIGHT_X - RIGHT_X / 2, TOP_Y - TOP_Y / 2),
    (TOP_LEFT_X - RIGHT_X / 2, TOP_Y - TOP_Y / 2),
    (LEFT_X - RIGHT_X / 2, LEFT_LOWER_Y - TOP_Y / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)