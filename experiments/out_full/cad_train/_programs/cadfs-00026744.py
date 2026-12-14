import sand3d as s3d

RIGHT_X = 28.33
RIGHT_LOWER_Y = 0.0
RIGHT_UPPER_Y = 5.0
LEFT_X = 7.64
LEFT_LOWER_Y = 8.83
LEFT_UPPER_Y = 13.83
EXTRUSION_DEPTH = 45.0

profile = s3d.poly([
    (RIGHT_X - (RIGHT_X + LEFT_X) / 2, RIGHT_UPPER_Y - (RIGHT_LOWER_Y + LEFT_UPPER_Y) / 2),
    (RIGHT_X - (RIGHT_X + LEFT_X) / 2, RIGHT_LOWER_Y - (RIGHT_LOWER_Y + LEFT_UPPER_Y) / 2),
    (LEFT_X - (RIGHT_X + LEFT_X) / 2, LEFT_LOWER_Y - (RIGHT_LOWER_Y + LEFT_UPPER_Y) / 2),
    (LEFT_X - (RIGHT_X + LEFT_X) / 2, LEFT_UPPER_Y - (RIGHT_LOWER_Y + LEFT_UPPER_Y) / 2),
])
profile_solid = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)