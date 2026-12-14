import sand3d as s3d

WIDTH = 22.225
LENGTH = 304.8
THICKNESS = 3.175
CORNER_RADIUS = 3.97
HOLE_DIAMETER = 2 * 1.7272

plate = s3d.extrude("plate", s3d.poly([
    (-WIDTH / 2, -LENGTH / 2),
    (WIDTH / 2, -LENGTH / 2),
    (WIDTH / 2, LENGTH / 2 - CORNER_RADIUS),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, LENGTH / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-WIDTH / 2 + CORNER_RADIUS, LENGTH / 2),
    s3d.arc(center=(-WIDTH / 2 + CORNER_RADIUS, LENGTH / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
    (-WIDTH / 2, LENGTH / 2 - CORNER_RADIUS),
]), THICKNESS)
s3d.hole(plate, HOLE_DIAMETER, on=s3d.grid(2, 3, WIDTH - 2 * CORNER_RADIUS, LENGTH / 2 - CORNER_RADIUS))