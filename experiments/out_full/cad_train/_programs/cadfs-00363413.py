import sand3d as s3d

WIDTH = 25.4
HEIGHT = 25.4
LENGTH = 254.0

section_curve = s3d.spline(
    [
        (-WIDTH / 2, HEIGHT / 2),
        (6.07 - WIDTH / 2, -7.92 + HEIGHT / 2),
        (12.01 - WIDTH / 2, -11.15 + HEIGHT / 2),
        (WIDTH / 2, HEIGHT / 2),
    ],
    tangents=((18.55, -26.38), (34.55, 38.13)),
)
section = s3d.poly([section_curve, (WIDTH / 2, -HEIGHT / 2), (-WIDTH / 2, -HEIGHT / 2)])
solid = s3d.extrude("ParametricSolid", section, LENGTH)