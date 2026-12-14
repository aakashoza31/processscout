import sand3d as s3d

WIDTH = 76.2
HEIGHT = 127.0
DEPTH = 25.4
FILLET_RADIUS = 5.08

solid = s3d.extrude("FilletedSolid", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2 + FILLET_RADIUS, HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2 + FILLET_RADIUS, HEIGHT / 2 - FILLET_RADIUS), r=FILLET_RADIUS, start=90, end=180),
]), DEPTH, both=True)
s3d.at(solid, z=DEPTH / 2)