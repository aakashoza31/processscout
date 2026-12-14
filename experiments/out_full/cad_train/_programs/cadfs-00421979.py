import sand3d as s3d

WIDTH = 50.8
HEIGHT = 50.8
EXTRUSION_DEPTH = 25.4

profile = s3d.poly([
    (0, 0),
    (-WIDTH, 0),
    s3d.arc(through=(-40.06, 14.66), to=(-WIDTH / 2, HEIGHT / 2)),
    (-WIDTH / 2, HEIGHT),
    (0, HEIGHT),
])
shape = s3d.extrude("ExtrudedProfile", profile, EXTRUSION_DEPTH)