import sand3d as s3d

PLATE_WIDTH = 255.2
PLATE_HEIGHT = 106.3
PLATE_THICKNESS = 2.3
SMALL_RADIUS = 1.1
MEDIUM_RADIUS = 1.5
LARGE_RADIUS = 3.25
TOP_RADIUS = 7.0
ROW_PITCH = 40.0
LARGE_ROW_Y = -18.15
SMALL_ROW_Y = -12.95
TOP_ROW_Y = 16.85

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, MEDIUM_RADIUS * 2, on=[(-107.6, 33.15)])
s3d.hole(plate, LARGE_RADIUS * 2, on=s3d.grid(4, 1, ROW_PITCH).move(y=LARGE_ROW_Y).move(x=-60.0))
s3d.hole(plate, SMALL_RADIUS * 2, on=s3d.grid(4, 1, ROW_PITCH).move(y=SMALL_ROW_Y).move(x=-60.0))
s3d.hole(plate, TOP_RADIUS * 2, on=s3d.grid(4, 1, ROW_PITCH).move(y=TOP_ROW_Y).move(x=-60.0))