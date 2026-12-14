import sand3d as s3d

LEFT_X = -21.57
RIGHT_X = 30.0
TOP_Y = 31.21
BOTTOM_Y = -30.73
PLATE_THICKNESS = 6.35
PLATE_OFFSET = 25.4

plate_width = RIGHT_X - LEFT_X
plate_height = TOP_Y - BOTTOM_Y
plate_center_x = (LEFT_X + RIGHT_X) / 2
plate_center_y = (TOP_Y + BOTTOM_Y) / 2

# Sketch hole centres and radii (x, y, radius), rounded to 0.01 mm.
HOLES = [
    (-17.53, 28.27, 1.37),
    (25.10, 28.05, 1.48),
    (25.10, -26.38, 3.62),
    (-13.73, -25.52, 2.82),
]

plate = s3d.extrude("Plate", s3d.rect(plate_width, plate_height), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLES[0][2], on=(HOLES[0][0] - plate_center_x, HOLES[0][1] - plate_center_y))
s3d.hole(plate, 2 * HOLES[1][2], on=(HOLES[1][0] - plate_center_x, HOLES[1][1] - plate_center_y))
s3d.hole(plate, 2 * HOLES[2][2], on=(HOLES[2][0] - plate_center_x, HOLES[2][1] - plate_center_y))
s3d.hole(plate, 2 * HOLES[3][2], on=(HOLES[3][0] - plate_center_x, HOLES[3][1] - plate_center_y))