import sand3d as s3d

PLATE_WIDTH = 120.0
PLATE_HEIGHT = 40.0
THICKNESS = 5.0
HOLE_RADIUS = 1.75
HOLE_PITCH_1 = 35.0
HOLE_PITCH_2 = 25.0

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=[(-30.0, 0.0), (5.0, 0.0), (30.0, 0.0)])