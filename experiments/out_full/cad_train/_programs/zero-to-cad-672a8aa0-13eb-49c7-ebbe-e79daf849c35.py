import sand3d as s3d

LENGTH = 80.0
HEIGHT = 50.0
WIDTH = 70.0
WEB = 6.0
FLANGE = 8.0

profile = s3d.poly([
    (-WIDTH / 2, -HEIGHT / 2),
    (-WIDTH / 2, -HEIGHT / 2 + FLANGE),
    (-WEB / 2, -HEIGHT / 2 + FLANGE),
    (-WEB / 2, -HEIGHT / 2),
    (WEB / 2, -HEIGHT / 2),
    (WEB / 2, -HEIGHT / 2 + FLANGE),
    (WIDTH / 2, -HEIGHT / 2 + FLANGE),
    (WIDTH / 2, HEIGHT / 2 - FLANGE),
    (WEB / 2, HEIGHT / 2 - FLANGE),
    (WEB / 2, HEIGHT / 2),
    (-WEB / 2, HEIGHT / 2),
    (-WEB / 2, HEIGHT / 2 - FLANGE),
    (-WIDTH / 2, HEIGHT / 2 - FLANGE),
])
beam = s3d.extrude("ExtrudedProfile", profile, LENGTH)