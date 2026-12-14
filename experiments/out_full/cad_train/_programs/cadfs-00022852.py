import sand3d as s3d

PLATE_WIDTH = 150.26
PLATE_HEIGHT = 77.05
THICKNESS = 6.0
HOLE_DIAMETER = 4.0

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, THICKNESS)
# Through-hole centres measured from the centred plate origin.
HOLE_CENTRES = [(-30.29, -1.52), (-5.29, -1.52), (29.71, -1.52)]
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)