import math

import sand3d as s3d


def pinwheel_vane_alone():
    b0 = pinwheel_vane_body()
    return s3d.assembly("pinwheel_vane_alone", b0)


def pinwheel_vane_body():
    return s3d.group(
        "pinwheel_vane_body",
        s3d.transform(pinwheel_vane("pinwheel_vane"), x=0, y=0, z=0.23, rx=0, ry=0, rz=0),
    )


def pinwheel_vane(name, w=111.59, d=125.24, t=0.46):
    x = w * 0.48
    hub = s3d.extrude(
        "hub",
        s3d.spline(
            [
                (-x, d * 0.24),
                (-x * 0.78, d * 0.31),
                (-x * 0.30, d * 0.32),
                (x * 0.30, d * 0.32),
                (x, d * 0.24),
                (x * 0.91, d * 0.02),
                (x * 0.58, -d * 0.15),
                (x * 0.36, -d * 0.39),
                (0, -d * 0.50),
                (-x * 0.36, -d * 0.39),
                (-x * 0.58, -d * 0.15),
                (-x * 0.91, d * 0.02),
            ],
            closed=True,
        ),
        t,
        both=True,
    )
    top = s3d.extrude(
        "top_tab",
        s3d.poly([(-w * 0.12, d * 0.32), (0, d * 0.50), (w * 0.12, d * 0.32)]),
        t,
        both=True,
    )
    left = s3d.extrude(
        "left_tab",
        s3d.poly([(-w * 0.37, -d * 0.08), (-w * 0.50, -d * 0.25), (-w * 0.25, -d * 0.25)]),
        t,
        both=True,
    )
    right = s3d.transform(s3d.copy(left), mirror="x")
    s3d.join(hub, top, left, right)
    s3d.hole(hub, 16, on=[(0, d * 0.24), (-w * 0.19, -d * 0.11), (w * 0.19, -d * 0.11)])
    return s3d.at(hub, z=t / 2)
