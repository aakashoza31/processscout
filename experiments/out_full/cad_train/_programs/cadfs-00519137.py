import sand3d as s3d

WIDTH = 62.27
HEIGHT = 46.31
DEPTH = 25.4
OPENING_LEFT = 11.23
OPENING_RIGHT = 51.04
OPENING_FLOOR = 18.92

profile = s3d.poly([
    (-WIDTH / 2, 0),
    (WIDTH / 2, 0),
    (WIDTH / 2, HEIGHT),
    (OPENING_RIGHT - WIDTH / 2, HEIGHT),
    (OPENING_RIGHT - WIDTH / 2, OPENING_FLOOR),
    (OPENING_LEFT - WIDTH / 2, OPENING_FLOOR),
    (OPENING_LEFT - WIDTH / 2, HEIGHT),
    (-WIDTH / 2, HEIGHT),
])
part = s3d.extrude("U_profile_extrusion", profile, DEPTH)
s3d.at(part, y=-HEIGHT / 2)
