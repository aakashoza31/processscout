import math

import sand3d as s3d


def return_cable_alone():
    b0 = return_cable_body()
    return s3d.assembly("return_cable_alone", b0)


def return_cable_body():
    return s3d.group(
        "return_cable_body",
        s3d.transform(return_cable("return_cable"), x=0, y=0, z=81.36, rx=0, ry=0, rz=0),
    )


def return_cable(name, w=254.2, t=2.54, h=162.71):
    # Measured front-elevation centreline stations, normalized to the box.
    stations = [
        (-0.49, -0.49),
        (-0.50, -0.23),
        (-0.49, 0.00),
        (-0.44, 0.22),
        (-0.32, 0.38),
        (-0.15, 0.46),
        (0.00, 0.49),
        (0.18, 0.46),
        (0.33, 0.36),
        (0.43, 0.17),
        (0.48, -0.08),
        (0.50, -0.49),
    ]
    path = s3d.spline([(x * (w - t), 0, z * h) for x, z in stations])
    cable = s3d.sweep(name, s3d.rect(t, t), path)
    return s3d.at(cable, z=-t / 2)
