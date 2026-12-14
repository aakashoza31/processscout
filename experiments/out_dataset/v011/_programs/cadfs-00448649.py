import sand3d as s3d

PLATE_THICKNESS = 2.0
HOLE_RADIUS = 2.0

# Plate perimeter stations, rounded to 0.01 mm from the source outline.
PLATE_OUTLINE = [
    (91.50, -30.00),
    (91.50, -21.40),
    (90.43, -19.10),
    (27.41, 33.00),
    (-75.26, 33.00),
    (-77.38, 32.12),
    (-91.50, 16.76),
    (-91.50, -33.00),
    (-88.50, -33.00),
    (88.50, -33.00),
]
plate = s3d.extrude("Plate", s3d.poly(PLATE_OUTLINE), PLATE_THICKNESS)
s3d.hole(plate, HOLE_RADIUS * 2, on=[(-84.7, -27.0), (84.5, -27.0), (-84.7, 11.8), (-70.5, 26.1), (22.0, 26.1)])