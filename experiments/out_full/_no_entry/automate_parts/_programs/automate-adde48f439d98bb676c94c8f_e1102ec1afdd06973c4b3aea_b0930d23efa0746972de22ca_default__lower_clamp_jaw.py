import math

import sand3d as s3d


def lower_clamp_jaw_alone():
    b0 = lower_clamp_jaw_body()
    return s3d.assembly("lower_clamp_jaw_alone", b0)


def lower_clamp_jaw_body():
    return s3d.group(
        "lower_clamp_jaw_body",
        s3d.transform(lower_clamp_jaw("lower_clamp_jaw"), x=0, y=0, z=35.88, rx=0, ry=0, rz=0),
    )


def lower_clamp_jaw(name, width=35, length=107.45, height=71.77, end_trim=2.45):
    jaw = s3d.extrude(
        name, jaw_outline(length - end_trim, height - end_trim / 2.5), width, both=True
    )
    jaw = round_rims(jaw, width / 10)
    return s3d.at(jaw, ry=90, y=1.1, z=1)


def jaw_outline(length, height):
    def point(y, z):
        return (-height * (z - 0.5), length * (y - 0.5))

    outer = [
        point(0, 0.90),
        point(0.23, 0.99),
        point(0.45, 0.95),
        point(0.63, 0.78),
        point(0.75, 0.48),
        point(0.83, 0.26),
        point(1, 0.15),
    ]
    inner = [
        outer[-1],
        point(0.84, 0.035),
        point(0.65, 0.035),
        point(0.69, 0.26),
        point(0.66, 0.51),
        point(0.53, 0.75),
        point(0.34, 0.87),
        outer[0],
    ]
    return s3d.poly([s3d.spline(outer), s3d.spline(inner)])


def round_rims(jaw, radius):
    return s3d.fillet(jaw, radius, edges="top bottom")
