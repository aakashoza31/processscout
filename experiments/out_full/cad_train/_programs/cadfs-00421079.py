import sand3d as s3d

PLATE_WIDTH = 177.0
PLATE_HEIGHT = 50.0
PLATE_THICKNESS = 5.0
HOLE_DIAMETER = 5.1

# Through-hole centres, measured from the plate centre in the XY plane.
HOLE_CENTERS = [(-3.82, -6.0), (3.18, 15.0), (10.18, -6.0), (3.18, -18.3)]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTERS)