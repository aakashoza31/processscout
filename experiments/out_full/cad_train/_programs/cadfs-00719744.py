import sand3d as s3d

WIDTH = 76.2
HEIGHT = 254.0
THICKNESS = 25.4
CORNER_RADIUS = 25.4
HOLE_RADIUS = 12.7
HOLE_Y = 203.2
HOLE_X = WIDTH / 2

plate = s3d.extrude("Plate", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2 - CORNER_RADIUS),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
]), THICKNESS)
s3d.hole(plate, 2 * HOLE_RADIUS, on=(HOLE_X - WIDTH / 2, HOLE_Y - HEIGHT / 2))