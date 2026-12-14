import sand3d as s3d

WIDTH = 393.7
HEIGHT = 266.7
STRIP_OFFSET = 29.65
PLATE_THICKNESS = 3.175
HOLE_DIAMETER = 6.35
HOLE_X_OFFSET = 12.7
HOLE_Y_OFFSET = 19.05

plate = s3d.extrude("plate", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2 - STRIP_OFFSET),
    (WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2, -HEIGHT / 2 + STRIP_OFFSET),
]), PLATE_THICKNESS)
other_strip = s3d.extrude("other strip", s3d.poly([
    (-WIDTH / 2, HEIGHT / 2 - STRIP_OFFSET),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2 + STRIP_OFFSET),
    (-WIDTH / 2, HEIGHT / 2),
]), PLATE_THICKNESS)
s3d.join(plate, other_strip)
s3d.hole(plate, HOLE_DIAMETER, depth=PLATE_THICKNESS, on=s3d.grid(2, 2, WIDTH - 2 * HOLE_X_OFFSET, HEIGHT - 2 * HOLE_Y_OFFSET))