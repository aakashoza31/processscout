import math

import sand3d as s3d


def curved_crank_link_alone():
    b0 = curved_crank_link_body()
    return s3d.assembly("curved_crank_link_alone", b0)


def curved_crank_link_body():
    return s3d.group(
        "curved_crank_link_body",
        s3d.transform(curved_crank_link("curved_crank_link"), x=0, y=0, z=6.67, rx=0, ry=0, rz=0),
    )


def curved_crank_link(name, length=21.34, thickness=3.81, height=13.35, bore_d=1.79):
    profile = crank_outline(length, height)
    plate = s3d.extrude(name, profile, thickness, both=True)
    plate = s3d.at(plate, rx=90)
    s3d.hole(plate, bore_d, on=s3d.Frame((-5.27, 0, 3.68), normal=(0, 1, 0)))
    return plate


def crank_outline(length, height):
    # Measured stations on the sculpted rim, normalized to the drawing's box.
    upper = [
        (-0.486, 0.193),
        (-0.351, 0.273),
        (-0.305, 0.36),
        (-0.276, 0.449),
        (-0.211, 0.494),
        (-0.122, 0.483),
        (-0.042, 0.434),
        (-0.014, 0.352),
        (-0.016, 0.157),
        (0.009, 0.03),
        (0.066, -0.075),
        (0.141, -0.127),
        (0.202, -0.127),
        (0.258, -0.105),
        (0.417, 0.022),
        (0.469, 0.049),
        (0.486, 0.03),
        (0.469, -0.105),
        (0.422, -0.247),
        (0.38, -0.352),
        (0.323, -0.419),
        (0.213, -0.494),
    ]
    lower = [
        (-0.087, -0.494),
        (-0.164, -0.382),
        (-0.211, -0.277),
        (-0.239, -0.082),
        (-0.267, 0.037),
        (-0.309, 0.09),
        (-0.412, 0.157),
        (-0.486, 0.193),
    ]
    upper_curve = s3d.spline([(x * length, z * height) for x, z in upper])
    lower_curve = s3d.spline([(x * length, z * height) for x, z in lower])
    return s3d.poly([upper_curve, (-0.087 * length, -0.494 * height), lower_curve])
