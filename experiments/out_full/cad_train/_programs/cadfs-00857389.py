import sand3d as s3d

OUTER_RADIUS = 6.35
PLATE_THICKNESS = 2.54

# Hole centres (x, y) and radii in mm, retained from the sketch to 0.01 mm.
HOLES = [
    (0, 2.66, 1.52),
    (-2.66, 0, 1.57),
    (0, -2.43, 1.65),
    (2.66, 0, 1.39),
]

plate = s3d.cylinder("Perforated plate", 2 * OUTER_RADIUS, PLATE_THICKNESS)
for x, y, radius in HOLES:
    s3d.hole(plate, 2 * radius, on=(x, y))