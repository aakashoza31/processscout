import sand3d as s3d

WIDTH = 18.45
HEIGHT = 42.99
CORNER_RADIUS = 2.5
DEPTH = 6

plate = s3d.extrude("RoundedExtrusion", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2 - CORNER_RADIUS, -HEIGHT / 2),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, -HEIGHT / 2 + CORNER_RADIUS), r=CORNER_RADIUS, start=270, end=360),
    (WIDTH / 2, HEIGHT / 2 - CORNER_RADIUS),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-WIDTH / 2, HEIGHT / 2),
]), DEPTH)