import sand3d as s3d

OUTER_DIAMETER = 101.6
CENTER_HOLE_DIAMETER = 25.4
PLATE_THICKNESS = 12.7
UPPER_LEFT_X = -8.47
UPPER_RIGHT_X = 10.64
UPPER_BOTTOM_Y = 19.51
UPPER_TOP_Y = 34.09
LOWER_LEFT_X = 0
LOWER_RIGHT_X = 10.64
LOWER_BOTTOM_Y = -45.13
LOWER_TOP_Y = -31.14

plate = s3d.cylinder("Plate", OUTER_DIAMETER, PLATE_THICKNESS)
s3d.hole(plate, CENTER_HOLE_DIAMETER)
upper = s3d.extrude("upper cutter", s3d.rect(UPPER_RIGHT_X - UPPER_LEFT_X, UPPER_TOP_Y - UPPER_BOTTOM_Y), PLATE_THICKNESS + 4)
upper = s3d.at(upper, x=(UPPER_LEFT_X + UPPER_RIGHT_X) / 2, y=(UPPER_BOTTOM_Y + UPPER_TOP_Y) / 2, z=-2)
lower = s3d.extrude("lower cutter", s3d.rect(LOWER_RIGHT_X - LOWER_LEFT_X, LOWER_TOP_Y - LOWER_BOTTOM_Y), PLATE_THICKNESS + 4)
lower = s3d.at(lower, x=(LOWER_LEFT_X + LOWER_RIGHT_X) / 2, y=(LOWER_BOTTOM_Y + LOWER_TOP_Y) / 2, z=-2)
s3d.cut(plate, upper, lower)