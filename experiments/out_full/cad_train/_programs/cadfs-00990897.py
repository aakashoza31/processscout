import sand3d as s3d

PLATE_HALF_WIDTH = 40
PLATE_HALF_LENGTH = 80
PLATE_THICKNESS = 5
HOLE_RADIUS = 2.5

# The eight asymmetric hole centres are measured source XY coordinates, rounded to 0.01 mm.
HOLE_CENTRES = [
    (-34.96, 74.98),
    (33.95, 73.20),
    (36.46, 11.46),
    (32.51, 0.16),
    (-37.11, 8.95),
    (-34.96, -2.18),
    (-36.39, -60.67),
    (34.85, -61.75),
]

plate = s3d.extrude("Plate", s3d.rect(2 * PLATE_HALF_WIDTH, 2 * PLATE_HALF_LENGTH), PLATE_THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=HOLE_CENTRES)