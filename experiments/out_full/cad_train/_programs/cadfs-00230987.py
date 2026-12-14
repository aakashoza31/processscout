import sand3d as s3d

WIDTH = 64.9986
HEIGHT = 22.3266
DEPTH = 18.5674
FILLET_RADIUS = 5.08

part = s3d.extrude("FilletedExtrusion", s3d.poly([
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2 + FILLET_RADIUS, HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2 + FILLET_RADIUS, HEIGHT / 2 - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
    (-WIDTH / 2, -HEIGHT / 2 + FILLET_RADIUS),
    s3d.arc(center=(-WIDTH / 2 + FILLET_RADIUS, -HEIGHT / 2 + FILLET_RADIUS), r=FILLET_RADIUS, start=180, end=270),
]), DEPTH)