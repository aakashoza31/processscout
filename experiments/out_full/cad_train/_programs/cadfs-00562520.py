import sand3d as s3d

PLATE_WIDTH = 2.0 * 76.2
PLATE_HEIGHT = 2.0 * 88.9
PLATE_THICKNESS = 6.35

# Sketch hole centres (x, y) and radii in millimetres, as specified by the source sketch.
HOLE_DATA = [
    (-16.72, -9.65, 1.84),
    (16.72, -9.65, 1.85),
    (0.0, 19.30, 1.87),
    (0.0, 0.0, 3.94),
]

plate = s3d.box("Plate", PLATE_WIDTH, PLATE_HEIGHT, PLATE_THICKNESS)
for hole_x, hole_y, hole_radius in HOLE_DATA:
    s3d.hole(plate, 2 * hole_radius, on=(hole_x, hole_y))