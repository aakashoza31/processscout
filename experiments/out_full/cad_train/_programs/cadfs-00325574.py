import sand3d as s3d

PLATE_WIDTH = 317.5
PLATE_HEIGHT = 266.7
THICKNESS = 7.9375
HOLE_DIAMETER = 9.525
SMALL_HOLE_DIAMETER = 6.35

# The main bore is at the plate datum; these are the three small-bore centres in millimetres.
SMALL_HOLE_CENTRES = [(-62.95, -0.00), (38.09, 49.85), (37.21, -48.34)]

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=(0.0, 0.0))
s3d.hole(plate, SMALL_HOLE_DIAMETER, on=SMALL_HOLE_CENTRES)