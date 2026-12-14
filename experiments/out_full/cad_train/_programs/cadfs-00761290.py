import sand3d as s3d

WIDTH = 54.58
HEIGHT = 58.57
CURVE_RADIUS = 25.4
LEFT_VERTICAL = 33.17
DEPTH = 25.4

profile = s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
    (CURVE_RADIUS - WIDTH / 2, HEIGHT / 2),
    s3d.arc(center=(CURVE_RADIUS - WIDTH / 2, LEFT_VERTICAL - HEIGHT / 2), r=CURVE_RADIUS, start=90, end=180),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)