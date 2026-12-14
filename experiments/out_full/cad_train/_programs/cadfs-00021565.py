import sand3d as s3d

WIDTH = 3810
HEIGHT = 2647.02
DEPTH = 304.8

profile = s3d.poly([
    (-WIDTH / 2, HEIGHT),
    (WIDTH / 2, HEIGHT),
    (WIDTH / 2, HEIGHT - 2108.2),
    (1361.18, 0),
    (-1361.18, 0),
    (-WIDTH / 2, HEIGHT - 2108.2),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)