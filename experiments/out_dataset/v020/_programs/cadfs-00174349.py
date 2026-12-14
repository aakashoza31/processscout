import sand3d as s3d

X_LEFT_UPPER = -48.31
Y_LOWER = 15.03
UPPER_WIDTH = 32.0
RIGHT_EXTENSION = 37.0
LOWER_STEP_BACK = 30.0
UPPER_WIDTH_EXTENSION = 46.0
LOWER_HEIGHT = 11.0
LOWER_FLANGE_THICKNESS = 7.0
UPPER_HEIGHT = 42.0
MIDDLE_HEIGHT = 35.0
EXTRUSION_DEPTH = 30.0
HOLE_DIAMETER = 7.0
THROUGH_DIAMETER = 4.5
COUNTERSINK_DIAMETER = 8.0
COUNTERSINK_ANGLE = 90.0

x_inner = X_LEFT_UPPER + UPPER_WIDTH
x_right = x_inner + RIGHT_EXTENSION
x_step = x_right - LOWER_STEP_BACK
x_far_left = x_step - UPPER_WIDTH_EXTENSION
y_middle_top = Y_LOWER + MIDDLE_HEIGHT
y_upper = Y_LOWER + UPPER_HEIGHT
y_lower_inner = Y_LOWER - LOWER_HEIGHT
y_lower_top = Y_LOWER - LOWER_FLANGE_THICKNESS
profile = [(X_LEFT_UPPER, Y_LOWER), (X_LEFT_UPPER, y_middle_top), (x_inner, y_middle_top), (x_inner, y_lower_inner), (x_right, y_lower_inner), (x_right, y_lower_top), (x_step, y_lower_top), (x_step, y_upper), (x_far_left, y_upper), (x_far_left, Y_LOWER)]
part = s3d.extrude("ParametricBracket", s3d.poly(profile), EXTRUSION_DEPTH, both=True)
s3d.hole(part, HOLE_DIAMETER, on=[s3d.Frame((x_right - 15.0, y_lower_top, 0), normal=(0, 1, 0))])
s3d.hole(part, THROUGH_DIAMETER, csk=(COUNTERSINK_DIAMETER, COUNTERSINK_ANGLE), on=[s3d.Frame((X_LEFT_UPPER + 16.0, y_upper, 0), normal=(0, 1, 0))])
