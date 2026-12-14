import sand3d as s3d

PLATE_WIDTH = 49.5
PLATE_HEIGHT = 200.0
PLATE_THICKNESS = 14.5
LOWER_HOLE_Z = 15.0
LOWER_HOLE_DIAMETER = 23.67
UPPER_HOLE_Z = 177.5
UPPER_HOLE_DIAMETER = 10.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT)
plate = s3d.at(plate, x=0, y=0, z=0)
s3d.hole(plate, LOWER_HOLE_DIAMETER, on=s3d.Frame((0, 0, LOWER_HOLE_Z), normal=(0, 1, 0)))
s3d.hole(plate, UPPER_HOLE_DIAMETER, on=s3d.Frame((0, 0, UPPER_HOLE_Z), normal=(0, 1, 0)))