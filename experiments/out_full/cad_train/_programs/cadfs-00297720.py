import sand3d as s3d

HALF_WIDTH = 381
HALF_HEIGHT = 609.6
PLATE_THICKNESS = 12.7
GROOVE_DEPTH = 1.5875
RIGHT_INNER_X = 355.61
RIGHT_INNER_X_ROUNDED = 355.6
RIGHT_LOWER_Y = -584.19
RIGHT_UPPER_Y = 584.2
RIGHT_MIDDLE_LOWER_Y = 179.39
RIGHT_MIDDLE_UPPER_Y = 201.6125
LEFT_INNER_X = -355.6
LEFT_GROOVE_X = -74.6125
LEFT_LOWER_Y = -584.2
LEFT_UPPER_Y = 584.2
LEFT_LOWER_END_Y = -11.1125
LEFT_UPPER_START_Y = 11.1125
BOOLEAN_CLEARANCE = 0.001

plate = s3d.box("Plate", 2 * HALF_WIDTH, 2 * HALF_HEIGHT, PLATE_THICKNESS)
cutter_height = GROOVE_DEPTH + BOOLEAN_CLEARANCE
cutter_center_z = PLATE_THICKNESS - GROOVE_DEPTH / 2 + BOOLEAN_CLEARANCE / 2

groove_right_lower = s3d.box("GrooveRightLower", HALF_WIDTH - RIGHT_INNER_X + BOOLEAN_CLEARANCE, RIGHT_MIDDLE_LOWER_Y - RIGHT_LOWER_Y, cutter_height)
s3d.at(groove_right_lower, x=(RIGHT_INNER_X + HALF_WIDTH + BOOLEAN_CLEARANCE) / 2, y=(RIGHT_LOWER_Y + RIGHT_MIDDLE_LOWER_Y) / 2, z=cutter_center_z)
groove_right_upper = s3d.box("GrooveRightUpper", HALF_WIDTH - RIGHT_INNER_X_ROUNDED + BOOLEAN_CLEARANCE, RIGHT_UPPER_Y - RIGHT_MIDDLE_UPPER_Y, cutter_height)
s3d.at(groove_right_upper, x=(RIGHT_INNER_X_ROUNDED + HALF_WIDTH + BOOLEAN_CLEARANCE) / 2, y=(RIGHT_MIDDLE_UPPER_Y + RIGHT_UPPER_Y) / 2, z=cutter_center_z)
groove_left_lower = s3d.box("GrooveLeftLower", LEFT_GROOVE_X - LEFT_INNER_X, LEFT_LOWER_END_Y - LEFT_LOWER_Y, cutter_height)
s3d.at(groove_left_lower, x=(LEFT_INNER_X + LEFT_GROOVE_X) / 2, y=(LEFT_LOWER_Y + LEFT_LOWER_END_Y) / 2, z=cutter_center_z)
groove_left_upper = s3d.box("GrooveLeftUpper", LEFT_GROOVE_X - LEFT_INNER_X, LEFT_UPPER_Y - LEFT_UPPER_START_Y, cutter_height)
s3d.at(groove_left_upper, x=(LEFT_INNER_X + LEFT_GROOVE_X) / 2, y=(LEFT_UPPER_START_Y + LEFT_UPPER_Y) / 2, z=cutter_center_z)
s3d.cut(plate, groove_right_lower, groove_right_upper, groove_left_lower, groove_left_upper)