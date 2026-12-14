import sand3d as s3d

PLATE_WIDTH = 230.0
PLATE_HEIGHT = 230.0
PLATE_THICKNESS = 15.0
HOLE_RADIUS = 2.5

# Hole centres translated from the sketch to plate-centred coordinates, rounded to 0.01 mm.
plate = s3d.extrude("Perforated plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-59.77, 92.31), (60.24, 92.31), (2.54, 92.31), (-59.77, 42.31), (-59.77, -7.69), (-59.77, -57.69), (-59.77, -97.69), (2.54, 42.31), (60.24, 42.31), (2.54, -7.69)])
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(60.24, -7.69), (2.54, -57.69), (60.24, -57.69), (2.54, -97.69), (60.24, -97.69), (-110.0, 110.0), (110.0, 110.0), (110.0, -110.0), (-110.0, -109.73)])