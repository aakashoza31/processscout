import sand3d as s3d

WIDTH = 8
HEIGHT = 13
DEPTH = 5
NOTCH_DEPTH = 5
NOTCH_BOTTOM = 8
NOTCH_TOP = 10.5

profile = s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, NOTCH_BOTTOM - HEIGHT / 2),
    (WIDTH / 2 - NOTCH_DEPTH, NOTCH_BOTTOM - HEIGHT / 2),
    (WIDTH / 2 - NOTCH_DEPTH, NOTCH_TOP - HEIGHT / 2),
    (WIDTH / 2, NOTCH_TOP - HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2, HEIGHT / 2),
])
s3d.extrude("ExtrudedProfile", profile, DEPTH)