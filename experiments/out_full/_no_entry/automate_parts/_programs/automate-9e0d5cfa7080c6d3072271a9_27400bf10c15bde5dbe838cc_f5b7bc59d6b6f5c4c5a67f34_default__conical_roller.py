import math

import sand3d as s3d


def conical_roller_alone():
    b0 = conical_roller_body()
    return s3d.assembly("conical_roller_alone", b0)


def conical_roller_body():
    return s3d.group(
        "conical_roller_body",
        s3d.transform(conical_roller("conical_roller"), x=0, y=0, z=29.77, rx=0, ry=0, rz=0),
    )


def conical_roller(name, length=21.5, diameter=55, bore_d=3.51):
    roller = roller_section(name, length, diameter, bore_d)
    return s3d.at(roller, ry=90)


def roller_section(name, length, diameter, bore_d):
    # Meridian (radius, X): cone tangencies, stepped hub, and the recessed rear web.
    profile = s3d.poly(
        [
            (diameter / 2 - 1, -length / 2),
            s3d.arc(center=(diameter / 2 - 1, -length / 2 + 1), r=1, start=270, end=360),
            (diameter / 2, -8.65),
            (25.86, 0.18),
            s3d.spline([(25.86, 0.18), (25.72, 0.56), (25.44, 0.83)]),
            (21.05, 3.77),
            (11.22, 8.38),
            (10.72, 8.98),
            (10.72, 9.17),
            (9.65, 9.17),
            (9.65, 8.17),
            (7.15, 8.17),
            (7.15, 8.87),
            (6.49, 8.87),
            (6.49, 9.17),
            (4, 9.17),
            (4, 9.86),
            (3.19, 9.86),
            (3.19, length / 2),
            (bore_d / 2, length / 2),
            (bore_d / 2, 7.55),
            (3.3, 6.5),
            (5.8, 6.5),
            s3d.spline(
                [
                    (5.8, 6.5),
                    (6.5, 5.95),
                    (7.2, 5.05),
                    (8.5, 4.67),
                    (10.5, 4.8),
                    (11.6, 6.1),
                    (12.08, 6.31),
                ]
            ),
            (19.26, 2.95),
            s3d.arc(center=(18.41, 1.14), r=2, start=64.89, end=0),
            (20.41, -4.07),
            s3d.arc(center=(21.41, -4.07), r=1, start=180, end=270),
            (24.16, -5.07),
            (24.86, -8.03),
            (25.4, -length / 2),
        ]
    )
    return s3d.revolve(name, profile)
