import sand3d as s3d

X_LEFT = -56.63
X_RIGHT = 13.22
Y_BOTTOM = -4.17
Y_TOP = 14.88
PLATE_THICKNESS = 2.54
EXTRUSION_OFFSET = 25.4
HOLE_X = 8.45
HOLE_Y = 5.44
HOLE_RADIUS = 2.032

plate_width = X_RIGHT - X_LEFT
plate_height = Y_TOP - Y_BOTTOM
plate_center_x = (X_LEFT + X_RIGHT) / 2
plate_center_y = (Y_BOTTOM + Y_TOP) / 2
plate = s3d.extrude("Panther_Plate", s3d.rect(plate_width, plate_height), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X - plate_center_x, HOLE_Y - plate_center_y))