import sand3d as s3d

WIDTH = 26
HEIGHT = 51
DEPTH = 17
OFFSET = 25
CORNER_RADIUS = 5

profile = s3d.poly([
    (WIDTH / 2, HEIGHT / 2 - CORNER_RADIUS),
    s3d.arc(center=(WIDTH / 2 - CORNER_RADIUS, HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=0, end=90),
    (-(WIDTH / 2 - CORNER_RADIUS), HEIGHT / 2),
    s3d.arc(center=(-(WIDTH / 2 - CORNER_RADIUS), HEIGHT / 2 - CORNER_RADIUS), r=CORNER_RADIUS, start=90, end=180),
    (-WIDTH / 2, HEIGHT / 2 - CORNER_RADIUS),
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
])
part = s3d.extrude("RoundedBlock", profile, DEPTH, on=s3d.Frame((0, 0, OFFSET)))
