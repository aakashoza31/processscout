import sand3d as s3d

PLATE_THICKNESS = 10
BASE_HEIGHT = 25
CORNER_RADIUS = 2
TOP_Y = 50
UPPER_X = 6.53
UPPER_Y = 44.52
INNER_X = 14.43
INNER_Y = 8.33
SIDE_X = 41.82
SIDE_Y = 16.61
TIP_X = 43.3
TIP_Y = 25
LOWER_X = 35.3
LOWER_Y = 27.91
BOTTOM_Y = 16.67

plate = s3d.extrude("Plate", s3d.poly([(0, TOP_Y), (-UPPER_X, UPPER_Y), (-INNER_X, INNER_Y), (-SIDE_X, -SIDE_Y), (-TIP_X, -TIP_Y), (-LOWER_X, -LOWER_Y), (0, -BOTTOM_Y), (LOWER_X, -LOWER_Y), (TIP_X, -TIP_Y), (SIDE_X, -SIDE_Y), (INNER_X, INNER_Y), (UPPER_X, UPPER_Y)]), PLATE_THICKNESS)
s3d.transform(plate, z=BASE_HEIGHT)
s3d.chamfer(plate, CORNER_RADIUS, edges="side", angle=30)
s3d.soften(plate, CORNER_RADIUS, angle=30)