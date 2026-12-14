import math

import sand3d as s3d


def support_base_alone():
    b0 = support_base_body()
    return s3d.assembly("support_base_alone", b0)


def support_base_body():
    return s3d.group(
        "support_base_body",
        s3d.transform(support_base("support_base"), x=0, y=0, z=136.53, rx=0, ry=0, rz=0),
    )


def support_base(
    name,
    width=152.4,
    depth=177.8,
    height=273.05,
    shaft_d=6.35,
    shaft_length=254,
    collar_d=9.525,
    collar_h=6.35,
):
    base_thickness = 19.05
    base = s3d.extrude(name, s3d.rect(width, depth), base_thickness, both=True)
    post = s3d.at(s3d.cylinder("shaft", shaft_d, shaft_length), y=25.4, z=base_thickness / 2)
    collar = s3d.at(
        s3d.cylinder("collar", collar_d, collar_h),
        y=25.4,
        z=base_thickness / 2 + shaft_length * 0.83,
    )
    s3d.join(base, post, collar)
    return base
