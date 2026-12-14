import sand3d as s3d

PLATE_WIDTH = 50.0
PLATE_HALF_LENGTH = 55.54
CORNER_RADIUS = 10.0
THICKNESS = 10.0
OPENING_WIDTH = 20.0
OPENING_LENGTH = 50.0
HOLE_RADIUS = 3.25
HOLE_X = 15.0
HOLE_Y = 45.54

plate = s3d.extrude("rounded_plate", s3d.rect(PLATE_WIDTH, 2 * PLATE_HALF_LENGTH, r=CORNER_RADIUS), THICKNESS)
s3d.cut(plate, s3d.at(s3d.box("opening_tool", OPENING_WIDTH, OPENING_LENGTH, THICKNESS + 2), z=-1))
s3d.hole(plate, 2 * HOLE_RADIUS, on=s3d.grid(2, 2, 2 * HOLE_X, 2 * HOLE_Y))