import sand3d as s3d

PLATE_WIDTH = 95.0
PLATE_HEIGHT = 63.0
PLATE_THICKNESS = 1.5
HOLE_DIAMETER = 2.03

# Hole centers measured from the centered plate origin, rounded to 0.01 mm.
HOLE_CENTERS = [
    (-44.96, 16.26),
    (44.96, 24.01),
    (41.08, -25.91),
    (-39.22, -26.32),
]

plate = s3d.extrude("Plate", s3d.rect(PLATE_WIDTH, PLATE_HEIGHT), PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTERS)