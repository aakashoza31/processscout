import math

import sand3d as s3d


def angled_support_alone():
    b0 = angled_support_body()
    return s3d.assembly("angled_support_alone", b0)


def angled_support_body():
    return s3d.group(
        "angled_support_body",
        s3d.transform(angled_support("angled_support"), x=0, y=0, z=25.4, rx=0, ry=0, rz=0),
    )


def angled_support(name, width=19.05, length=292.1, height=50.8):
    half_l = length / 2
    half_h = height / 2
    left_run = length * 0.12
    top_run = length * 0.46
    right_drop = height * 0.68
    profile = s3d.poly(
        [
            (half_h, -half_l),
            (-half_h, -half_l + left_run),
            (-half_h, -half_l + left_run + top_run),
            (right_drop - half_h, half_l),
            (half_h, half_l),
        ]
    )
    support = s3d.extrude(name, profile, width, both=True)
    return s3d.at(support, ry=90)
