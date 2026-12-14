import sand3d as s3d

WIDTH = 100
HEIGHT = 59.119
DEPTH = 5
CORNER_RADIUS = 10

plate = s3d.extrude("RoundedTopPlate", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2 - CORNER_RADIUS),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
]), DEPTH)