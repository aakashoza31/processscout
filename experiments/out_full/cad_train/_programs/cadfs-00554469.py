import sand3d as s3d

WIDTH = 50.8
HEIGHT = 50.8
CORNER_RADIUS = 12.7
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2 - CORNER_RADIUS),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2 + CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
])
s3d.extrude("RoundedExtrusion", profile, EXTRUSION_DEPTH)