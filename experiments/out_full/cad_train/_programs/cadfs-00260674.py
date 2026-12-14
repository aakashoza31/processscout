import sand3d as s3d

WIDTH = 457.2
DEPTH = 406.4
CORNER_RADIUS = 50.8
THICKNESS = 25.4

plate = s3d.extrude("ExtrudedProfile", s3d.poly([
    (-WIDTH / 2, -DEPTH / 2),
    (WIDTH / 2, -DEPTH / 2),
    (WIDTH / 2, DEPTH / 2 - CORNER_RADIUS),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, DEPTH / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-WIDTH / 2 + CORNER_RADIUS, DEPTH / 2),
    s3d.arc(center=(-WIDTH / 2 + CORNER_RADIUS, DEPTH / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
]), THICKNESS)