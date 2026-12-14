import sand3d as s3d

PLATE_WIDTH = 88.9
PLATE_HEIGHT = 954.86
PLATE_DEPTH = 19.05
HOLE_DIAMETER = 25.4

# Measured hole centres relative to the plate centre, in millimetres.
HOLE_CENTRES = [(0, 439.33), (0, 363.13), (0, 286.93), (0, -339.63), (0, -390.43), (0, -441.23)]

plate = s3d.extrude("PerforatedPlate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_DEPTH)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)