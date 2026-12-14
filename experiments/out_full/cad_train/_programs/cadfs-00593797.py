import sand3d as s3d

PLATE_WIDTH = 254.0
PLATE_HEIGHT = 289.306
PLATE_THICKNESS = 3.556
HOLE_DIAMETER = 8.75

# Through-hole centres in millimetres, relative to the plate centre, rounded to 0.01 mm.
HOLE_CENTERS = [
    (-68.50, -100.70),
    (-68.50, 103.26),
    (26.10, -100.70),
    (26.10, 103.26),
    (51.66, -100.70),
]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=HOLE_CENTERS)