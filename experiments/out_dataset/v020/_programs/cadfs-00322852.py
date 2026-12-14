import sand3d as s3d

LENGTH = 454.0
WIDTH = 109.0
THICKNESS = 3.175
HOLE_RADIUS = 2.3114

# Hole centres in mm relative to the plate centre, rounded to 0.01 from sketch dimensions.
HOLE_CENTRES = [
    (-198.48, -35.80),
    (-149.44, 33.63),
    (149.44, 33.63),
    (198.48, -35.80),
]

plate = s3d.extrude("Plate", s3d.rect(LENGTH, WIDTH), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES)