import sand3d as s3d

WIDTH = 200.05
HEIGHT = 300.0
EXTENSION_WIDTH = 115.61
EXTENSION_HEIGHT = 90.49
HOLE_X = 10.26
HOLE_Y = 74.86
HOLE_RADIUS = 3.025
THICKNESS = 3.0
OFFSET = 25.0

profile = s3d.poly([
    (0.0, 0.0),
    (WIDTH, 0.0),
    (WIDTH, HEIGHT),
    (0.0, HEIGHT),
    (0.0, EXTENSION_HEIGHT),
    (-EXTENSION_WIDTH, EXTENSION_HEIGHT),
    (-EXTENSION_WIDTH, 0.0),
])
plate = s3d.extrude("Plate", profile, THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X, HOLE_Y))
s3d.at(plate, z=OFFSET - THICKNESS / 2)
s3d.transform(plate, x=-(WIDTH - EXTENSION_WIDTH) / 2, y=-HEIGHT / 2)
