import sand3d as s3d

WIDTH = 1000
HEIGHT = 2350
LOWER_VERTICAL_HEIGHT = 1700
DIAGONAL_HORIZONTAL_LENGTH = 900
DEPTH = 18

profile = s3d.poly([
    (WIDTH / 2, -HEIGHT / 2),
    (-WIDTH / 2, -HEIGHT / 2),
    (-WIDTH / 2, LOWER_VERTICAL_HEIGHT - HEIGHT / 2),
    (-WIDTH / 2 + DIAGONAL_HORIZONTAL_LENGTH, HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
])
s3d.extrude("ExtrudedProfile", profile, DEPTH)