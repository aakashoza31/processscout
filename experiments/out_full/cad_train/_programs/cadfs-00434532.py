import sand3d as s3d

PLATE_WIDTH = 241.3
PLATE_HEIGHT = 355.6
PLATE_THICKNESS = 2.54
HOLE_DIAMETER = 7.62

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
# Measured hole centres from the source, rounded to 0.01 mm in plate coordinates.
HOLE_LOCATIONS = [(-97.81, -157.27), (-96.32, 146.41), (-59.29, -158.03), (-48.99, 148.01), (-15.05, -156.89), (-18.10, 148.77), (81.95, -158.83), (85.51, 146.25)]
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_LOCATIONS)