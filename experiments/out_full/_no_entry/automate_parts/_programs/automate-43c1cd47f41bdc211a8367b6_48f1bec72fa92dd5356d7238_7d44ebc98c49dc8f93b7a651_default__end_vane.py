import math

import sand3d as s3d


def end_vane_alone():
    b0 = end_vane_body()
    return s3d.assembly("end_vane_alone", b0)


def end_vane_body():
    return s3d.group(
        "end_vane_body",
        s3d.transform(end_vane("end_vane"), x=0, y=0, z=26.5, rx=0, ry=0, rz=0),
    )


def end_vane(name, thickness=5, width=10, height=53, shaft_d=6):
    blade_height = height - shaft_d / 2
    blade = s3d.at(
        s3d.extrude(name, s3d.ellipse(width, blade_height), thickness, both=True),
        rx=90,
        rz=90,
        z=shaft_d / 4,
    )
    shaft = shaft_end(name + "_shaft", shaft_d, thickness, -height / 2 + shaft_d / 2)
    return s3d.join(blade, shaft)


def shaft_end(name, diameter, length, elevation):
    return s3d.at(s3d.extrude(name, s3d.circle(diameter), length, both=True), ry=90, z=elevation)
