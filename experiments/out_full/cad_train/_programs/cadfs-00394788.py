import sand3d as s3d

OUTER_X = 18
INNER_X = 3
RIGHT_X = 10
BOTTOM_Y = 0
LOWER_SLOT_Y = 3
SLOT_FLOOR_Y = 6.75
SLOT_CEILING_Y = 9.75
SHOULDER_Y = 21.5
TOP_Y = 24.5
EXTRUSION_DEPTH = 15

profile = s3d.poly([
    (-OUTER_X + (OUTER_X - RIGHT_X) / 2, BOTTOM_Y - TOP_Y / 2),
    ((OUTER_X - RIGHT_X) / 2, BOTTOM_Y - TOP_Y / 2),
    ((OUTER_X - RIGHT_X) / 2, SHOULDER_Y - TOP_Y / 2),
    (RIGHT_X + (OUTER_X - RIGHT_X) / 2, SHOULDER_Y - TOP_Y / 2),
    (RIGHT_X + (OUTER_X - RIGHT_X) / 2, TOP_Y - TOP_Y / 2),
    (-INNER_X + (OUTER_X - RIGHT_X) / 2, TOP_Y - TOP_Y / 2),
    (-INNER_X + (OUTER_X - RIGHT_X) / 2, SLOT_CEILING_Y - TOP_Y / 2),
    (-OUTER_X + (OUTER_X - RIGHT_X) / 2, SLOT_CEILING_Y - TOP_Y / 2),
    (-OUTER_X + (OUTER_X - RIGHT_X) / 2, SLOT_FLOOR_Y - TOP_Y / 2),
    (-INNER_X + (OUTER_X - RIGHT_X) / 2, SLOT_FLOOR_Y - TOP_Y / 2),
    (-INNER_X + (OUTER_X - RIGHT_X) / 2, LOWER_SLOT_Y - TOP_Y / 2),
    (-OUTER_X + (OUTER_X - RIGHT_X) / 2, LOWER_SLOT_Y - TOP_Y / 2),
])
profiled = s3d.extrude("Extruded_Profile", profile, EXTRUSION_DEPTH)