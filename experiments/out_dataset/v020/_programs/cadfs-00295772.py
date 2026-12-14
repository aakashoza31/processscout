import sand3d as s3d

WIDTH = 76.2
LEFT_HEIGHT = 215.9
RIGHT_HEIGHT = 125.4
THICKNESS = 2.54
START_DX = 111.38
START_DY = -24.22
END_DX = 46.79
END_DY = -110.99

profile = s3d.poly([
    (0, 0),
    (WIDTH, 0),
    (WIDTH, RIGHT_HEIGHT),
    s3d.spline(
        [(WIDTH, RIGHT_HEIGHT), (0, LEFT_HEIGHT)],
        tangents=((-END_DX, -END_DY), (-START_DX, -START_DY)),
    ),
])
s3d.extrude("ExtrudedSplineProfile", profile, THICKNESS)