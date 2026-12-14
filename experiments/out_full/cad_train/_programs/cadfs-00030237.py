import sand3d as s3d

HALF_WIDTH = 73.0758
HALF_HEIGHT = 71.5899
WIDTH = 2 * HALF_WIDTH
HEIGHT = 2 * HALF_HEIGHT
THICKNESS = 25.4
HOLE_RADIUS = 3.32
HOLE_DIAMETER = 2 * HOLE_RADIUS

# Four measured through-hole centres in XY millimetres, rounded to 0.01 mm.
HOLE_CENTERS = [
    (-47.68, 63.50),
    (47.70, 63.39),
    (-47.92, -63.72),
    (47.70, -63.72),
]

part = s3d.box("Part", WIDTH, HEIGHT, THICKNESS)
s3d.hole(part, HOLE_DIAMETER, on=HOLE_CENTERS)