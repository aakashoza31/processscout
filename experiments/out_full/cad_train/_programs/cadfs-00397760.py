import sand3d as s3d

HALF_WIDTH = 26.675
HALF_LENGTH = 34.3
PLATE_WIDTH = 2 * HALF_WIDTH
PLATE_LENGTH = 2 * HALF_LENGTH
PLATE_THICKNESS = 2
HOLE_RADIUS = 1.6
HOLE_DIAMETER = 2 * HOLE_RADIUS

# Hole-centre coordinates are the explicitly dimensioned sketch locations, rounded to 0.01 mm.
HOLE_CENTRES = [
    (-8.90, 31.76),
    (19.06, 31.76),
    (-24.14, -19.04),
    (24.14, -20.34),
]

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_LENGTH), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTRES)