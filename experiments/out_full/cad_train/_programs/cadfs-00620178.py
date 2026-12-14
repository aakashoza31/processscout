import sand3d as s3d

WIDTH = 17.0
HEIGHT = 33.0
DEPTH = 747.0
WALL = 1.5

profile = s3d.poly([
    (9.5, -16.5), (2.5, -16.5),
    s3d.arc(center=(2.5, -14.0), r=2.5, start=-90, end=-180),
    (0.0, 14.0),
    s3d.arc(center=(2.5, 14.0), r=2.5, start=180, end=90),
    (14.5, 16.5),
    s3d.arc(center=(14.5, 14.0), r=2.5, start=90, end=0),
    (17.0, 5.5), (15.5, 5.5), (15.5, 14.0),
    s3d.arc(center=(14.5, 14.0), r=1.0, start=0, end=90),
    (2.5, 15.0),
    s3d.arc(center=(2.5, 14.0), r=1.0, start=90, end=180),
    (1.5, -14.0),
    s3d.arc(center=(2.5, -14.0), r=1.0, start=180, end=270),
    (9.5, -15.0)
])
part = s3d.extrude("ParametricExtrusion", profile, DEPTH)
part = s3d.at(part, x=-8.5)
