import sand3d as s3d

PLATE_LENGTH = 150.0
PLATE_WIDTH = 75.0
PLATE_THICKNESS = 2.0
LARGE_HOLE_RADIUS = 3.0
SMALL_HOLE_RADIUS = 1.5

plate = s3d.box("Plate", PLATE_LENGTH, PLATE_WIDTH, PLATE_THICKNESS)
s3d.hole(plate, LARGE_HOLE_RADIUS * 2, on=(0.0, 0.0))
# Measured locations of the seven small holes, rounded to the nearest 0.01 mm.
SMALL_HOLE_CENTERS = [
    (-26.50, 4.50),
    (-30.00, 0.00),
    (-23.00, 0.00),
    (-27.50, -4.75),
    (-20.00, -5.25),
    (-15.75, 0.00),
    (-19.00, 4.25),
]
s3d.hole(plate, SMALL_HOLE_RADIUS * 2, on=SMALL_HOLE_CENTERS)