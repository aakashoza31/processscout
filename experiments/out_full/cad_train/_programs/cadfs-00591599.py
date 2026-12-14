import sand3d as s3d

LEFT_X = -38.71
RIGHT_X = 41.38
BOTTOM_Y = -24.63
TOP_Y = 35.55
PLATE_DEPTH = 25.4
HOLE_CENTER_X = 9.34
HOLE_CENTER_Y = 22.72
HOLE_RADIUS = 7.87

plate_width = RIGHT_X - LEFT_X
plate_height = TOP_Y - BOTTOM_Y
plate_center_x = (LEFT_X + RIGHT_X) / 2
plate_center_y = (BOTTOM_Y + TOP_Y) / 2
plate = s3d.extrude("Plate", s3d.rect(plate_width, plate_height), PLATE_DEPTH)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_CENTER_X - plate_center_x, HOLE_CENTER_Y - plate_center_y))