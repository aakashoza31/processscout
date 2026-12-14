import sand3d as s3d

PART_WIDTH = 831.85
PART_HEIGHT = 889.0
PART_DEPTH = 1768.475
EXTRUSION_OFFSET = 25.4
ADDED_DEPTH = 25.4
LEFT_MARGIN = 76.2
RIGHT_MARGIN = 755.65
INNER_LEFT = 377.825
INNER_RIGHT = 454.025
UPPER_BOTTOM = 549.275
UPPER_TOP = 1692.275
LOWER_BOTTOM = 127.0
LOWER_TOP = 473.075

main = s3d.at(s3d.box("Main extrusion", PART_WIDTH, PART_HEIGHT, PART_DEPTH), x=0, y=-PART_HEIGHT / 2, z=0)
upper_height = UPPER_TOP - UPPER_BOTTOM
lower_height = LOWER_TOP - LOWER_BOTTOM
left_width = INNER_LEFT - LEFT_MARGIN
right_width = RIGHT_MARGIN - INNER_RIGHT
lower_width = RIGHT_MARGIN - LEFT_MARGIN
left_upper = s3d.at(s3d.box("Left upper addition", left_width, ADDED_DEPTH, upper_height), x=(LEFT_MARGIN + INNER_LEFT) / 2 - PART_WIDTH / 2, y=-PART_HEIGHT / 2 - ADDED_DEPTH / 2, z=UPPER_BOTTOM)
right_upper = s3d.at(s3d.box("Right upper addition", right_width, ADDED_DEPTH, upper_height), x=(INNER_RIGHT + RIGHT_MARGIN) / 2 - PART_WIDTH / 2, y=-PART_HEIGHT / 2 - ADDED_DEPTH / 2, z=UPPER_BOTTOM)
lower = s3d.at(s3d.box("Lower addition", lower_width, ADDED_DEPTH, lower_height), x=(LEFT_MARGIN + RIGHT_MARGIN) / 2 - PART_WIDTH / 2, y=-PART_HEIGHT / 2 - ADDED_DEPTH / 2, z=LOWER_BOTTOM)
s3d.join(main, [left_upper, right_upper, lower])