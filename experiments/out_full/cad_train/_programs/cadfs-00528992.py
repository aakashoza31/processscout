import sand3d as s3d

WIDTH = 600.0
HEIGHT = 299.0
THICKNESS = 24.0
NOTCH_WIDTH = 6.0
SIDE_NOTCH_HEIGHT = 50.0
CENTER_NOTCH_WIDTH = 24.0
CENTER_NOTCH_DEPTH = 149.0

plate = s3d.extrude("Plate", s3d.poly([
    (-WIDTH / 2, HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
    (WIDTH / 2, 12.0),
    (WIDTH / 2 - NOTCH_WIDTH, 12.0),
    (WIDTH / 2 - NOTCH_WIDTH, -38.0),
    (WIDTH / 2, -38.0),
    (WIDTH / 2, -HEIGHT / 2),
    (12.0, -HEIGHT / 2),
    (12.0, -12.0),
    (-12.0, -12.0),
    (-12.0, -HEIGHT / 2),
    (-WIDTH / 2, -HEIGHT / 2),
    (-WIDTH / 2, -38.0),
    (-WIDTH / 2 + NOTCH_WIDTH, -38.0),
    (-WIDTH / 2 + NOTCH_WIDTH, 12.0),
    (-WIDTH / 2, 12.0),
]), THICKNESS)
