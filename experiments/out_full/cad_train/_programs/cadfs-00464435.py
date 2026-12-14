import sand3d as s3d

WIDTH = 12.7
HEIGHT = 173.99
ARC_X = 10.668
DEPTH = 152.4

profile = s3d.poly([
    (-WIDTH / 2, HEIGHT / 2),
    (-WIDTH / 2, HEIGHT / 2 - 163.322),
    s3d.arc(center=(ARC_X - WIDTH / 2, HEIGHT / 2 - 163.322), r=ARC_X, start=180, end=270),
    (WIDTH / 2, -HEIGHT / 2),
    (WIDTH / 2, HEIGHT / 2),
])
part = s3d.extrude("ExtrudedProfile", profile, DEPTH)