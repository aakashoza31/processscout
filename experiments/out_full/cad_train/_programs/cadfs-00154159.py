import sand3d as s3d

PLATE_WIDTH = 100.0
PLATE_HEIGHT = 50.0
PLATE_DEPTH = 5.0
HOLE_RADIUS = 8.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.grid(2, 2, 30.0, 20.0).move(x=-20.0))