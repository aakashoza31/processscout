import sand3d as s3d

PLATE_WIDTH = 50.8
PLATE_HEIGHT = 254.0
PLATE_THICKNESS = 25.4
HOLE_DIAMETER = 12.7

# Hole centres measured from the centre of the plate, in the XY sketch plane.
HOLE_CENTRES = [(8.89, -107.95), (0, -57.15)]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)