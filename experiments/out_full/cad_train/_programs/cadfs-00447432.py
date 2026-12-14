import sand3d as s3d

WIDTH = 30.0
HEIGHT = 28.0
THICKNESS = 5.0
RADIUS = 8.0
NOTCH_LEFT = -2.86
NOTCH_RIGHT = 2.64
NOTCH_TOP = 0.0

plate = s3d.extrude("ParametricPlate", s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2 + RADIUS),
    s3d.arc(center=(-WIDTH / 2 + RADIUS, -HEIGHT / 2 + RADIUS), r=RADIUS, start=180, end=270),
    (-WIDTH / 2 + RADIUS, -HEIGHT / 2),
    (NOTCH_LEFT, -HEIGHT / 2),
    (NOTCH_LEFT, NOTCH_TOP),
    (NOTCH_RIGHT, NOTCH_TOP),
    (NOTCH_RIGHT, -HEIGHT / 2),
    (WIDTH / 2 - RADIUS, -HEIGHT / 2),
    s3d.arc(center=(WIDTH / 2 - RADIUS, -HEIGHT / 2 + RADIUS), r=RADIUS, start=270, end=360),
    (WIDTH / 2, -HEIGHT / 2 + RADIUS),
    s3d.arc(center=(WIDTH / 2 - RADIUS, HEIGHT / 2 - RADIUS), r=RADIUS, start=0, end=90),
    (WIDTH / 2 - RADIUS, HEIGHT / 2),
    (-WIDTH / 2 + RADIUS, HEIGHT / 2),
    s3d.arc(center=(-WIDTH / 2 + RADIUS, HEIGHT / 2 - RADIUS), r=RADIUS, start=90, end=180),
]), THICKNESS)