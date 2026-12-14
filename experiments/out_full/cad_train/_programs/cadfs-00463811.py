import sand3d as s3d

PLATE_WIDTH = 50.8
PLATE_HEIGHT = 50.8
PLATE_DEPTH = 12.7
HOLE_DIAMETER = 12.7

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_DEPTH)
plate = s3d.transform(plate, x=3.36, y=-3.23)
s3d.hole(plate, HOLE_DIAMETER, on=(0, 0))