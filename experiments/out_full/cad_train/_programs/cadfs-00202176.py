import sand3d as s3d

PLATE_WIDTH = 100
PLATE_HEIGHT = PLATE_WIDTH
PLATE_THICKNESS = 10
HOLE_DIAMETER = 16
HOLE_X = 40
HOLE_Y = 35
HOLE_MID_X = 40
HOLE_MID_Y = 0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 1, 2 * HOLE_X).move(y=HOLE_Y))
s3d.hole(plate, HOLE_DIAMETER, on=[s3d.Frame((-HOLE_MID_X, -HOLE_MID_Y, 0)), s3d.Frame((HOLE_MID_X, -HOLE_Y, 0))])