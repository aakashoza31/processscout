import sand3d as s3d

LEFT_X = -25.48
RIGHT_X = 25
HALF_WIDTH_Y = 25
PLATE_DEPTH = 8
COUNTERBORE_RADIUS = 10
COUNTERBORE_DEPTH = 2
THROUGH_HOLE_RADIUS = 2.75

plate_width_x = RIGHT_X - LEFT_X
plate_width_y = 2 * HALF_WIDTH_Y
plate_center_x = (LEFT_X + RIGHT_X) / 2
plate = s3d.at(s3d.box("Plate", plate_width_x, plate_width_y, PLATE_DEPTH), x=plate_center_x)
s3d.hole(plate, 2 * THROUGH_HOLE_RADIUS, cbore=(2 * COUNTERBORE_RADIUS, COUNTERBORE_DEPTH))