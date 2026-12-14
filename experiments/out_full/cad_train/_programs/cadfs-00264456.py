import sand3d as s3d

OUTER_LEFT = -145.71
OUTER_RIGHT = 141.97
OUTER_BOTTOM = -25.4
OUTER_TOP = 25.4
PLATE_THICKNESS = 2.9718
LEFT_HOLE_LEFT = -77.66
LEFT_HOLE_RIGHT = -52.39
LEFT_LOWER_BOTTOM = -20.4724
LEFT_LOWER_TOP = -17.5514
LEFT_UPPER_BOTTOM = 17.6276
LEFT_UPPER_TOP = 20.5486
RIGHT_HOLE_LEFT = 47.69
RIGHT_HOLE_RIGHT = 72.96
RIGHT_LOWER_BOTTOM = -20.5486
RIGHT_LOWER_TOP = -17.6276
RIGHT_UPPER_BOTTOM = 17.5514
RIGHT_UPPER_TOP = 20.4724

plate = s3d.extrude("Plate", s3d.rect(OUTER_RIGHT - OUTER_LEFT, OUTER_TOP - OUTER_BOTTOM), PLATE_THICKNESS)
left_x = (LEFT_HOLE_LEFT + LEFT_HOLE_RIGHT) / 2 - (OUTER_LEFT + OUTER_RIGHT) / 2
right_x = (RIGHT_HOLE_LEFT + RIGHT_HOLE_RIGHT) / 2 - (OUTER_LEFT + OUTER_RIGHT) / 2
left_lower_y = (LEFT_LOWER_BOTTOM + LEFT_LOWER_TOP) / 2 - (OUTER_BOTTOM + OUTER_TOP) / 2
left_upper_y = (LEFT_UPPER_BOTTOM + LEFT_UPPER_TOP) / 2 - (OUTER_BOTTOM + OUTER_TOP) / 2
right_lower_y = (RIGHT_LOWER_BOTTOM + RIGHT_LOWER_TOP) / 2 - (OUTER_BOTTOM + OUTER_TOP) / 2
right_upper_y = (RIGHT_UPPER_BOTTOM + RIGHT_UPPER_TOP) / 2 - (OUTER_BOTTOM + OUTER_TOP) / 2
hole_width = LEFT_HOLE_RIGHT - LEFT_HOLE_LEFT
hole_height = LEFT_UPPER_TOP - LEFT_UPPER_BOTTOM
cutters = [
    s3d.at(s3d.extrude("opening", s3d.rect(hole_width, hole_height), PLATE_THICKNESS * 2), x=left_x, y=left_lower_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("opening", s3d.rect(hole_width, hole_height), PLATE_THICKNESS * 2), x=left_x, y=left_upper_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("opening", s3d.rect(hole_width, hole_height), PLATE_THICKNESS * 2), x=right_x, y=right_lower_y, z=-PLATE_THICKNESS / 2),
    s3d.at(s3d.extrude("opening", s3d.rect(hole_width, hole_height), PLATE_THICKNESS * 2), x=right_x, y=right_upper_y, z=-PLATE_THICKNESS / 2),
]
s3d.cut(plate, cutters)
