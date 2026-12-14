import sand3d as s3d

PLATE_THICKNESS = 12.7
LARGE_HOLE_DIAMETER = 19.05
SMALL_HOLE_DIAMETER = 3.97
X_LEFT = 0
X_LEFT_INNER = 25.4
X_NECK_LEFT = 660.4
X_NECK_RIGHT = 711.2
X_BODY_START = 736.6
X_BODY_END = 1447.8
X_RIGHT = 1473.2
Y_BOTTOM = 0
Y_LOWER_EDGE = 25.4
Y_LOWER_NECK = 89.8906
Y_LOWER_INNER = 140.6906
Y_UPPER_INNER = 422.0718
Y_UPPER_NECK = 472.8718
Y_UPPER_EDGE = 537.3624
Y_TOP = 562.7624
CORNER_OFFSET = 25.4
NECK_RADIUS = 50.8

outline = s3d.poly([
    (X_BODY_START, Y_BOTTOM),
    (X_BODY_END, Y_BOTTOM),
    (X_RIGHT, Y_LOWER_EDGE),
    (X_RIGHT, Y_UPPER_EDGE),
    (X_BODY_END, Y_TOP),
    (X_BODY_START, Y_TOP),
    (X_NECK_RIGHT, Y_UPPER_EDGE),
    s3d.arc(center=(X_NECK_LEFT, Y_UPPER_NECK), r=NECK_RADIUS, start=0, end=90),
    (X_LEFT_INNER, Y_UPPER_INNER),
    (X_LEFT, Y_UPPER_NECK - CORNER_OFFSET),
    (X_LEFT, Y_LOWER_NECK + CORNER_OFFSET),
    (X_LEFT_INNER, Y_LOWER_INNER),
    (X_NECK_LEFT, Y_LOWER_INNER),
    s3d.arc(center=(X_NECK_LEFT, Y_LOWER_NECK), r=NECK_RADIUS, start=90, end=0),
    (X_NECK_RIGHT, Y_LOWER_EDGE),
], chamfer=0)
plate = s3d.extrude("Plate", outline, PLATE_THICKNESS)
large_holes = s3d.grid(2, 2, 25.4, 177.8).move(x=1447.8, y=294.4876)
s3d.hole(plate, LARGE_HOLE_DIAMETER, on=large_holes)
small_hole_x_left = 743.7374
small_hole_x_right = 786.6126
small_hole_x_far_left = 1397.7874
small_hole_x_far_right = 1440.6626
small_hole_y_low = 26.23
small_hole_y_low_outer = 51.63
small_hole_y_high_inner = 511.14
small_hole_y_high_outer = 536.54
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=[
    (small_hole_x_left, small_hole_y_high_outer),
    (small_hole_x_left, small_hole_y_high_inner),
    (small_hole_x_right, small_hole_y_high_outer),
    (small_hole_x_right, small_hole_y_high_inner),
    (small_hole_x_left, small_hole_y_low_outer),
    (small_hole_x_left, small_hole_y_low),
    (small_hole_x_right, small_hole_y_low_outer),
    (small_hole_x_right, small_hole_y_low),
    (small_hole_x_far_left, small_hole_y_low),
    (small_hole_x_far_left, small_hole_y_low_outer),
    (small_hole_x_far_right, small_hole_y_low),
    (small_hole_x_far_right, small_hole_y_low_outer),
    (small_hole_x_far_right, small_hole_y_high_inner),
    (small_hole_x_far_right, small_hole_y_high_outer),
    (small_hole_x_far_left, small_hole_y_high_inner),
    (small_hole_x_far_left, small_hole_y_high_outer),
])
plate = s3d.at(plate, x=-X_RIGHT / 2, y=-Y_TOP / 2)