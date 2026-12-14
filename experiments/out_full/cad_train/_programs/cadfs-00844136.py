import sand3d as s3d

PLATE_WIDTH = 70.0
PLATE_HEIGHT = 25.4
PLATE_THICKNESS = 6.35
HOLE_RADIUS = 2.54
HOLE_X = 7.12
HOLE_Z = 11.57

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_THICKNESS, PLATE_HEIGHT)
plate = s3d.at(plate, x=0, y=0, z=0)
s3d.hole(plate, HOLE_RADIUS * 2, on=s3d.Frame((HOLE_X - PLATE_WIDTH / 2, 0, HOLE_Z)))